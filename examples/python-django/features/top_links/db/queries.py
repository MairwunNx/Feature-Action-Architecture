from typing import Callable

from entities.link.models import Link

type TopLinksQuery = Callable[[int], list[Link]]


def make_top_links_query() -> TopLinksQuery:
    """Only this feature ranks links, so the query lives here and not in the entity."""

    def top_links_query(limit: int) -> list[Link]:
        return list(Link.objects.filter(clicks__gt=0).order_by("-clicks", "code")[:limit])

    return top_links_query
