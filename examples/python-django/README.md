# FAA example: Python + Django

A link shortener in Python and Django, wired with plain factory functions in `app/container.py`.

## Run

```sh
uv run manage.py test
uv run python -m app.main
```

```sh
curl -X POST localhost:3000/links -H 'content-type: application/json' -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl localhost:3000/links/top
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`app/`](app) | `container.py` wires the factories, `urls.py` registers the routes, `errors.py` maps the shared errors to 400 and 404 |
| Features | [`features/`](features) | One scenario each: `shorten_link`, `open_link`, `top_links` with its own query in `db/queries.py` |
| Entities | [`entities/link/`](entities/link) | The Django model, its migration in `migrations/`, and a DAL with generic CRUD only. `app/main.py` runs the migrations at startup, and the test runner runs them for the tests |
| Shared | [`shared/`](shared) | `infra/` holds the config and the database settings, `lib/` the code generator and the two errors |

## How FAA maps to Django

- Each action is a factory: `make_shorten_link(link_dal, new_code, config)` takes its dependencies as parameters and returns the function that does the work. No DI library.
- A view is a factory too. It receives the action, parses the request, and writes the response.
- A feature exports its factories from `__init__.py` through `__all__`. The rest of the package is its own business.
- `app/container.py` builds the views once, and `app/urls.py` registers them as routes.
- Each action has a unit test next to it, in its feature’s `tests.py`, with a hand-written fake instead of the database. `app/tests.py` runs the whole app end to end.
