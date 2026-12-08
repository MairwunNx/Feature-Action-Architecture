import json

from django.http import JsonResponse
from django.views.decorators.http import require_POST

from ..shorten_link_action import ShortenLink


def make_shorten_link_view(shorten_link: ShortenLink):
    @require_POST
    def view(request):
        url = json.loads(request.body or "{}").get("url", "")
        return JsonResponse(shorten_link(url), status=201)

    return view
