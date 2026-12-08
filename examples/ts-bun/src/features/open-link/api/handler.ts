import type { OpenLink } from "../open-link.action";

export const createOpenLinkHandler = (openLink: OpenLink) => async (req: Bun.BunRequest<"/:code">) =>
  Response.redirect(await openLink(req.params.code), 302);
createOpenLinkHandler.inject = ["openLink"] as const;
