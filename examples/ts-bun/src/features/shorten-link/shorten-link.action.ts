import type { LinkDal } from "#entities/link/index.ts";
import type { Config } from "#shared/infra/config.ts";
import type { NewCode } from "#shared/lib/code.ts";
import { InvalidInput } from "#shared/lib/errors.ts";

/** Saves a long URL under a new short code. */
export const createShortenLinkAction = (linkDal: LinkDal, newCode: NewCode, config: Config) => async (url: string) => {
  if (!URL.canParse(url) || !["http:", "https:"].includes(new URL(url).protocol)) {
    throw new InvalidInput("Only http and https links can be shortened");
  }
  const link = linkDal.create(newCode(), url);
  return { code: link.code, shortUrl: `${config.baseUrl}/${link.code}` };
};
createShortenLinkAction.inject = ["linkDal", "newCode", "config"] as const;

export type ShortenLink = ReturnType<typeof createShortenLinkAction>;
