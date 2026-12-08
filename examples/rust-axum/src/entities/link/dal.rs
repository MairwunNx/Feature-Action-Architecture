use rusqlite::OptionalExtension;

use super::model::{Link, migrate_links};
use crate::shared::{infra::db::Db, lib::errors::AppError};

/// Generic CRUD over links, nothing more. A trait, so an action's test can pass a fake.
pub trait LinkDal: Send + Sync {
    fn create(&self, code: &str, url: &str) -> Result<Link, AppError>;
    fn find_by_code(&self, code: &str) -> Result<Option<Link>, AppError>;
    fn add_click(&self, code: &str) -> Result<(), AppError>;
}

pub struct SqliteLinkDal {
    db: Db,
}

impl SqliteLinkDal {
    pub fn new(db: Db) -> Self {
        migrate_links(&db);
        Self { db }
    }
}

impl LinkDal for SqliteLinkDal {
    fn create(&self, code: &str, url: &str) -> Result<Link, AppError> {
        let sql = "INSERT INTO links (code, url) VALUES (?1, ?2) RETURNING code, url, clicks";
        Ok(self.db.lock().unwrap().query_row(sql, [code, url], Link::from_row)?)
    }

    fn find_by_code(&self, code: &str) -> Result<Option<Link>, AppError> {
        let sql = "SELECT code, url, clicks FROM links WHERE code = ?1";
        Ok(self.db.lock().unwrap().query_row(sql, [code], Link::from_row).optional()?)
    }

    fn add_click(&self, code: &str) -> Result<(), AppError> {
        self.db.lock().unwrap().execute("UPDATE links SET clicks = clicks + 1 WHERE code = ?1", [code])?;
        Ok(())
    }
}
