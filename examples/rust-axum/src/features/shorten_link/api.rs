use std::sync::Arc;

use axum::Json;
use axum::extract::State;
use axum::extract::rejection::JsonRejection;
use axum::http::StatusCode;
use axum::response::IntoResponse;
use serde::Deserialize;

use super::action::ShortenLink;
use crate::shared::lib::errors::AppError;

#[derive(Deserialize)]
pub struct ShortenRequest {
    url: String,
}

pub async fn handle(
    State(shorten_link): State<Arc<ShortenLink>>,
    request: Result<Json<ShortenRequest>, JsonRejection>,
) -> Result<impl IntoResponse, AppError> {
    let Json(request) =
        request.map_err(|_| AppError::InvalidInput(r#"The body must be JSON like {"url": "https://example.com/"}"#.into()))?;
    Ok((StatusCode::CREATED, Json(shorten_link.run(&request.url)?)))
}
