import { InvalidInput } from "#shared/lib/errors.ts";
import type { ShortenLink } from "../shorten-link.action";

export const createShortenLinkHandler = (shortenLink: ShortenLink) => async (req: Request) => {
  const body = (await req.json().catch(() => null)) as { url?: unknown } | null;
  if (typeof body?.url !== "string") throw new InvalidInput('The body must be JSON like {"url": "https://example.com/"}');
  return Response.json(await shortenLink(body.url), { status: 201 });
};
createShortenLinkHandler.inject = ["shortenLink"] as const;
