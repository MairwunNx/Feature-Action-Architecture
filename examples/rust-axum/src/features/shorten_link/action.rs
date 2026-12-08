use std::sync::Arc;

use serde::Serialize;

use crate::entities::link::LinkDal;
use crate::shared::lib::{code::NewCode, errors::AppError};

#[derive(Debug, PartialEq, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct ShortLink {
    pub code: String,
    pub short_url: String,
}

/// Saves a long URL under a new short code.
pub struct ShortenLink {
    link_dal: Arc<dyn LinkDal>,
    new_code: NewCode,
    base_url: String,
}

impl ShortenLink {
    pub fn new(link_dal: Arc<dyn LinkDal>, new_code: NewCode, base_url: String) -> Self {
        Self { link_dal, new_code, base_url }
    }

    pub fn run(&self, url: &str) -> Result<ShortLink, AppError> {
        let host = url.strip_prefix("https://").or_else(|| url.strip_prefix("http://"));
        if !host.is_some_and(|host| !host.is_empty() && !host.starts_with('/')) {
            return Err(AppError::InvalidInput("Only http and https links can be shortened".into()));
        }
        let link = self.link_dal.create(&(self.new_code)(), url)?;
        Ok(ShortLink { short_url: format!("{}/{}", self.base_url, link.code), code: link.code })
    }
}

#[cfg(test)]
mod tests {
    use std::sync::Mutex;

    use super::*;
    use crate::entities::link::Link;

    #[derive(Default)]
    struct FakeLinkDal(Mutex<Vec<(String, String)>>);

    impl LinkDal for FakeLinkDal {
        fn create(&self, code: &str, url: &str) -> Result<Link, AppError> {
            self.0.lock().unwrap().push((code.into(), url.into()));
            Ok(Link { code: code.into(), url: url.into(), clicks: 0 })
        }
        fn find_by_code(&self, _: &str) -> Result<Option<Link>, AppError> {
            unimplemented!()
        }
        fn add_click(&self, _: &str) -> Result<(), AppError> {
            unimplemented!()
        }
    }

    fn shorten_link(dal: Arc<FakeLinkDal>) -> ShortenLink {
        ShortenLink::new(dal, Arc::new(|| "abc123".into()), "https://s.example".into())
    }

    #[test]
    fn saves_the_url_under_a_new_code() {
        let dal = Arc::new(FakeLinkDal::default());
        let short = shorten_link(dal.clone()).run("https://example.com/a/long/path").unwrap();

        assert_eq!(short, ShortLink { code: "abc123".into(), short_url: "https://s.example/abc123".into() });
        assert_eq!(*dal.0.lock().unwrap(), [("abc123".into(), "https://example.com/a/long/path".into())]);
    }

    #[test]
    fn refuses_anything_but_http_and_https() {
        let result = shorten_link(Arc::new(FakeLinkDal::default())).run("javascript:alert(1)");

        assert!(matches!(result, Err(AppError::InvalidInput(_))));
    }
}
