using LinkShortener.Entities.Links;

namespace LinkShortener.Features.TopLinks;

/// <summary>The most opened links, at most ten.</summary>
internal sealed class TopLinksAction(TopLinksQuery topLinksQuery)
{
    public IEnumerable<Link> Run(int limit = 10) => topLinksQuery.Run(Math.Clamp(limit, 1, 10));
}
