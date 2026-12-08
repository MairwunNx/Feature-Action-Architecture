using LinkShortener.Entities.Link;
using LinkShortener.Features.OpenLink;
using LinkShortener.Shared.Lib;

namespace LinkShortener.Tests;

public sealed class OpenLinkActionTests
{
    private readonly FakeLinkDal linkDal = new();

    [Fact]
    public void ReturnsTheUrlAndCountsTheClick()
    {
        linkDal.Links["abc123"] = new Link("abc123", "https://example.com/", 0);

        Assert.Equal("https://example.com/", new OpenLinkAction(linkDal).Run("abc123"));
        Assert.Equal(1, linkDal.Links["abc123"].Clicks);
    }

    [Fact]
    public void AnUnknownCodeIsNotFound()
    {
        Assert.Throws<NotFound>(() => new OpenLinkAction(linkDal).Run("nope"));
    }

    private sealed class FakeLinkDal : ILinkDal
    {
        public Dictionary<string, Link> Links { get; } = [];

        public Link Create(string code, string url) => throw new NotSupportedException();

        public Link? FindByCode(string code) => Links.GetValueOrDefault(code);

        public void AddClick(string code) => Links[code] = Links[code] with { Clicks = Links[code].Clicks + 1 };
    }
}
