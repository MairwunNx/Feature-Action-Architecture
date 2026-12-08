---
name: faa-new
description: Write a new feature or entity on Feature-Action Architecture – the action, the handler, the queries, the wiring, and the tests. Use when the user asks for a new endpoint, use case, scenario, feature, action, or entity in a project on FAA.
argument-hint: "[the scenario, e.g. “POST /orders creates an order and emails the buyer”]"
---

# faa-new

Write new code on Feature-Action Architecture. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. If it names no scenario, ask for one.

## 1. Read

- Load the `faa` skill, then `references/structure.md`, `references/dependency-injection.md`, and the section of the project’s stack in `references/stacks.md`.
- Read the project: its instructions file, one existing feature, the entity it will use, and the composition root in `app/`. **The project’s own conventions win** over the example: naming, DI style, error types, test framework.

## 2. Plan

Write a short plan and show it before you write code when the change touches more than one feature or entity, or adds an entity:

- **The feature:** its folder name and the verb of the action. One scenario per feature: when the request holds two, plan two features.
- **The dependencies** of the action: which DALs, feature queries, shared helpers, config.
- **Data access:** which DAL methods exist, which generic CRUD to add to the entity, and which query belongs to the feature’s `db/` because only it runs it.
- **New entity**, if needed: model, DAL, migration in the project’s way.
- **The route** and its request and response.
- **The tests.**

When the scenario needs code that another feature has, plan to move that code down into `entities/{name}/lib/` or `shared/lib/`. Never import it sideways.

## 3. Write

In this order, so each layer compiles before the one above it:

1. Shared and entity changes: helpers, DAL methods, the model.
2. The feature query, if any, in `features/{name}/db/`.
3. The action: dependencies as parameters, the business rules, the result. Errors as the project’s shared error types.
4. The handler: parse, call the action, respond. Nothing else.
5. The public surface: `index.ts` in TS/JS, access modifiers elsewhere.
6. The wiring in `app/`, in layer order, and the route.
7. The tests: a unit test of the action with fake dependencies, one per rule. Extend the end-to-end test if the project has one.

## 4. Check

- Run the project’s build, linter, and tests. Find their commands in the build files, the instructions file, or CI. Don’t guess.
- Search the imports of the new files: nothing goes up or sideways.
- Report the files you created and changed, the route, and the test results.

## Example requests

- `/faa-new POST /orders creates an order and emails the buyer`
- `/faa-new a “top authors” endpoint that ranks users by likes this week`
- `/faa-new an entity “subscription” with plan, status, and renewal date`
