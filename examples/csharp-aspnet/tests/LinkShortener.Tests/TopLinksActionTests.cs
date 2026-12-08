using LinkShortener.Entities.Link;
using LinkShortener.Features.TopLinks;

namespace LinkShortener.Tests;

public sealed class TopLinksActionTests
{
    private readonly FakeTopLinksQuery topLinksQuery = new();

    [Theory]
    [InlineData(5, 5)]
    [InlineData(0, 1)]
    [InlineData(50, 10)]
    public void PassesTheLimitClampedToOneToTen(int limit, int passed)
    {
        new TopLinksAction(topLinksQuery).Run(limit);

        Assert.Equal(passed, topLinksQuery.Limit);
    }

    [Fact]
    public void AsksForTenByDefault()
    {
        new TopLinksAction(topLinksQuery).Run();

        Assert.Equal(10, topLinksQuery.Limit);
    }

    private sealed class FakeTopLinksQuery : ITopLinksQuery
    {
        public int? Limit { get; private set; }

        public IEnumerable<Link> Run(int limit)
        {
            Limit = limit;
            return [];
        }
    }
}
