# Structure

## A feature

```
features/{feature-name}/
├── {verb}.action        # the business logic, one scenario
├── api/handler          # parse → call the action → respond
├── db/queries           # only if this feature runs its own queries
├── lib/                 # only if the feature needs local helpers
├── types                # request and response types of this feature
└── index                # the public surface: TS/JS only, other stacks use access modifiers
```

- Add `db/` and `lib/` only when the feature needs them.
- A group of features is a plain folder: `features/leaderboard/race/` and `features/leaderboard/ladder/` are two independent features. Neither imports the other.
- `index.ts` exports what `app/` needs, usually the action and handler factories. Nothing else imports a feature at all.

## An entity

```
entities/{entity-name}/
├── model                # the DB schema or the entity class, no logic
├── dal                  # generic CRUD: findById, findMany, create, update, delete
├── lib/                 # only if 2+ features share domain logic of this entity
│   ├── queries          # complex reads: getOrCreate, findWithRelations
│   ├── commands         # complex writes: deactivate, archive
│   └── helpers          # pure domain functions: normalize, validate, calculate
├── types
└── index                # TS/JS only
```

### DAL or lib?

| Method | Where | Why |
|---|---|---|
| `findAllActive()` | DAL | A simple filter, still CRUD |
| `findWithStats()` | `lib/queries` | An aggregation or a join goes beyond CRUD |
| `deactivateExpired()` | `lib/commands` | It holds a domain rule: what “expired” means |

A single query with a trivial filter belongs to the DAL. Anything with a domain rule or a join belongs to `lib/`, or to the feature if only one feature needs it.

## Shared

| Folder | What lives there |
|---|---|
| `shared/infra/` | The DB driver, the config, the logger, queue and cron mechanics |
| `shared/lib/` | Pure helpers (dates, encoding, money), shared error types |
| `shared/api/` | HTTP primitives: error responses, reusable middleware such as an auth guard. `app/` attaches them to routes |

## Where code goes

Ask from the top and stop at the first yes:

1. A pure helper: dates, math, encoding? → `shared/lib/`
2. A driver, the config, the logger? → `shared/infra/`
3. An HTTP primitive or a reusable middleware? → `shared/api/`, wired in `app/`
4. The DB schema or generic CRUD of one entity? → `entities/{name}/model`, `dal`
5. Domain logic of one entity that 2+ features use? → `entities/{name}/lib/`
6. A query only one feature needs? → `features/{name}/db/`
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
