module Features.ShortenLink.Api.Handler

open Giraffe
open Microsoft.AspNetCore.Http
open Features.ShortenLink.ShortenLinkAction
open Shared.Lib.Errors

type ShortenRequest = { Url: string }

let private readUrl (ctx: HttpContext) =
    task {
        try
            let! request = ctx.BindJsonAsync<ShortenRequest>()
            return request.Url
        with _ ->
            return raise (InvalidInput "The body must be JSON with a string \"url\"")
    }

let handle (shortenLink: string -> ShortLink) : HttpHandler =
    fun next ctx ->
        task {
            let! url = readUrl ctx
            return! (setStatusCode 201 >=> json (shortenLink url)) next ctx
        }
