# Testing

Explicit dependencies make an action easy to test: create it with fakes and call it.

## An action

- Pass a fake DAL with only the methods the action calls, and fixed values for randomness and time (a code generator, a clock).
- Check the result and the calls the action made. One test per rule of the scenario: the happy path, each refusal.
- No container, no server, no database. A plain object or a lambda is enough: reach for a mock library only when the stack’s tests already use one.

```ts
test("saves the URL under a new code", async () => {
  const create = mock((code: string, url: string) => ({ code, url, clicks: 0 }));
  const shortenLink = createShortenLinkAction({ create } as unknown as LinkDal, () => "abc123", config);

  expect(await shortenLink("https://example.com")).toEqual({ code: "abc123", shortUrl: "https://s.example/abc123" });
  expect(create).toHaveBeenCalledWith("abc123", "https://example.com");
});
```

## The wiring

One end-to-end test per app proves that the container resolves and the routes work: build the real container with an in-memory database, start the server on a free port or use the framework’s test client, and walk one scenario through the HTTP API.

## What not to test

- A handler on its own: the end-to-end test covers it, and it holds no logic.
- A DAL method that is plain CRUD: the end-to-end test covers it. Test `entities/{name}/lib/` and `features/{name}/db/` queries that hold real logic against a real in-memory database.

If an action needs many fakes, it does too much. Split it.
