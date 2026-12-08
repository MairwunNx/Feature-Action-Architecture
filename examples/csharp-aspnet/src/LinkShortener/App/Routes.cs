using LinkShortener.Features.OpenLink;
using LinkShortener.Features.ShortenLink;
using LinkShortener.Features.TopLinks;
using LinkShortener.Shared.Lib;

namespace LinkShortener.App;

internal static class Routes
{
    public static void MapLinkShortener(this WebApplication app)
    {
        // The two shared errors, and a request ASP.NET Core can't parse, become HTTP codes here and nowhere else.
        app.Use(async (context, next) =>
        {
            try { await next(context); }
            catch (InvalidInput e) { await Results.BadRequest(new { error = e.Message }).ExecuteAsync(context); }
            catch (BadHttpRequestException e) { await Results.BadRequest(new { error = e.Message }).ExecuteAsync(context); }
            catch (NotFound e) { await Results.NotFound(new { error = e.Message }).ExecuteAsync(context); }
        });

        app.MapPost("/links", ShortenLinkHandler.Handle);
        app.MapGet("/links/top", TopLinksHandler.Handle);
        app.MapGet("/{code}", OpenLinkHandler.Handle);
    }
}
