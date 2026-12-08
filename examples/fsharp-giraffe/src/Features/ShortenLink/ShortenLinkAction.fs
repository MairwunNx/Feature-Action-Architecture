module Features.ShortenLink.ShortenLinkAction

open System
open Entities.Link.Dal
open Shared.Infra.Config
open Shared.Lib.Errors

type ShortLink = { Code: string; ShortUrl: string }

let private isWebUrl (url: string) =
    match Uri.TryCreate(url, UriKind.Absolute) with
    | true, uri -> uri.Scheme = Uri.UriSchemeHttp || uri.Scheme = Uri.UriSchemeHttps
    | _ -> false

/// Saves a long URL under a new short code. The dependencies come first, so the app binds them once.
let run (linkDal: LinkDal) (newCode: unit -> string) (config: Config) (url: string) : ShortLink =
    if not (isWebUrl url) then raise (InvalidInput "Only http and https links can be shortened")
    let link = linkDal.Create (newCode ()) url
    { Code = link.Code; ShortUrl = $"{config.BaseUrl}/{link.Code}" }
