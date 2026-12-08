module Shared.Lib.Errors

/// The input breaks a business rule. The app answers 400.
exception InvalidInput of string

/// The thing the client asked for doesn’t exist. The app answers 404.
exception NotFound of string
