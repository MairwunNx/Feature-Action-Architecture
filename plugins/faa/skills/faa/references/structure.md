# Structure

## A feature

```
features/{feature-name}/
├── {verb}.action        # the business logic, one scenario
├── api/handler          # parse → call the action → respond, with the request and response types
├── db/queries           # only if this feature runs its own queries
├── lib/                 # only if the feature needs local helpers
├── types                # the action’s own input and result types, only if it needs them
└── index                # the public surface: TS/JS only, other stacks use access modifiers
```

- Add `db/` and `lib/` only when the feature needs them.
- A group of features is a plain folder: `features/leaderboard/race/` and `features/leaderboard/ladder/` are two independent features. Neither imports the other.
- `index.ts` exports what `app/` needs, usually the action and handler factories. Nothing else imports a feature at all.
- Request and response shapes (DTOs) belong to the feature’s `api/`. The action takes and returns plain values or its own small types. Features never share DTOs.

## An entity

```
entities/{entity-name}/
├── model                # the entity class and its schema or migration, no logic
├── dal                  # generic CRUD of its own table: create, findById, findByCode, update, delete
├── lib/                 # only if 2+ features share code of this entity
│   ├── queries          # reads 2+ features run: getOrCreate, a join, a filter
│   ├── commands         # complex writes: deactivate, archive
│   └── helpers          # pure domain functions: normalize, validate, calculate
├── types
└── index                # TS/JS only
```

### DAL or lib?

| Method | Where | Why |
|---|---|---|
| `findByCode()` | DAL | A read by a unique key: CRUD |
| `findAllActive()` | `features/{name}/db/` | A filter a scenario defines. It moves to `lib/queries` when a second feature runs it |
| `findWithStats()` | `lib/queries` | A join or an aggregate that 2+ features run |
| `deactivateExpired()` | `lib/commands` | It holds a domain rule: what “expired” means |

A query goes by its owner, not by its shape. The DAL keeps create, read by id or by a unique key, update, and delete. Every other query starts in the feature that runs it, even a simple filter, and moves to `lib/queries` when a second feature needs it. The DAL creates no tables: the entity owns its schema, and `app/` runs it at startup, or the stack’s migration tool does.

## Shared

| Folder | What lives there |
|---|---|
| `shared/infra/` | The DB driver, the config, the logger, ports such as a mailer or an event bus with their drivers, queue and cron mechanics |
| `shared/lib/` | Technical helpers that know no domain term (dates, encoding, retries, money arithmetic), shared error types. No business rules |
| `shared/api/` | HTTP primitives: error responses, reusable middleware such as an auth guard. `app/` attaches them to routes |

## Where code goes

Ask from the top and stop at the first yes:

1. A pure helper that knows no domain term: dates, math, encoding? → `shared/lib/`
2. A driver, the config, the logger, a port such as a mailer? → `shared/infra/`
3. An HTTP primitive or a reusable middleware? → `shared/api/`, wired in `app/`
4. The DB schema or generic CRUD of one entity? → `entities/{name}/model`, `dal`
5. Domain logic or a query of one entity that 2+ features use? → `entities/{name}/lib/`
6. A query only one feature needs, even a simple filter? → `features/{name}/db/`
7. Parse a request, call the action, respond? → `features/{name}/api/handler`
8. The business scenario itself? → `features/{name}/{verb}.action`

## Naming

| Element | Pattern | Examples |
|---|---|---|
| Action | the verb | `shorten-link.action.ts`, `ShortenLinkAction.kt`, `shorten_link_action.py` |
| Handler | `handler` in `api/`, or the stack’s controller name | `api/handler.ts`, `ShortenLinkHandler.java` |
| Model | `model` or the entity name | `model.ts`, `Link.cs` |
| DAL | `dal` | `dal.ts`, `LinkDal.kt`, `dal.go` |
| Feature query | `queries` or `pipelines` in `db/` | `features/top-links/db/queries.ts` |

Go packages and Python modules can’t hold hyphens: `shortenlink`, `shorten_link`. Keep the four layer folders recognisable in every stack.
