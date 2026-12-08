module Shared.Infra.Config

open System

type Config = { Port: int; BaseUrl: string; DbPath: string }

let private env name fallback =
    match Environment.GetEnvironmentVariable name with
    | null | "" -> fallback
    | value -> value

let load () : Config =
    { Port = int (env "PORT" "3000")
      BaseUrl = env "BASE_URL" "http://localhost:3000"
      DbPath = env "DB_PATH" "links.db" }
