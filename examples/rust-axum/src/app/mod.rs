mod container;
mod routes;
#[cfg(test)]
mod tests;

use crate::shared::infra::config::Config;

pub async fn run() {
    let config = Config::from_env();
    let listener = tokio::net::TcpListener::bind(("0.0.0.0", config.port)).await.expect("port is free");
    println!("Listening on http://localhost:{}", config.port);
    axum::serve(listener, routes::router(container::Container::new(&config))).await.expect("server runs");
}
