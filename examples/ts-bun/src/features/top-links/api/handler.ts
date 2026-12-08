import { InvalidInput } from "#shared/lib/errors.ts";
import type { TopLinks } from "../top-links.action";

export const createTopLinksHandler = (topLinks: TopLinks) => async (req: Request) => {
  const limit = new URL(req.url).searchParams.get("limit");
  if (limit !== null && !/^-?\d+$/.test(limit)) throw new InvalidInput("The limit must be an integer");
  return Response.json(await topLinks(limit === null ? undefined : Number(limit)));
};
createTopLinksHandler.inject = ["topLinks"] as const;
