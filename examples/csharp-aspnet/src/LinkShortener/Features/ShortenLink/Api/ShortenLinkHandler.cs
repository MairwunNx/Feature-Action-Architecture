namespace LinkShortener.Features.ShortenLink;

internal sealed record ShortenLinkRequest(string? Url);

internal static class ShortenLinkHandler
{
    public static IResult Handle(ShortenLinkRequest body, ShortenLinkAction shortenLink)
    {
        var link = shortenLink.Run(body.Url);
        return Results.Created(link.ShortUrl, link);
    }
}
