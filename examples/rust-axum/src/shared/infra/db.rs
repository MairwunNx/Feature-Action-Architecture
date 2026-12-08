use std::sync::{Arc, Mutex};

use rusqlite::Connection;

/// One connection behind a mutex: SQLite writes one at a time anyway.
pub type Db = Arc<Mutex<Connection>>;

pub fn open(path: &str) -> Db {
    Arc::new(Mutex::new(Connection::open(path).expect("database opens")))
}
