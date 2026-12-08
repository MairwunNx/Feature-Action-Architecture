import { expect, test } from "bun:test";
import type { Link, LinkDal } from "#entities/link/index.ts";
import type { Config } from "#shared/infra/config.ts";
import { InvalidInput } from "#shared/lib/errors.ts";
import { createShortenLinkAction } from "./shorten-link.action";

const config = { baseUrl: "https://s.example" } as Config;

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

test("refuses anything but http and https", async () => {
  const shortenLink = createShortenLinkAction({} as LinkDal, () => "abc123", config);

  await expect(shortenLink("javascript:alert(1)")).rejects.toBeInstanceOf(InvalidInput);
});
