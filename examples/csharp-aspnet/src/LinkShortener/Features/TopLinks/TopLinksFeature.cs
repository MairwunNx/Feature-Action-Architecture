namespace LinkShortener.Features.TopLinks;

/// <summary>The feature’s public surface: the app registers it here and routes to its handler.</summary>
internal static class TopLinksFeature
{
    public static IServiceCollection AddTopLinks(this IServiceCollection services) => services
        .AddScoped<ITopLinksQuery, TopLinksQuery>()
        .AddScoped<TopLinksAction>();
}
