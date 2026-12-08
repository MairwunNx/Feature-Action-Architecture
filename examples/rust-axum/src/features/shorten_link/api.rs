use std::sync::Arc;

use axum::Json;
use axum::extract::State;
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
    Json(request): Json<ShortenRequest>,
) -> Result<impl IntoResponse, AppError> {
    Ok((StatusCode::CREATED, Json(shorten_link.run(&request.url)?)))
}
