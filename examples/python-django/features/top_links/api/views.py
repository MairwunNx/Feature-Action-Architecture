from django.http import JsonResponse
from django.views.decorators.http import require_GET

from shared.lib.errors import InvalidInput

from ..top_links_action import TopLinks


def make_top_links_view(top_links: TopLinks):
    @require_GET
    def view(request):
        try:
            limit = int(request.GET.get("limit", 10))
        except ValueError:
            raise InvalidInput("limit must be an integer") from None
        links = top_links(limit)
        return JsonResponse([{"code": link.code, "url": link.url, "clicks": link.clicks} for link in links], safe=False)

    return view
