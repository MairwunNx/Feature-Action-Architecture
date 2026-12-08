module Entities.Link.Model

open Microsoft.Data.Sqlite
open Shared.Infra.Db

type Link = { Code: string; Url: string; Clicks: int }

let read (row: SqliteDataReader) : Link =
    { Code = row.GetString 0; Url = row.GetString 1; Clicks = row.GetInt32 2 }

let migrate (db: Db) : unit =
    execute db "CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)" []
