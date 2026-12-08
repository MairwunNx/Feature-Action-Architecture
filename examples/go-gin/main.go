package main

import (
	"faa-example/links/internal/app"
	"faa-example/links/internal/shared/infra"

	"go.uber.org/fx"
)

func main() {
	fx.New(fx.Supply(infra.LoadConfig()), app.Module, fx.Invoke(app.Serve)).Run()
}
