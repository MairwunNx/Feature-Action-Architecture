use std::sync::Arc;

use crate::entities::link::LinkDal;
use crate::shared::lib::errors::AppError;

/// Finds where a short code leads and counts the click.
pub struct OpenLink {
    link_dal: Arc<dyn LinkDal>,
}

impl OpenLink {
    pub fn new(link_dal: Arc<dyn LinkDal>) -> Self {
        Self { link_dal }
    }

    pub fn run(&self, code: &str) -> Result<String, AppError> {
        let link = self.link_dal.find_by_code(code)?.ok_or_else(|| AppError::NotFound(format!("No link {code}")))?;
        self.link_dal.add_click(code)?;
        Ok(link.url)
    }
}

#[cfg(test)]
mod tests {
    use std::sync::Mutex;

    use super::*;
    use crate::entities::link::Link;

    struct FakeLinkDal(Mutex<Vec<Link>>);

    impl LinkDal for FakeLinkDal {
        fn create(&self, _: &str, _: &str) -> Result<Link, AppError> {
            unimplemented!()
        }
        fn find_by_code(&self, code: &str) -> Result<Option<Link>, AppError> {
            Ok(self.0.lock().unwrap().iter().find(|link| link.code == code).cloned())
        }
        fn add_click(&self, code: &str) -> Result<(), AppError> {
            self.0.lock().unwrap().iter_mut().filter(|link| link.code == code).for_each(|link| link.clicks += 1);
            Ok(())
        }
    }

    #[test]
    fn returns_the_url_and_counts_the_click() {
        let dal = Arc::new(FakeLinkDal(Mutex::new(vec![Link { code: "abc123".into(), url: "https://example.com/".into(), clicks: 0 }])));

        assert_eq!(OpenLink::new(dal.clone()).run("abc123").unwrap(), "https://example.com/");
        assert_eq!(dal.0.lock().unwrap()[0].clicks, 1);
    }

    #[test]
    fn an_unknown_code_is_not_found() {
        let result = OpenLink::new(Arc::new(FakeLinkDal(Mutex::new(Vec::new())))).run("nope");

        assert!(matches!(result, Err(AppError::NotFound(_))));
    }
}
