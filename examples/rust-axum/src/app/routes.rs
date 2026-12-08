use axum::http::StatusCode;
use axum::response::{IntoResponse, Response};
use axum::routing::{get, post};
use axum::{Json, Router};
use serde::Serialize;

use super::container::Container;
use crate::features::{open_link, shorten_link, top_links};
use crate::shared::lib::errors::AppError;

/// Each handler gets only its own action as state.
pub fn router(container: Container) -> Router {
    Router::new()
        .route("/links", post(shorten_link::handle).with_state(container.shorten_link))
        .route("/links/top", get(top_links::handle).with_state(container.top_links))
        .route("/{code}", get(open_link::handle).with_state(container.open_link))
}

#[derive(Serialize)]
struct ErrorBody {
    error: String,
}

/// The one place where the shared errors become HTTP codes.
impl IntoResponse for AppError {
    fn into_response(self) -> Response {
        let (status, message) = match self {
            AppError::InvalidInput(message) => (StatusCode::BAD_REQUEST, message),
            AppError::NotFound(message) => (StatusCode::NOT_FOUND, message),
            AppError::Db(error) => (StatusCode::INTERNAL_SERVER_ERROR, error.to_string()),
        };
        (status, Json(ErrorBody { error: message })).into_response()
    }
}
