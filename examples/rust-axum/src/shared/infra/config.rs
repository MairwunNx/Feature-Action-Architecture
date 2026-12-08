use std::env;

pub struct Config {
    pub port: u16,
    pub base_url: String,
    pub db_path: String,
}

impl Config {
    pub fn from_env() -> Self {
        Self {
            port: env::var("PORT").ok().and_then(|port| port.parse().ok()).unwrap_or(3000),
            base_url: env::var("BASE_URL").unwrap_or_else(|_| "http://localhost:3000".into()),
            db_path: env::var("DB_PATH").unwrap_or_else(|_| "links.sqlite".into()),
        }
    }
}
