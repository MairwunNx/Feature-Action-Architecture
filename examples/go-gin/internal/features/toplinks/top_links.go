package toplinks

import (
	"context"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/features/toplinks/internal/db"
)

// topLinks returns the most opened links, at most ten.
type topLinks func(ctx context.Context, limit int) ([]link.Link, error)

func newTopLinks(query db.TopLinksQuery) topLinks {
	return func(ctx context.Context, limit int) ([]link.Link, error) {
		return query(ctx, min(max(limit, 1), 10))
	}
}
