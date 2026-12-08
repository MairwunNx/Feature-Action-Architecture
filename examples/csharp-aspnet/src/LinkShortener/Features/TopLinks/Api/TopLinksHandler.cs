namespace LinkShortener.Features.TopLinks;

internal static class TopLinksHandler
{
    public static IResult Handle(TopLinksAction topLinks, int limit = 10) => Results.Ok(topLinks.Run(limit));
}
