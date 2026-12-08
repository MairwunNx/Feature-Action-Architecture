# FAA example: Go + Gin

A link shortener in Go with Gin, wired with uber-go/fx.

## Run

```sh
go test ./...
go run .
```

```sh
curl -X POST localhost:3000/links -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl localhost:3000/links/top
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`internal/app`](internal/app) | The fx wiring, the routes, the one place that maps errors to HTTP codes, the end-to-end test |
| Features | [`internal/features`](internal/features) | One package per scenario: `shortenlink`, `openlink`, `toplinks`, each with its action, a thin handler, and an fx module. `toplinks/db` holds the query only that feature needs |
| Entities | [`internal/entities/link`](internal/entities/link) | The `Link` model and its DAL with generic CRUD |
| Shared | [`internal/shared`](internal/shared) | `infra`: config and the SQLite connection. `lib`: the code generator and the two errors |

## How FAA maps to Go

- An action is a function type, built by a constructor that takes its dependencies as parameters. fx calls the constructors and passes each one what it asks for.
- Each feature exports only `Module` and `Handler`. The action is unexported and provided with `fx.Private`, so no other feature can ask for it.
- `internal/app/routes.go` registers the routes and maps `InvalidInputError` to 400 and `NotFoundError` to 404 in one middleware.
- `go.mod` declares the module, and `go.sum` pins every dependency.
