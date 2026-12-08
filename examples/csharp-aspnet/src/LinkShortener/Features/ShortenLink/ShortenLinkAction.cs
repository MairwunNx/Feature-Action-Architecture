using LinkShortener.Entities.Links;
using LinkShortener.Shared.Infra;
using LinkShortener.Shared.Lib;

namespace LinkShortener.Features.ShortenLink;

internal sealed record ShortLink(string Code, string ShortUrl);

/// <summary>Saves a long URL under a new short code.</summary>
internal sealed class ShortenLinkAction(ILinkDal linkDal, NewCode newCode, Config config)
{
    public ShortLink Run(string? url)
    {
        if (!Uri.TryCreate(url, UriKind.Absolute, out var uri) || uri.Scheme is not ("http" or "https"))
        {
            throw new InvalidInput("Only http and https links can be shortened");
        }
        var link = linkDal.Create(newCode(), url!);
        return new ShortLink(link.Code, $"{config.BaseUrl}/{link.Code}");
    }
}
