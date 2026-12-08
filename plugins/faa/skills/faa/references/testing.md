# Testing

Explicit dependencies make an action easy to test: create it with fakes and call it. Every action has a unit test.

## An action

- Pass a fake DAL with only the methods the action calls, and fixed values for randomness and time (a code generator, a clock).
- Check the result and the calls the action made. One test per rule of the scenario: the happy path, each refusal.
- No container, no server, no database. A hand-written fake, a plain object or a lambda, is enough. Reach for a mock library only when the stack’s tests already use one. Bun’s `mock()` is fine as a spy.

```ts
test("saves the URL under a new code", async () => {
  const saved: Link[] = [];
  const linkDal = {
    create: (code: string, url: string) => {
      saved.push({ code, url, clicks: 0 });
      return { code, url, clicks: 0 };
    },
  } as LinkDal;
  const shortenLink = createShortenLinkAction(linkDal, () => "abc123", config);

  expect(await shortenLink("https://example.com/a/long/path")).toEqual({ code: "abc123", shortUrl: "https://s.example/abc123" });
  expect(saved).toEqual([{ code: "abc123", url: "https://example.com/a/long/path", clicks: 0 }]);
});
```

## The wiring

One end-to-end test per app proves that the container resolves and the routes work: build the real container with an in-memory database, start the server on a free port or use the framework’s test client, and walk one scenario through the HTTP API. It runs the real handlers, the DAL, and the queries, so it covers them too. Extend it with each new route.

## Queries and the DAL

The end-to-end test already runs them. A query with real logic (a ranking, a filter, a join) may get its own integration test against an in-memory database: create the schema, write a few rows, and check what the query returns. Plain CRUD needs none.

## What not to test on its own

A handler and plain CRUD: the end-to-end test covers them, and they hold no logic.

If an action needs many fakes, it does too much. Split it.
