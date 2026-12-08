using LinkShortener.Entities.Link;

namespace LinkShortener.Features.TopLinks;

/// <summary>The most opened links, at most ten.</summary>
internal sealed class TopLinksAction(ITopLinksQuery topLinksQuery)
{
    public IEnumerable<Link> Run(int limit = 10) => topLinksQuery.Run(Math.Clamp(limit, 1, 10));
}
