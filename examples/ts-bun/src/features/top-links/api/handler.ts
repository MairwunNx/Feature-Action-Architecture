import type { TopLinks } from "../top-links.action";

export const createTopLinksHandler = (topLinks: TopLinks) => async (req: Request) => {
  const limit = Number(new URL(req.url).searchParams.get("limit") ?? 10);
  return Response.json(await topLinks(limit));
};
createTopLinksHandler.inject = ["topLinks"] as const;
