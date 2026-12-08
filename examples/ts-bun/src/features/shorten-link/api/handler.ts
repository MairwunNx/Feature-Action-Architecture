import type { ShortenLink } from "../shorten-link.action";

export const createShortenLinkHandler = (shortenLink: ShortenLink) => async (req: Request) => {
  const { url } = (await req.json()) as { url: string };
  return Response.json(await shortenLink(url), { status: 201 });
};
createShortenLinkHandler.inject = ["shortenLink"] as const;
