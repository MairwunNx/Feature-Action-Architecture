use std::sync::Arc;

use axum::Json;
use axum::extract::{Query, State};
use serde::Deserialize;

use super::action::TopLinks;
use crate::entities::link::Link;
use crate::shared::lib::errors::AppError;

#[derive(Deserialize)]
pub struct TopQuery {
    limit: Option<i64>,
}

pub async fn handle(State(top_links): State<Arc<TopLinks>>, Query(query): Query<TopQuery>) -> Result<Json<Vec<Link>>, AppError> {
    Ok(Json(top_links.run(query.limit)?))
}
