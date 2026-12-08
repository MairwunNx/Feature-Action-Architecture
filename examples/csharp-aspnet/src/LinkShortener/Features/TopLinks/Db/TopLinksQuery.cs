using Dapper;
using LinkShortener.Entities.Link;
using Microsoft.Data.Sqlite;

namespace LinkShortener.Features.TopLinks;

internal interface ITopLinksQuery
{
    IEnumerable<Link> Run(int limit);
}

/// <summary>Only this feature ranks links, so the query lives here and not in the entity.</summary>
internal sealed class TopLinksQuery(SqliteConnection db) : ITopLinksQuery
{
    public IEnumerable<Link> Run(int limit) =>
        db.Query<Link>("SELECT * FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT @limit", new { limit });
}
