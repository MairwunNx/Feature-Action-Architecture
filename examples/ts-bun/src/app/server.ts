import { InvalidInput, NotFound } from "#shared/lib/errors.ts";
import type { Container } from "./container";

export const startServer = (container: Container) =>
  Bun.serve({
    port: container.resolve("config").port,
    routes: {
      "/links": { POST: container.resolve("shortenLinkHandler") },
      "/links/top": { GET: container.resolve("topLinksHandler") },
      "/:code": { GET: container.resolve("openLinkHandler") },
    },
    error: (error) => {
      if (error instanceof InvalidInput) return Response.json({ error: error.message }, { status: 400 });
      if (error instanceof NotFound) return Response.json({ error: error.message }, { status: 404 });
      throw error;
    },
  });
