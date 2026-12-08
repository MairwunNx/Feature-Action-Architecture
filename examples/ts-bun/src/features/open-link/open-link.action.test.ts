import { expect, test } from "bun:test";
import type { Link, LinkDal } from "#entities/link/index.ts";
import { NotFound } from "#shared/lib/errors.ts";
import { createOpenLinkAction } from "./open-link.action";

const fakeLinkDal = (links: Link[]) =>
  ({
    findByCode: (code: string) => links.find((link) => link.code === code) ?? null,
    addClick: (code: string) => {
      links.find((link) => link.code === code)!.clicks++;
    },
  }) as LinkDal;

test("returns the URL and counts the click", async () => {
  const links = [{ code: "abc123", url: "https://example.com/", clicks: 0 }];
  const openLink = createOpenLinkAction(fakeLinkDal(links));

  expect(await openLink("abc123")).toBe("https://example.com/");
  expect(links[0]?.clicks).toBe(1);
});

test("an unknown code is not found", async () => {
  const openLink = createOpenLinkAction(fakeLinkDal([]));

  await expect(openLink("nope")).rejects.toBeInstanceOf(NotFound);
});
