module Features.TopLinks.Api.Handler

open System
open Giraffe
open Entities.Link.Model
open Shared.Lib.Errors

let private parseLimit (value: string) =
    match Int32.TryParse value with
    | true, limit -> limit
    | _ -> raise (InvalidInput "limit must be an integer")

let handle (topLinks: int -> Link list) : HttpHandler =
    fun next ctx ->
        let limit = ctx.TryGetQueryStringValue "limit" |> Option.map parseLimit |> Option.defaultValue 10
        json (topLinks limit) next ctx
