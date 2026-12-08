using LinkShortener.Entities.Link;
using LinkShortener.Features.OpenLink;
using LinkShortener.Features.ShortenLink;
using LinkShortener.Features.TopLinks;
using LinkShortener.Shared.Infra;
using LinkShortener.Shared.Lib;

namespace LinkShortener.App;

internal static class Container
{
    /// <summary>Wires the layers bottom up: shared, entities, features.</summary>
    public static IServiceCollection AddLinkShortener(this IServiceCollection services, Config config) => services
        .AddSingleton(config)
        .Configure<RouteHandlerOptions>(options => options.ThrowOnBadRequest = true) // a body or query the routes can't parse throws, and Routes.cs answers 400
        .AddSingleton<Db>()
        .AddScoped(provider => provider.GetRequiredService<Db>().Open())
        .AddSingleton<NewCode>(_ => Code.New)
        .AddScoped<ILinkDal, LinkDal>()
        .AddShortenLink()
        .AddOpenLink()
        .AddTopLinks();
}
