using LinkShortener.Entities.Links;
using LinkShortener.Shared.Lib;

namespace LinkShortener.Features.OpenLink;

/// <summary>Finds where a short code leads and counts the click.</summary>
internal sealed class OpenLinkAction(ILinkDal linkDal)
{
    public string Run(string code)
    {
        var link = linkDal.FindByCode(code) ?? throw new NotFound($"No link {code}");
        linkDal.AddClick(code);
        return link.Url;
    }
}
