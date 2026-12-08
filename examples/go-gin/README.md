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
| App | [`internal/app`](internal/app) | The fx wiring, which also creates the table at startup, the routes, the one place that maps errors to HTTP codes, the end-to-end test |
| Features | [`internal/features`](internal/features) | One package per scenario: `shortenlink`, `openlink`, `toplinks`, each with its action, its unit test with plain fakes, a thin handler, and an fx module. `toplinks/internal/db` holds the query only that feature needs |
| Entities | [`internal/entities/link`](internal/entities/link) | The `Link` model with `Migrate`, which creates the table, and its DAL with generic CRUD |
| Shared | [`internal/shared`](internal/shared) | `infra`: config and the SQLite connection. `lib`: the code generator and the two errors |

## How FAA maps to Go

- An action is a function type, built by a constructor that takes its dependencies as parameters. fx calls the constructors and passes each one what it asks for.
- Each feature exports only `Module` and `Handler`. The action is unexported and provided with `fx.Private`, so no other feature can ask for it. The query sits in an `internal` directory, so the Go compiler keeps every other package from importing it.
- A handler parses the request and reports `InvalidInputError` when the body isn’t JSON with a `url` or the `limit` isn’t an integer.
- `internal/app/routes.go` registers the routes and maps `InvalidInputError` to 400 and `NotFoundError` to 404 in one middleware.
- `go.mod` declares the module, and `go.sum` pins every dependency.
