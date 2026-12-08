use crate::entities::link::Link;
use crate::shared::{infra::db::Db, lib::errors::AppError};

use super::db::queries;

/// The most opened links, at most ten.
pub struct TopLinks {
    db: Db,
}

impl TopLinks {
    pub fn new(db: Db) -> Self {
        Self { db }
    }

    pub fn run(&self, limit: Option<i64>) -> Result<Vec<Link>, AppError> {
        queries::top_links(&self.db, limit.unwrap_or(10).clamp(1, 10))
    }
}
