use rusqlite::Row;
use serde::Serialize;

use crate::shared::infra::db::Db;

#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct Link {
    pub code: String,
    pub url: String,
    pub clicks: i64,
}

impl Link {
    pub fn from_row(row: &Row) -> rusqlite::Result<Self> {
        Ok(Self { code: row.get("code")?, url: row.get("url")?, clicks: row.get("clicks")? })
    }
}

/// Creates the links table. The app calls it once at startup.
pub fn migrate_links(db: &Db) {
    let sql = "CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)";
    db.lock().unwrap().execute(sql, []).expect("links table");
}
