import { createLinkDal } from "#entities/link/index.ts";
import { createOpenLinkAction, createOpenLinkHandler } from "#features/open-link/index.ts";
import { createShortenLinkAction, createShortenLinkHandler } from "#features/shorten-link/index.ts";
import { createTopLinksAction, createTopLinksHandler, createTopLinksQuery } from "#features/top-links/index.ts";
import { type Config, loadConfig } from "#shared/infra/config.ts";
import { openDb } from "#shared/infra/db.ts";
import { newCode } from "#shared/lib/code.ts";
import { createInjector } from "typed-inject";

/** Wires the layers bottom up: shared, entities, features. */
export const createContainer = (config: Config = loadConfig()) =>
  createInjector()
    .provideValue("config", config)
    .provideFactory("db", openDb)
    .provideValue("newCode", () => newCode())
    .provideFactory("linkDal", createLinkDal)
    .provideFactory("shortenLink", createShortenLinkAction)
    .provideFactory("shortenLinkHandler", createShortenLinkHandler)
    .provideFactory("openLink", createOpenLinkAction)
    .provideFactory("openLinkHandler", createOpenLinkHandler)
    .provideFactory("topLinksQuery", createTopLinksQuery)
    .provideFactory("topLinks", createTopLinksAction)
    .provideFactory("topLinksHandler", createTopLinksHandler);

export type Container = ReturnType<typeof createContainer>;
