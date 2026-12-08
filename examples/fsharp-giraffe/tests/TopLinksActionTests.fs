module TopLinksActionTests

open Xunit
open Features.TopLinks.TopLinksAction

[<Theory>]
[<InlineData(5, 5)>]
[<InlineData(0, 1)>]
[<InlineData(50, 10)>]
let ``passes the limit clamped to 1..10`` (limit: int, passed: int) =
    let asked = ResizeArray()
    let topLinksQuery limit =
        asked.Add limit
        []

    run topLinksQuery limit |> ignore

    Assert.Equal<int list>([ passed ], List.ofSeq asked)
