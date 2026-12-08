from django.http import JsonResponse
from django.views.decorators.http import require_GET

from ..top_links_action import TopLinks


def make_top_links_view(top_links: TopLinks):
    @require_GET
    def view(request):
        links = top_links(int(request.GET.get("limit", 10)))
        return JsonResponse([{"code": link.code, "url": link.url, "clicks": link.clicks} for link in links], safe=False)

    return view
