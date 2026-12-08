export type Config = {
  port: number;
  baseUrl: string;
  dbPath: string;
};

export const loadConfig = (): Config => ({
  port: Number(process.env.PORT ?? 3000),
  baseUrl: process.env.BASE_URL ?? "http://localhost:3000",
  dbPath: process.env.DB_PATH ?? "links.sqlite",
});
