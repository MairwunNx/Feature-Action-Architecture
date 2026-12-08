mod app;
mod entities;
mod features;
mod shared;

#[tokio::main]
async fn main() {
    app::run().await;
}
