module Features.ShortenLink.Api.Handler

open Giraffe
open Features.ShortenLink.ShortenLinkAction

type ShortenRequest = { Url: string }

let handle (shortenLink: string -> ShortLink) : HttpHandler =
    fun next ctx ->
        task {
            let! request = ctx.BindJsonAsync<ShortenRequest>()
            return! (setStatusCode 201 >=> json (shortenLink request.Url)) next ctx
        }
