module Features.OpenLink.OpenLinkAction

open Entities.Link.Dal
open Shared.Lib.Errors

/// Finds where a short code leads and counts the click.
let run (linkDal: LinkDal) (code: string) : string =
    match linkDal.FindByCode code with
    | None -> raise (NotFound $"No link {code}")
    | Some link ->
        linkDal.AddClick code
        link.Url
