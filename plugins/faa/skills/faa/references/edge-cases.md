# Edge cases

What the five rules leave open. Apply these when a case below comes up.

## Actions and features

- **Never call an action from an action.** Move the shared step down to `entities/{name}/lib/` and call it from both. When a scenario needs what two actions do, make it its own feature that calls their building blocks: DALs, queries, entity lib.
- **Never import a feature into another feature, unless nothing else works.** Allowed only when moving the code down would take a refactor out of proportion to the change, or the shared part doesn’t exist yet. Then mark it at the import (`// FAA exception: <why>, move to entities/x/lib`), keep it to one function or type, never the whole feature, and remove it the next time you touch the code. The same escape hatch applies to every rule. In a review, report a marked exception as a note and an unmarked one as a violation.
- **Make trivial CRUD a feature with an action anyway.** A three-line action that only calls the DAL keeps the scenario’s shape when rules arrive.
- **Read another feature’s data through the entity:** its DAL, its `lib/`, or a query of your own. Never through the feature that writes it.

## Queries, joins, aggregates

- **Place a query by owner, not by shape.** The DAL is narrow CRUD of its own table: create, read by id or unique key, update, delete. Every query a scenario defines (filter, sort, rank, pagination, search, aggregate), even a simple filter, starts in `features/{name}/db/`. Move it to `entities/{name}/lib/queries` the day a second feature needs it.
- **Joins are SQL, not imports.** A join one feature needs goes in that feature’s `db/` as one query. A join 2+ features need goes in `entities/{name}/lib/queries` of the entity whose rows it returns (orders with buyer names → `entities/order/lib/queries`). It may read the other table in SQL but never imports the other entity’s code. Keep joins out of the DAL.
- **Assemble in the action only for one row or a few** (two DAL calls). For lists, write a join query, never one DAL call per row.
- **Keep only the other entity’s id in a model by default.** When the ORM needs the relation for joins (Django `ForeignKey`, JPA `@ManyToOne`, EF navigation properties), a model may reference another entity’s model: model to model only, no DAL, no lib, no logic. Use string references where the ORM allows them (`"user.User"`).
- **Treat an aggregate as one entity.** An order with its lines is `entities/order`: its DAL loads and saves the whole order with its lines. The lines get no entity or DAL of their own.

## Transactions and side effects

- **Open the transaction in the action, never in a handler or a DAL.** Take a transaction runner from `shared/infra` (`tx.run(async (t) => …)`) and pass the handle to every DAL called inside. Or use the stack’s idiom: Spring `@Transactional` on the action class, one EF `DbContext` per request, a `Querier` interface over `*sql.Tx` in Go.
- **Make a side effect a step of the same action.** Send the email, publish the event, call the webhook through a port injected from `shared/infra` (`Mailer`, `EventBus`). “Create an order and email the buyer” is one feature, `create-order`, with one action that saves and calls `mailer.send`. The port and driver live in `shared/infra`, what the message says lives in the feature.
- **Use an outbox when the effect must survive a crash or must not slow the request.** The action writes an outbox row or enqueues a job in its transaction, and a worker that `app/` starts sends it.

## Entry points

- **Model cron jobs, queue consumers, and CLI commands as actions** in a feature named after the verb: `features/expire-links/expire-links.action.ts`. Put the trigger (schedule, consumer, command) in the feature next to `api/`, in `jobs/` or `consumer/`, and keep it as thin as a handler. The scheduler and queue machinery live in `shared/infra`, `app/` registers the trigger.
- **Treat a webhook as plain HTTP:** a handler in the feature’s `api/`.

## Validation, errors, auth

- **Check the shape in the handler** (types, required fields, parsing) and throw `InvalidInput`. **Check business rules in the action.** `app/` maps both to 400.
- **Keep base errors in `shared/lib/errors`.** A feature may define its own error that extends a base error. `app/` maps the base types to status codes once. No feature imports another feature’s error.
- **Authenticate in a middleware in `shared/api`**, attached in `app/`. The handler passes the current user to the action as a parameter. **Authorize in the action**: “only the owner edits a link” is a business rule.

## Data shapes and versions

- **Keep request and response shapes in the feature’s `api/`.** The handler parses page parameters, the query applies them, the action returns plain values. Never share DTOs between features.
- **Version an API by behaviour:** a v2 that changes behaviour is a new feature, a v2 that only changes the shape is a new handler over the same action. `app/` registers the prefix.

## Infrastructure

- **Let the entity own its schema.** A migration tool or app startup runs it (`migrateLinks` in the TS example), never a DAL constructor.
- **Load config in `shared/infra/config`.** An action gets the config it needs through its parameters, never from the environment. The whole `Config` object is fine, as `shorten-link` takes it in the TS example.
- **Add caching as a decorator** around a query or a DAL. The generic cache helper lives in `shared/`, `app/` wires the decorator in place of the original, and the action never knows about the cache.
- **Move code down the day a second feature needs it.** If it speaks the domain (names an entity or a business term such as a price or a discount), it goes to `entities/{name}/lib/` of the entity it is about. If it is technical (dates, retry, slugify, money arithmetic, a mailer port, HTTP middleware), it goes to `shared/`. `shared/` holds no business rules. A rule that spans several entities goes to the entity that owns the result, or stays in the action if one feature uses it.
- **Give each service its own four layers.** Share code between services as a package that each service’s `shared/` wraps like any external dependency.

## Tests

- Actions: unit tests with hand-written fakes.
- Handlers, the DAL, the queries, and the wiring: one end-to-end test that runs the real wiring against an in-memory database.
- A query with real logic (a ranking, a filter, a join) may get its own integration test against an in-memory database. Plain CRUD needs none.
