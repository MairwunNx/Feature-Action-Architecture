module AppTests

open System.Net
open System.Net.Http
open System.Text
open System.Text.Json
open Microsoft.AspNetCore.Builder
open Microsoft.AspNetCore.Hosting
open Microsoft.AspNetCore.TestHost
open Xunit
open App

let private startApp () =
    task {
        let builder = WebApplication.CreateBuilder()
        builder.WebHost.UseTestServer() |> ignore
        let app = Server.build { Port = 0; BaseUrl = "https://s.example"; DbPath = ":memory:" } builder
        do! app.StartAsync()
        return app
    }

[<Fact>]
let ``a short link redirects and shows up in the top`` () =
    task {
        let! app = startApp ()
        use client = app.GetTestClient()

        let! created = client.PostAsync("/links", new StringContent("""{"url":"https://example.com/"}""", Encoding.UTF8, "application/json"))
        Assert.Equal(HttpStatusCode.Created, created.StatusCode)
        let! body = created.Content.ReadAsStringAsync()
        let code = JsonDocument.Parse(body).RootElement.GetProperty("code").GetString()

        let! opened = client.GetAsync($"/{code}")
        Assert.Equal(HttpStatusCode.Found, opened.StatusCode)
        Assert.Equal("https://example.com/", string opened.Headers.Location)

        let! top = client.GetStringAsync("/links/top")
        Assert.Equal($"""[{{"code":"{code}","url":"https://example.com/","clicks":1}}]""", top)
        do! app.StopAsync()
    }

[<Fact>]
let ``an unknown code answers 404`` () =
    task {
        let! app = startApp ()
        use client = app.GetTestClient()

        let! response = client.GetAsync("/nope")
        Assert.Equal(HttpStatusCode.NotFound, response.StatusCode)
        do! app.StopAsync()
    }
