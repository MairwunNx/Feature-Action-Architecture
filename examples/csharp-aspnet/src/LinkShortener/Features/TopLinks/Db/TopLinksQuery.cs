using Dapper;
using LinkShortener.Entities.Links;
using Microsoft.Data.Sqlite;

namespace LinkShortener.Features.TopLinks;

/// <summary>Only this feature ranks links, so the query lives here and not in the entity.</summary>
internal sealed class TopLinksQuery(SqliteConnection db)
{
    public IEnumerable<Link> Run(int limit) =>
        db.Query<Link>("SELECT * FROM links WHERE clicks > 0 ORDER BY clicks DESC, code LIMIT @limit", new { limit });
}
