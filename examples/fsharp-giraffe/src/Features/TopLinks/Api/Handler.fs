module Features.TopLinks.Api.Handler

open System
open Giraffe
open Entities.Link.Model

let private parseLimit (value: string) =
    match Int32.TryParse value with
    | true, limit -> Some limit
    | _ -> None

let handle (topLinks: int -> Link list) : HttpHandler =
    fun next ctx ->
        let limit = ctx.TryGetQueryStringValue "limit" |> Option.bind parseLimit |> Option.defaultValue 10
        json (topLinks limit) next ctx
