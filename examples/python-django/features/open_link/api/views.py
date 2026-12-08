from django.http import HttpResponseRedirect
from django.views.decorators.http import require_GET

from ..open_link_action import OpenLink


def make_open_link_view(open_link: OpenLink):
    @require_GET
    def view(request, code: str):
        return HttpResponseRedirect(open_link(code))

    return view
