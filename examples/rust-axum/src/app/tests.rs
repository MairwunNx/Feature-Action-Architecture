use axum::body::{Body, to_bytes};
use axum::http::{Request, StatusCode, header};
use serde_json::{Value, json};
use tower::ServiceExt;

use super::{container::Container, routes::router};
use crate::shared::infra::config::Config;

async fn send(app: &axum::Router, request: Request<Body>) -> (StatusCode, Option<String>, Value) {
    let response = app.clone().oneshot(request).await.unwrap();
    let location = response.headers().get(header::LOCATION).map(|value| value.to_str().unwrap().to_owned());
    let status = response.status();
    let bytes = to_bytes(response.into_body(), usize::MAX).await.unwrap();
    (status, location, serde_json::from_slice(&bytes).unwrap_or(Value::Null))
}

fn get(uri: &str) -> Request<Body> {
    Request::get(uri).body(Body::empty()).unwrap()
}

#[tokio::test]
async fn a_short_link_redirects_and_shows_up_in_the_top() {
    let config = Config { port: 0, base_url: "https://s.example".into(), db_path: ":memory:".into() };
    let app = router(Container::new(&config));

    let create = Request::post("/links")
        .header(header::CONTENT_TYPE, "application/json")
        .body(Body::from(r#"{"url":"https://example.com/"}"#))
        .unwrap();
    let (status, _, created) = send(&app, create).await;
    assert_eq!(status, StatusCode::CREATED);
    let code = created["code"].as_str().unwrap();

    let (status, location, _) = send(&app, get(&format!("/{code}"))).await;
    assert_eq!(status, StatusCode::FOUND);
    assert_eq!(location.as_deref(), Some("https://example.com/"));

    let (_, _, top) = send(&app, get("/links/top")).await;
    assert_eq!(top, json!([{ "code": code, "url": "https://example.com/", "clicks": 1 }]));

    let (status, _, _) = send(&app, get("/nope")).await;
    assert_eq!(status, StatusCode::NOT_FOUND);
}

#[tokio::test]
async fn bad_input_answers_400() {
    let config = Config { port: 0, base_url: "https://s.example".into(), db_path: ":memory:".into() };
    let app = router(Container::new(&config));

    let (status, _, body) = send(&app, get("/links/top?limit=abc")).await;
    assert_eq!(status, StatusCode::BAD_REQUEST);
    assert!(body["error"].is_string());

    let not_json = Request::post("/links").header(header::CONTENT_TYPE, "application/json").body(Body::from("not json")).unwrap();
    let (status, _, body) = send(&app, not_json).await;
    assert_eq!(status, StatusCode::BAD_REQUEST);
    assert!(body["error"].is_string());
}
