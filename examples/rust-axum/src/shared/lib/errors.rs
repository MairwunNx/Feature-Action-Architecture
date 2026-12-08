/// The errors an action may return. The app layer turns them into HTTP codes.
#[derive(Debug)]
pub enum AppError {
    /// The input breaks a business rule. The app answers 400.
    InvalidInput(String),
    /// The thing the client asked for doesn’t exist. The app answers 404.
    NotFound(String),
    /// The database failed. The app answers 500.
    Db(rusqlite::Error),
}

impl From<rusqlite::Error> for AppError {
    fn from(error: rusqlite::Error) -> Self {
        Self::Db(error)
    }
}
