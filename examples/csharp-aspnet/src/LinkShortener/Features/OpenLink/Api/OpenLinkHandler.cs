namespace LinkShortener.Features.OpenLink;

internal static class OpenLinkHandler
{
    public static IResult Handle(string code, OpenLinkAction openLink) => Results.Redirect(openLink.Run(code));
}
