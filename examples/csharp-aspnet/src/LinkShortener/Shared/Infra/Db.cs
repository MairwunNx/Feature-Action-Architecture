using Microsoft.Data.Sqlite;

namespace LinkShortener.Shared.Infra;

/// <summary>Opens SQLite connections, one per request.</summary>
internal sealed class Db : IDisposable
{
    private readonly string connectionString;
    private readonly SqliteConnection keepAlive;

    public Db(Config config)
    {
        connectionString = config.DbPath == ":memory:" ? $"Data Source={Guid.NewGuid()};Mode=Memory;Cache=Shared" : $"Data Source={config.DbPath}";
        keepAlive = Open(); // an in-memory database lives while one connection to it stays open
    }

    public SqliteConnection Open()
    {
        var connection = new SqliteConnection(connectionString);
        connection.Open();
        return connection;
    }

    public void Dispose() => keepAlive.Dispose();
}
