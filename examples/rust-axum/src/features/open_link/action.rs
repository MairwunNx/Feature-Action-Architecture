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
