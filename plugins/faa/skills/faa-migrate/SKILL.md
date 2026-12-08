---
name: faa-migrate
description: Move existing backend code to Feature-Action Architecture without changing what it does – split a service into actions, move queries to where they’re used, make dependencies explicit, and fix wrong imports. Use when the user asks to migrate, refactor, or restructure a service, controller, repository, module, or a whole project to FAA.
argument-hint: "[what to move, e.g. “UserService” or “the orders module”]"
---

# faa-migrate

Move existing code to Feature-Action Architecture. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. An empty request means: ask which service or module to start with, and suggest the one that hurts most, for example the biggest service.

**The behaviour stays the same.** Routes, request and response formats, status codes, and database writes don’t change. A migration that changes behaviour is two changes: do the migration, then ask about the rest.

## 1. Read

- Load the `faa` skill, then `references/structure.md`, `references/dependency-injection.md`, `references/anti-patterns.md`, `references/testing.md`, and the section of the project’s stack in `references/stacks.md`.
- Read the code you move and everything that calls it. Find the tests that cover it and how to run them.
- If the project has no FAA layout yet, the first migration creates `app/`, `features/`, `entities/`, and `shared/` next to the old folders. Old and new code live side by side until the last service moves.

## 2. Inventory and plan

List every method of the service, controller, or repository, with its callers, and sort each one:

| Kind | Goes to |
|---|---|
| A scenario a client triggers | `features/{name}/{verb}.action`, one feature each |
| Create, read by id or by a unique key, update, delete of one entity | `entities/{name}/dal` |
| Domain logic or a query 2+ features share | `entities/{name}/lib/` |
| A query only one scenario runs, even a simple filter | `features/{name}/db/` |
| A technical helper that knows no domain term, a driver, a port such as a mailer, the config | `shared/lib/`, `shared/infra/` |
| Table creation inside the repository | the entity’s schema or migration, run by `app/` or the migration tool |
| A cron job, a queue consumer, a CLI command | an action in a feature named after its verb, the trigger as a thin adapter in that feature, the scheduler or queue client in `shared/infra/`, registered in `app/` |

Show the plan: the new folders and files, where each method goes, what the wiring in `app/` gets, and the order of the steps. Wait for the user’s go-ahead when the plan touches more than one service. Note the bugs you find in the old code, and fix none of them without asking.

## 3. Move in small steps

Each step keeps the build and the tests green:

1. **Entities first.** Create the DAL with generic CRUD, and point the old code to it.
2. **One scenario at a time.** Create the action with explicit dependencies, move the logic, and let the old method or controller call the action. Then move the handler and the route, and delete the old method.
3. **Queries** move into the feature that runs them, or into `entities/{name}/lib/` when 2+ features share them.
4. **Wiring:** register each action and handler in `app/` in layer order. Replace global singletons and hidden imports with parameters.
5. **Delete** the empty service, repository, and controller once nothing calls them.

Run the tests after each step. Add a unit test for each new action when the old code had none for it, as `references/testing.md` says.

## 4. Check and report

- Run the project’s build, linter, and tests. Find their commands, don’t guess.
- Search the imports: nothing goes up or sideways. When something still must, say so and plan the fix (`references/anti-patterns.md`, “Bending a rule”).
- Report: what moved where, what you deleted, the test results, the bugs you found and didn’t fix, and the next service worth moving.

## Example requests

- `/faa-migrate UserService`
- `/faa-migrate the orders module, keep every route as it is`
- `/faa-migrate the whole project, start with the biggest service`
