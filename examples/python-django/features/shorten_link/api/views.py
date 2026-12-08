import json

from django.http import JsonResponse
from django.views.decorators.http import require_POST

from shared.lib.errors import InvalidInput

from ..shorten_link_action import ShortenLink


def make_shorten_link_view(shorten_link: ShortenLink):
    @require_POST
    def view(request):
        try:
            url = json.loads(request.body).get("url")
        except (ValueError, AttributeError):
            url = None
        if not isinstance(url, str):
            raise InvalidInput('Send JSON with a string "url"')
        return JsonResponse(shorten_link(url), status=201)

    return view
