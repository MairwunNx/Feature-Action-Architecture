import { expect, mock, test } from "bun:test";
import type { LinkDal } from "#entities/link/index.ts";
import type { Config } from "#shared/infra/config.ts";
import { InvalidInput } from "#shared/lib/errors.ts";
import { createShortenLinkAction } from "./shorten-link.action";

const config = { baseUrl: "https://s.example" } as Config;

test("saves the URL under a new code", async () => {
  const create = mock((code: string, url: string) => ({ code, url, clicks: 0 }));
  const shortenLink = createShortenLinkAction({ create } as unknown as LinkDal, () => "abc123", config);

  expect(await shortenLink("https://example.com/a/long/path")).toEqual({ code: "abc123", shortUrl: "https://s.example/abc123" });
  expect(create).toHaveBeenCalledWith("abc123", "https://example.com/a/long/path");
});

test("refuses anything but http and https", async () => {
  const shortenLink = createShortenLinkAction({} as LinkDal, () => "abc123", config);

  await expect(shortenLink("javascript:alert(1)")).rejects.toBeInstanceOf(InvalidInput);
});
