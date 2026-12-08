# FAA example: TypeScript + Bun

A link shortener in TypeScript on Bun, wired with typed-inject.

## Run

```sh
bun install
bun run check
bun start
```

```sh
curl -X POST localhost:3000/links -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl localhost:3000/links/top
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`src/app`](src/app) | The typed-inject container that also creates the table at startup, the Bun server with its routes, the one place that maps errors to HTTP codes, the end-to-end test |
| Features | [`src/features`](src/features) | One folder per scenario: `shorten-link`, `open-link`, `top-links`, each with its action, its unit test with plain fakes, a thin handler, and an `index.ts`. `top-links/db` holds the query only that feature needs |
| Entities | [`src/entities/link`](src/entities/link) | The `Link` model with `migrateLinks`, which creates the table, and its DAL with generic CRUD |
| Shared | [`src/shared`](src/shared) | `infra`: the config and the SQLite connection. `lib`: the code generator and the two errors |

## How FAA maps to TypeScript

- A factory takes its dependencies as positional parameters and lists their tokens in `inject`, in the same order. typed-inject passes them by position, so `(deps: Deps) => …` doesn’t work.
- Each feature exports its action and handler factories from `index.ts`. Nothing else in the feature leaves it.
- A handler parses the request and throws `InvalidInput` when the body isn’t JSON with a `url` or the `limit` isn’t an integer.
- `src/app/server.ts` registers the routes and maps `InvalidInput` to 400 and `NotFound` to 404.
- `bun.lock` pins every dependency, and `package.json` pins Bun itself.
