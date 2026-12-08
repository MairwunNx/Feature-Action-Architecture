mod dal;
mod model;

pub use dal::{LinkDal, SqliteLinkDal};
pub use model::{Link, migrate_links};
