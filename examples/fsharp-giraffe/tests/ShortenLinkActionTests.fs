module ShortenLinkActionTests

open Xunit
open Entities.Link.Dal
open Entities.Link.Model
open Features.ShortenLink.ShortenLinkAction
open Shared.Infra.Config
open Shared.Lib.Errors

let private config = { Port = 0; BaseUrl = "https://s.example"; DbPath = ":memory:" }
let private fixedCode () = "abc123"

[<Fact>]
let ``saves the URL under a new code`` () =
    let saved = ResizeArray()
    let linkDal =
        { Create = fun code url -> saved.Add((code, url)); { Code = code; Url = url; Clicks = 0 }
          FindByCode = fun _ -> None
          AddClick = ignore }

    let result = run linkDal fixedCode config "https://example.com/a/long/path"

    Assert.Equal({ Code = "abc123"; ShortUrl = "https://s.example/abc123" }, result)
    Assert.Equal<(string * string) list>([ "abc123", "https://example.com/a/long/path" ], List.ofSeq saved)

[<Fact>]
let ``refuses anything but http and https`` () =
    let linkDal =
        { Create = fun _ _ -> failwith "must not save"
          FindByCode = fun _ -> None
          AddClick = ignore }

    Assert.Throws<InvalidInput>(fun () -> run linkDal fixedCode config "javascript:alert(1)" |> ignore) |> ignore
