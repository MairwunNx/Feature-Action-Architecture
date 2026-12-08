import type { Db } from "#shared/infra/db.ts";
import { type Link, migrateLinks } from "./model";

/** Generic CRUD over links, nothing more. */
export const createLinkDal = (db: Db) => {
  migrateLinks(db);
  return {
    create: (code: string, url: string): Link =>
      db.query<Link, [string, string]>("INSERT INTO links (code, url) VALUES (?, ?) RETURNING *").get(code, url)!,

    findByCode: (code: string): Link | null => db.query<Link, [string]>("SELECT * FROM links WHERE code = ?").get(code),

    addClick: (code: string): void => {
      db.query("UPDATE links SET clicks = clicks + 1 WHERE code = ?").run(code);
    },
  };
};
createLinkDal.inject = ["db"] as const;

export type LinkDal = ReturnType<typeof createLinkDal>;
