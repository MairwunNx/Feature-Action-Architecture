module Features.TopLinks.TopLinksAction

open System
open Entities.Link.Model

/// The most opened links, at most ten.
let run (topLinksQuery: int -> Link list) (limit: int) : Link list = topLinksQuery (Math.Clamp(limit, 1, 10))
