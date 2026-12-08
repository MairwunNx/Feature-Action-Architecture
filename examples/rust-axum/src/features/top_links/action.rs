use crate::entities::link::Link;
use crate::shared::lib::errors::AppError;

use super::db::queries::TopLinksQuery;

/// The most opened links, at most ten.
pub struct TopLinks {
    top_links_query: TopLinksQuery,
}

impl TopLinks {
    pub fn new(top_links_query: TopLinksQuery) -> Self {
        Self { top_links_query }
    }

    pub fn run(&self, limit: Option<i64>) -> Result<Vec<Link>, AppError> {
        (self.top_links_query)(limit.unwrap_or(10).clamp(1, 10))
    }
}

#[cfg(test)]
mod tests {
    use std::sync::{Arc, Mutex};

    use super::*;

    #[test]
    fn passes_the_limit_clamped_to_1_to_10() {
        let limits = Arc::new(Mutex::new(Vec::new()));
        let seen = limits.clone();
        let top_links = TopLinks::new(Arc::new(move |limit| {
            seen.lock().unwrap().push(limit);
            Ok(Vec::new())
        }));

        for limit in [None, Some(3), Some(0), Some(50)] {
            top_links.run(limit).unwrap();
        }

        assert_eq!(*limits.lock().unwrap(), [10, 3, 1, 10]);
    }
}
