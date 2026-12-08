import type { Link } from "#entities/link/index.ts";
import type { Db } from "#shared/infra/db.ts";

/** Only this feature ranks links, so the query lives here and not in the entity. */
export const createTopLinksQuery = (db: Db) => (limit: number) =>
  db.query<Link, [number]>("SELECT * FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT ?").all(limit);
createTopLinksQuery.inject = ["db"] as const;

export type TopLinksQuery = ReturnType<typeof createTopLinksQuery>;
