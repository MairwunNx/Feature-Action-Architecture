import { expect, test } from "bun:test";
import type { TopLinksQuery } from "./db/queries";
import { createTopLinksAction } from "./top-links.action";

const fakeQuery = (limits: number[]): TopLinksQuery => (limit) => {
  limits.push(limit);
  return [];
};

test("passes the limit clamped to 1..10, 10 by default", async () => {
  const limits: number[] = [];
  const topLinks = createTopLinksAction(fakeQuery(limits));

  for (const limit of [undefined, 3, 0, 50]) await topLinks(limit);

  expect(limits).toEqual([10, 3, 1, 10]);
});
