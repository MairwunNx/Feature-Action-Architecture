import { afterAll, expect, test } from "bun:test";
import { createContainer } from "./container";
import { startServer } from "./server";

const server = startServer(createContainer({ port: 0, baseUrl: "https://s.example", dbPath: ":memory:" }));
afterAll(() => server.stop());

test("a short link redirects and shows up in the top", async () => {
  const created = await fetch(new URL("/links", server.url), { method: "POST", body: JSON.stringify({ url: "https://example.com/" }) });
  expect(created.status).toBe(201);
  const { code } = (await created.json()) as { code: string };

  const opened = await fetch(new URL(`/${code}`, server.url), { redirect: "manual" });
  expect(opened.status).toBe(302);
  expect(opened.headers.get("location")).toBe("https://example.com/");

  const top = await fetch(new URL("/links/top", server.url));
  expect(await top.json()).toEqual([{ code, url: "https://example.com/", clicks: 1 }]);
});

test("an unknown code answers 404", async () => {
  expect((await fetch(new URL("/nope", server.url))).status).toBe(404);
});

test("a limit that is not an integer answers 400", async () => {
  const top = await fetch(new URL("/links/top?limit=abc", server.url));
  expect(top.status).toBe(400);
  expect(await top.json()).toHaveProperty("error");
});

test("a body that is not JSON answers 400", async () => {
  const created = await fetch(new URL("/links", server.url), { method: "POST", body: "not json" });
  expect(created.status).toBe(400);
  expect(await created.json()).toHaveProperty("error");
});
