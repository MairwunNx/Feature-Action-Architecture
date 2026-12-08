use crate::entities::link::Link;
use crate::shared::{infra::db::Db, lib::errors::AppError};

/// Only this feature ranks links, so the query lives here and not in the entity.
pub fn top_links(db: &Db, limit: i64) -> Result<Vec<Link>, AppError> {
    let db = db.lock().unwrap();
    let mut query = db.prepare("SELECT code, url, clicks FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?1")?;
    let links = query.query_map([limit], Link::from_row)?.collect::<Result<_, _>>()?;
    Ok(links)
}
