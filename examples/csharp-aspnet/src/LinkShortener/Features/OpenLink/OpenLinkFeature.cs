namespace LinkShortener.Features.OpenLink;

/// <summary>The feature’s public surface: the app registers it here and routes to its handler.</summary>
internal static class OpenLinkFeature
{
    public static IServiceCollection AddOpenLink(this IServiceCollection services) => services.AddScoped<OpenLinkAction>();
}
