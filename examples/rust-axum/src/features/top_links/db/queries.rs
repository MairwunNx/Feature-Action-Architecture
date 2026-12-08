use std::sync::Arc;

use crate::entities::link::Link;
use crate::shared::{infra::db::Db, lib::errors::AppError};

/// The top-links query is a dependency, so the action's test can pass a fake.
pub type TopLinksQuery = Arc<dyn Fn(i64) -> Result<Vec<Link>, AppError> + Send + Sync>;

/// Only this feature ranks links, so the query lives here and not in the entity.
pub fn top_links_query(db: Db) -> TopLinksQuery {
    Arc::new(move |limit| {
        let db = db.lock().unwrap();
        let mut query = db.prepare("SELECT code, url, clicks FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?1")?;
        let links = query.query_map([limit], Link::from_row)?.collect::<Result<_, _>>()?;
        Ok(links)
    })
}
