import { Database } from "bun:sqlite";
import type { Config } from "./config";

export type Db = Database;

export const openDb = (config: Config): Db => new Database(config.dbPath, { create: true, strict: true });
openDb.inject = ["config"] as const;
