package link

import (
	"context"
	"database/sql"
	"errors"
)

// Dal is generic CRUD over links, nothing more.
type Dal interface {
	Create(ctx context.Context, code, url string) (Link, error)
	FindByCode(ctx context.Context, code string) (*Link, error)
	AddClick(ctx context.Context, code string) error
}

type dal struct{ db *sql.DB }

func NewDal(db *sql.DB) (Dal, error) {
	return &dal{db}, migrate(context.Background(), db)
}

func (d *dal) Create(ctx context.Context, code, url string) (Link, error) {
	_, err := d.db.ExecContext(ctx, "INSERT INTO links (code, url) VALUES (?, ?)", code, url)
	return Link{Code: code, URL: url}, err
}

func (d *dal) FindByCode(ctx context.Context, code string) (*Link, error) {
	var l Link
	err := d.db.QueryRowContext(ctx, "SELECT code, url, clicks FROM links WHERE code = ?", code).Scan(&l.Code, &l.URL, &l.Clicks)
	if errors.Is(err, sql.ErrNoRows) {
		return nil, nil
	}
	return &l, err
}

func (d *dal) AddClick(ctx context.Context, code string) error {
	_, err := d.db.ExecContext(ctx, "UPDATE links SET clicks = clicks + 1 WHERE code = ?", code)
	return err
}
