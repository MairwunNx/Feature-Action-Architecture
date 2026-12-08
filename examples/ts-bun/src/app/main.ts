import { createContainer } from "./container";
import { startServer } from "./server";

const server = startServer(createContainer());
console.log(`Listening on ${server.url}`);
