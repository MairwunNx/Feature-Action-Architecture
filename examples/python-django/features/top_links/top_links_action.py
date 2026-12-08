from typing import Callable

from entities.link.models import Link

from .db.queries import TopLinksQuery

type TopLinks = Callable[[int], list[Link]]


def make_top_links(top_links_query: TopLinksQuery) -> TopLinks:
    """The most opened links, at most ten."""

    def top_links(limit: int = 10) -> list[Link]:
        return top_links_query(min(max(limit, 1), 10))

    return top_links
