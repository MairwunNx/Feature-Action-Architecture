namespace LinkShortener.Features.ShortenLink;

/// <summary>The feature’s public surface: the app registers it here and routes to its handler.</summary>
internal static class ShortenLinkFeature
{
    public static IServiceCollection AddShortenLink(this IServiceCollection services) => services.AddScoped<ShortenLinkAction>();
}
