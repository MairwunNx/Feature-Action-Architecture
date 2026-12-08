import type { Db } from "#shared/infra/db.ts";

export type Link = {
  code: string;
  url: string;
  clicks: number;
};

/** Creates the links table. The app calls it once at startup. */
export const migrateLinks = (db: Db): void => {
  db.run("CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)");
};
