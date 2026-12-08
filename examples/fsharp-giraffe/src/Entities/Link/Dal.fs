module Entities.Link.Dal

open Entities.Link.Model
open Shared.Infra.Db

/// A record of functions, so a test passes a fake without any mocking library.
type LinkDal =
    { Create: string -> string -> Link
      FindByCode: string -> Link option
      AddClick: string -> unit }

/// Generic CRUD over links, nothing more.
let create (db: Db) : LinkDal =
    migrate db
    { Create = fun code url ->
        query db "INSERT INTO links (code, url) VALUES ($code, $url) RETURNING code, url, clicks" [ "$code", box code; "$url", box url ] read
        |> List.exactlyOne
      FindByCode = fun code -> query db "SELECT code, url, clicks FROM links WHERE code = $code" [ "$code", box code ] read |> List.tryHead
      AddClick = fun code -> execute db "UPDATE links SET clicks = clicks + 1 WHERE code = $code" [ "$code", box code ] }
