package infra

import (
	"context"
	"database/sql"

	"go.uber.org/fx"
	_ "modernc.org/sqlite"
)

func OpenDB(lc fx.Lifecycle, cfg Config) (*sql.DB, error) {
	db, err := sql.Open("sqlite", cfg.DBPath)
	if err != nil {
		return nil, err
	}
	// One connection: SQLite writes one at a time, and ":memory:" lives in a single connection.
	db.SetMaxOpenConns(1)
	lc.Append(fx.StopHook(func(context.Context) error { return db.Close() }))
	return db, nil
}
