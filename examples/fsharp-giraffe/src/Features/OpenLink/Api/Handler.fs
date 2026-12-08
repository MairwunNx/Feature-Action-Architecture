module Features.OpenLink.Api.Handler

open Giraffe

let handle (openLink: string -> string) (code: string) : HttpHandler =
    fun next ctx -> redirectTo false (openLink code) next ctx
