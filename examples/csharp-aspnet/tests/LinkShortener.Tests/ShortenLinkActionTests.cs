using LinkShortener.Entities.Links;
using LinkShortener.Features.ShortenLink;
using LinkShortener.Shared.Infra;
using LinkShortener.Shared.Lib;

namespace LinkShortener.Tests;

public sealed class ShortenLinkActionTests
{
    private readonly FakeLinkDal linkDal = new();
    private readonly Config config = new(0, "https://s.example", ":memory:");

    [Fact]
    public void SavesTheUrlUnderANewCode()
    {
        var shortenLink = new ShortenLinkAction(linkDal, () => "abc123", config);

        Assert.Equal(new ShortLink("abc123", "https://s.example/abc123"), shortenLink.Run("https://example.com/a/long/path"));
        Assert.Equal("https://example.com/a/long/path", linkDal.Saved["abc123"]);
    }

    [Fact]
    public void RefusesAnythingButHttpAndHttps()
    {
        var shortenLink = new ShortenLinkAction(linkDal, () => "abc123", config);

        Assert.Throws<InvalidInput>(() => shortenLink.Run("javascript:alert(1)"));
        Assert.Empty(linkDal.Saved);
    }

    private sealed class FakeLinkDal : ILinkDal
    {
        public Dictionary<string, string> Saved { get; } = [];

        public Link Create(string code, string url)
        {
            Saved[code] = url;
            return new Link(code, url, 0);
        }

        public Link? FindByCode(string code) => throw new NotSupportedException();

        public void AddClick(string code) => throw new NotSupportedException();
    }
}
