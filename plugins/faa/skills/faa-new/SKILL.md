---
name: faa-new
description: Write a new feature or entity on Feature-Action Architecture – the action, the handler, the queries, the wiring, and the tests. Use when the user asks for a new endpoint, use case, scenario, feature, action, or entity in a backend on FAA. Skip it for Feature-Sliced Design frontends.
argument-hint: "[the scenario, e.g. “POST /orders creates an order and emails the buyer”]"
---

# faa-new

Write new code on Feature-Action Architecture. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. If it names no scenario, ask for one.

## 1. Read

- Load the `faa` skill, then `references/structure.md`, `references/dependency-injection.md`, `references/testing.md`, and the section of the project’s stack in `references/stacks.md`.
- Read the project: its instructions file, one existing feature, the entity it will use, and the composition root in `app/`. **The project’s own conventions win** over the example: naming, DI style, error types, test framework.

## 2. Plan

Write a short plan and show it before you write code when the change touches more than one feature or entity, or adds an entity:

- **The feature:** its folder name and the verb of the action. One scenario per feature: when the request holds two, plan two features. A side effect is not a second scenario: “POST /orders creates an order and emails the buyer” is one feature, `create-order`, whose action saves the order and calls `mailer.send` through a port from `shared/infra/`. The text of the email belongs to the feature.
- **The dependencies** of the action: which DALs, queries, shared helpers, config, and ports from `shared/infra/` such as a mailer. Never another action.
- **Data access:** which DAL methods exist, and which CRUD to add to the entity: create, read by id or by a unique key, update, delete. Every other query, even a simple filter, goes to the feature’s `db/`. A list that needs two entities gets one join query, never a DAL call per row.
- **New entity**, if needed: model, DAL, and its schema or migration in the project’s way. `app/` or the migration tool runs it, never the DAL.
- **The route** and its request and response types, in the feature’s `api/`.
- **The tests.**

When the scenario needs code that another feature has, plan to move it down: domain code to `entities/{name}/lib/` of the entity it is about, technical code to `shared/`. Never import it sideways.

## 3. Write

In this order, so each layer compiles before the one above it:

1. Shared and entity changes: helpers, DAL methods, the model.
2. The feature query, if any, in `features/{name}/db/`.
3. The action: dependencies as parameters, the business rules, the result. Errors as the project’s shared error types.
4. The handler: parse, call the action, respond. Nothing else.
5. The public surface: `index.ts` in TS/JS, access modifiers elsewhere.
6. The wiring in `app/`, in layer order, and the route.
7. The tests, as `references/testing.md` says: a unit test of the action with fake dependencies, one per rule. Extend the end-to-end test with the new route if the project has one. A new query with real logic (a ranking, a filter, a join) may get its own integration test against an in-memory database. Plain CRUD needs none.

## 4. Check

- Run the project’s build, linter, and tests. Find their commands in the build files, the instructions file, or CI. Don’t guess.
- Search the imports of the new files: nothing goes up or sideways.
- Report the files you created and changed, the route, and the test results.

## Example requests

- `/faa-new POST /orders creates an order and emails the buyer`
- `/faa-new a “top authors” endpoint that ranks users by likes this week`
- `/faa-new an entity “subscription” with plan, status, and renewal date`
