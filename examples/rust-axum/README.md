# FAA example: Rust + Axum

A link shortener in Rust with Axum and tokio, wired by hand in a composition root: actions are structs that hold their dependencies in `Arc`.

## Run

```sh
cargo test
cargo run
```

```sh
curl -i -X POST localhost:3000/links -H 'content-type: application/json' -d '{"url":"https://example.com/"}'
curl -i localhost:3000/<code>
curl localhost:3000/links/top
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | `src/app/` | `container.rs` creates the table and builds every action, `routes.rs` registers the routes and maps `AppError` to HTTP codes, `tests.rs` runs the end-to-end test |
| Features | `src/features/` | One folder per scenario: `action.rs` holds the logic, `api.rs` the thin handler, `top_links/db/queries.rs` the query only that feature needs. Each `action.rs` ends with its unit test |
| Entities | `src/entities/link/` | The `Link` model with `migrate_links`, which creates the table, and the `LinkDal` trait with its SQLite CRUD |
| Shared | `src/shared/` | `infra/` for config and the database, `lib/` for the code generator and `AppError` |

## How FAA maps to Rust

- Each action is a struct with one public method, `run`. Its `new` takes the dependencies, and `app/container.rs` passes them in.
- A handler gets only its own action through Axum’s `State`, set per route with `with_state`.
- A feature’s `mod.rs` re-exports the action and the handler. Its `db` module stays private to the feature: `top_links` re-exports only the constructor of the query, so `app/container.rs` can wire it.
- A handler takes the extractor’s result and turns a body that isn’t JSON, or a `limit` that isn’t an integer, into `AppError::InvalidInput`.
- `LinkDal` is a trait and `TopLinksQuery` a boxed `Fn`, so the actions’ unit tests pass hand-written fakes instead of SQLite.
