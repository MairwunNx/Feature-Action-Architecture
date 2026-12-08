package app

import (
	"context"
	"database/sql"
	"log"
	"net"
	"net/http"

	"faa-example/links/internal/entities/link"
	"faa-example/links/internal/features/openlink"
	"faa-example/links/internal/features/shortenlink"
	"faa-example/links/internal/features/toplinks"
	"faa-example/links/internal/shared/infra"
	"faa-example/links/internal/shared/lib"

	"github.com/gin-gonic/gin"
	"go.uber.org/fx"
)

// Module wires the layers bottom up: shared, entities, features. Then it creates the table.
var Module = fx.Options(
	fx.Supply(lib.NewCode(lib.RandomCode)),
	fx.Provide(infra.OpenDB, link.NewDal, newRouter),
	fx.Invoke(func(db *sql.DB) error { return link.Migrate(context.Background(), db) }),
	shortenlink.Module,
	openlink.Module,
	toplinks.Module,
)

// Serve starts the HTTP server with the app and stops it with the app.
func Serve(lc fx.Lifecycle, cfg infra.Config, router *gin.Engine) {
	srv := &http.Server{Addr: ":" + cfg.Port, Handler: router}
	lc.Append(fx.Hook{
		OnStart: func(context.Context) error {
			ln, err := net.Listen("tcp", srv.Addr)
			if err != nil {
				return err
			}
			log.Printf("Listening on %s", ln.Addr())
			go srv.Serve(ln)
			return nil
		},
		OnStop: srv.Shutdown,
	})
}
