module OpenLinkActionTests

open Xunit
open Entities.Link.Dal
open Features.OpenLink.OpenLinkAction
open Shared.Lib.Errors

let private fakeDal (clicked: ResizeArray<string>) : LinkDal =
    { Create = fun _ _ -> failwith "must not save"
      FindByCode = fun code -> if code = "abc123" then Some { Code = code; Url = "https://example.com/"; Clicks = 0 } else None
      AddClick = clicked.Add }

[<Fact>]
let ``returns the URL and counts the click`` () =
    let clicked = ResizeArray()

    Assert.Equal("https://example.com/", run (fakeDal clicked) "abc123")
    Assert.Equal<string list>([ "abc123" ], List.ofSeq clicked)

[<Fact>]
let ``an unknown code is not found`` () =
    let clicked = ResizeArray()

    Assert.Throws<NotFound>(fun () -> run (fakeDal clicked) "nope" |> ignore) |> ignore
    Assert.Empty clicked
