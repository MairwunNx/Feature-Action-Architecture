use std::sync::Arc;

use crate::entities::link::{SqliteLinkDal, migrate_links};
use crate::features::{open_link::OpenLink, shorten_link::ShortenLink, top_links, top_links::TopLinks};
use crate::shared::{infra::config::Config, infra::db, lib::code};

/// The composition root: wires the layers bottom up, shared, entities, features.
pub struct Container {
    pub shorten_link: Arc<ShortenLink>,
    pub open_link: Arc<OpenLink>,
    pub top_links: Arc<TopLinks>,
}

impl Container {
    /// Opens the database, creates the table, and builds every action.
    pub fn new(config: &Config) -> Self {
        let db = db::open(&config.db_path);
        migrate_links(&db);
        let link_dal = Arc::new(SqliteLinkDal::new(db.clone()));
        Self {
            shorten_link: Arc::new(ShortenLink::new(link_dal.clone(), Arc::new(code::new_code), config.base_url.clone())),
            open_link: Arc::new(OpenLink::new(link_dal)),
            top_links: Arc::new(TopLinks::new(top_links::top_links_query(db))),
        }
    }
}
