module App.Composition

open Giraffe
open Entities.Link
open Features
open Shared.Infra
open Shared.Lib

type Handlers =
    { ShortenLink: HttpHandler
      OpenLink: string -> HttpHandler
      TopLinks: HttpHandler }

/// The composition root: binds each dependency by partial application, bottom up from shared to features.
let compose (config: Config.Config) : Handlers =
    let db = Db.openDb config
    Model.migrate db
    let linkDal = Dal.create db
    let shortenLink = ShortenLink.ShortenLinkAction.run linkDal Code.newCode config
    let openLink = OpenLink.OpenLinkAction.run linkDal
    let topLinks = TopLinks.TopLinksAction.run (TopLinks.Db.Queries.topLinks db)
    { ShortenLink = ShortenLink.Api.Handler.handle shortenLink
      OpenLink = OpenLink.Api.Handler.handle openLink
      TopLinks = TopLinks.Api.Handler.handle topLinks }
