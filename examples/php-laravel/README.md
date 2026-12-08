# FAA example: PHP + Laravel

A link shortener in PHP and Laravel, wired with constructor injection through the Laravel service container.

## Run

```sh
composer install
composer test
composer start   # http://localhost:3000 (PORT overrides it), the links go to links.sqlite
```

```sh
curl -X POST localhost:3000/links -H 'Content-Type: application/json' -d '{"url":"https://example.com/"}'
curl -i localhost:3000/<code>
curl 'localhost:3000/links/top?limit=5'
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`app/App/`](app/App), [`bootstrap/app.php`](bootstrap/app.php) | `Container` binds the config and the database and creates the table once, `Server` registers the routes and maps the two shared errors to 400 and 404 |
| Features | [`app/Features/`](app/Features) | One scenario each: an action with `__invoke`, a thin handler in `Api/`, and the feature’s own query in `TopLinks/Db/` |
| Entities | [`app/Entities/Link/`](app/Entities/Link) | The `Link` model with its `migrate`, and `LinkDal` with generic CRUD only |
| Shared | [`app/Shared/`](app/Shared) | `Infra`: config and the SQLite connection. `Lib`: the code generator and the two errors |

## How FAA maps to Laravel

- The container builds actions, handlers, and the DAL from their constructors. Only the config and the `ConnectionInterface` need a binding.
- Actions are final classes with `__invoke`, and the handlers are invokable controllers that call them.
- PHP has no package visibility, so a feature’s public surface is its handler: the routes and other layers never reach into `Db/`.
- `app/App/Server.php` registers the routes, and `bootstrap/app.php` hands it to Laravel.
- Each action has a unit test in `tests/Features/` with a hand-written fake instead of the database. `tests/App/AppTest.php` runs the whole app end to end.
