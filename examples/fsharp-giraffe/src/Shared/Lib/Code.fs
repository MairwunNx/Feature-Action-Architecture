module Shared.Lib.Code

open System
open System.Security.Cryptography

let private alphabet = "abcdefghijkmnpqrstuvwxyz23456789"

/// A random short code, such as “k3x9q2”.
let newCode () : string = RandomNumberGenerator.GetString(alphabet.AsSpan(), 6)
