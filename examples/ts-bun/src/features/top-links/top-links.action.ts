import type { TopLinksQuery } from "./db/queries";

/** The most opened links, at most ten. */
export const createTopLinksAction = (topLinksQuery: TopLinksQuery) => async (limit = 10) =>
  topLinksQuery(Math.min(Math.max(limit, 1), 10));
createTopLinksAction.inject = ["topLinksQuery"] as const;

export type TopLinks = ReturnType<typeof createTopLinksAction>;
