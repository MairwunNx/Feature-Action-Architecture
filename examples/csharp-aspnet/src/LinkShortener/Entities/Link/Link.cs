using Dapper;
using LinkShortener.Shared.Infra;

namespace LinkShortener.Entities.Links;

internal sealed record Link(string Code, string Url, long Clicks)
{
    public static void Migrate(Db db)
    {
        using var connection = db.Open();
        connection.Execute("CREATE TABLE IF NOT EXISTS links (code TEXT PRIMARY KEY, url TEXT NOT NULL, clicks INTEGER NOT NULL DEFAULT 0)");
    }
}
