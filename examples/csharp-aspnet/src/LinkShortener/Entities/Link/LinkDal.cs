using Dapper;
using Microsoft.Data.Sqlite;

namespace LinkShortener.Entities.Links;

internal interface ILinkDal
{
    Link Create(string code, string url);
    Link? FindByCode(string code);
    void AddClick(string code);
}

/// <summary>Generic CRUD over links, nothing more.</summary>
internal sealed class LinkDal(SqliteConnection db) : ILinkDal
{
    public Link Create(string code, string url) =>
        db.QuerySingle<Link>("INSERT INTO links (code, url) VALUES (@code, @url) RETURNING *", new { code, url });

    public Link? FindByCode(string code) => db.QuerySingleOrDefault<Link>("SELECT * FROM links WHERE code = @code", new { code });

    public void AddClick(string code) => db.Execute("UPDATE links SET clicks = clicks + 1 WHERE code = @code", new { code });
}
