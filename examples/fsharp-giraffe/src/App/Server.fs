module App.Server

open Giraffe
open Microsoft.AspNetCore.Builder
open Microsoft.Extensions.DependencyInjection
open Microsoft.Extensions.Logging
open App.Composition
open Shared.Infra.Config
open Shared.Lib.Errors

let routes (handlers: Handlers) : HttpHandler =
    choose
        [ POST >=> route "/links" >=> handlers.ShortenLink
          GET >=> route "/links/top" >=> handlers.TopLinks
          GET >=> routef "/%s" handlers.OpenLink ]

/// The one place that turns the shared errors into HTTP codes.
let errorHandler (error: exn) (_: ILogger) : HttpHandler =
    match error with
    | InvalidInput message -> setStatusCode 400 >=> json {| error = message |}
    | NotFound message -> setStatusCode 404 >=> json {| error = message |}
    | _ -> setStatusCode 500 >=> json {| error = "Something went wrong" |}

let build (config: Config) (builder: WebApplicationBuilder) : WebApplication =
    builder.Services.AddGiraffe() |> ignore
    let app = builder.Build()
    app.UseGiraffeErrorHandler(errorHandler).UseGiraffe(routes (compose config))
    app
