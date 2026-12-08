module Features.TopLinks.Db.Queries

open Entities.Link.Model
open Shared.Infra.Db

/// Only this feature ranks links, so the query lives here and not in the entity.
let topLinks (db: Db) (limit: int) : Link list =
    query db "SELECT code, url, clicks FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT $limit" [ "$limit", box limit ] read
