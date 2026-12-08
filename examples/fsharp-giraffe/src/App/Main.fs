module App.Main

open Microsoft.AspNetCore.Builder
open Shared.Infra

[<EntryPoint>]
let main args =
    let config = Config.load ()
    let app = Server.build config (WebApplication.CreateBuilder args)
    app.Run $"http://localhost:{config.Port}"
    0
