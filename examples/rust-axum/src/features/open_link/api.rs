use std::sync::Arc;

use axum::extract::{Path, State};
use axum::http::{StatusCode, header};
use axum::response::IntoResponse;

use super::action::OpenLink;
use crate::shared::lib::errors::AppError;

pub async fn handle(State(open_link): State<Arc<OpenLink>>, Path(code): Path<String>) -> Result<impl IntoResponse, AppError> {
    Ok((StatusCode::FOUND, [(header::LOCATION, open_link.run(&code)?)]))
}
