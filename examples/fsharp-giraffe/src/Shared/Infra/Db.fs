module Shared.Infra.Db

open System
open Microsoft.Data.Sqlite
open Shared.Infra.Config

/// Hands out an open connection, one per query, so concurrent requests never share one.
type Db = unit -> SqliteConnection

let openDb (config: Config) : Db =
    let connectionString =
        if config.DbPath = ":memory:" then $"Data Source={Guid.NewGuid()};Mode=Memory;Cache=Shared"
        else $"Data Source={config.DbPath}"
    // A shared in-memory database lives as long as one connection to it stays open.
    let keepAlive = new SqliteConnection(connectionString)
    keepAlive.Open()
    fun () ->
        let connection = new SqliteConnection(connectionString)
        connection.Open()
        connection

let query (db: Db) (sql: string) (parameters: (string * obj) list) (read: SqliteDataReader -> 'T) : 'T list =
    use connection = db ()
    use command = connection.CreateCommand()
    command.CommandText <- sql
    for name, value in parameters do
        command.Parameters.AddWithValue(name, value) |> ignore
    use reader = command.ExecuteReader()
    [ while reader.Read() do read reader ]

let execute (db: Db) (sql: string) (parameters: (string * obj) list) : unit =
    query db sql parameters ignore |> ignore
