using System.Net;
using System.Net.Http.Json;
using Microsoft.AspNetCore.Mvc.Testing;

namespace LinkShortener.Tests;

public sealed class AppTests : IDisposable
{
    private readonly WebApplicationFactory<Program> app = new WebApplicationFactory<Program>().WithWebHostBuilder(host => host
        .UseSetting("BASE_URL", "https://s.example")
        .UseSetting("DB_PATH", ":memory:"));

    private HttpClient Client() => app.CreateClient(new WebApplicationFactoryClientOptions { AllowAutoRedirect = false });

    [Fact]
    public async Task AShortLinkRedirectsAndShowsUpInTheTop()
    {
        var client = Client();

        var created = await client.PostAsJsonAsync("/links", new { url = "https://example.com/" }, TestContext.Current.CancellationToken);
        Assert.Equal(HttpStatusCode.Created, created.StatusCode);
        var (code, shortUrl) = (await created.Content.ReadFromJsonAsync<Created>(TestContext.Current.CancellationToken))!;
        Assert.Equal($"https://s.example/{code}", shortUrl);

        var opened = await client.GetAsync($"/{code}", TestContext.Current.CancellationToken);
        Assert.Equal(HttpStatusCode.Redirect, opened.StatusCode);
        Assert.Equal("https://example.com/", opened.Headers.Location?.ToString());

        var top = await client.GetFromJsonAsync<Top[]>("/links/top", TestContext.Current.CancellationToken);
        Assert.Equal([new Top(code, "https://example.com/", 1)], top!);
    }

    [Fact]
    public async Task AnUnknownCodeAnswers404()
    {
        var response = await Client().GetAsync("/nope", TestContext.Current.CancellationToken);
        Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
    }

    [Theory]
    [InlineData("/links/top?limit=abc", null)]
    [InlineData("/links", "not json")]
    [InlineData("/links", """{"url": 42}""")]
    public async Task BadInputAnswers400(string path, string? body)
    {
        var client = Client();
        var response = body is null
            ? await client.GetAsync(path, TestContext.Current.CancellationToken)
            : await client.PostAsync(path, new StringContent(body, System.Text.Encoding.UTF8, "application/json"), TestContext.Current.CancellationToken);

        Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
        Assert.NotNull((await response.Content.ReadFromJsonAsync<Error>(TestContext.Current.CancellationToken))?.error);
    }

    public void Dispose() => app.Dispose();

    private sealed record Error(string error);

    private sealed record Created(string Code, string ShortUrl);

    private sealed record Top(string Code, string Url, long Clicks);
}
