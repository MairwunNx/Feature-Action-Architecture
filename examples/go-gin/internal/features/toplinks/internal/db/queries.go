package db

import (
	"context"
	"database/sql"

	"faa-example/links/internal/entities/link"
)

type TopLinksQuery func(ctx context.Context, limit int) ([]link.Link, error)

// NewTopLinksQuery: only this feature ranks links, so the query lives here and not in the entity.
func NewTopLinksQuery(conn *sql.DB) TopLinksQuery {
	return func(ctx context.Context, limit int) ([]link.Link, error) {
		rows, err := conn.QueryContext(ctx, "SELECT code, url, clicks FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?", limit)
		if err != nil {
			return nil, err
		}
		defer rows.Close()
		links := []link.Link{}
		for rows.Next() {
			var l link.Link
			if err := rows.Scan(&l.Code, &l.URL, &l.Clicks); err != nil {
				return nil, err
			}
			links = append(links, l)
		}
		return links, rows.Err()
	}
}
