from typing import Callable

from entities.link.dal import LinkDal
from shared.lib.errors import NotFound

type OpenLink = Callable[[str], str]


def make_open_link(link_dal: LinkDal) -> OpenLink:
    """Finds where a short code leads and counts the click."""

    def open_link(code: str) -> str:
        link = link_dal.find_by_code(code)
        if link is None:
            raise NotFound(f"No link {code}")
        link_dal.add_click(code)
        return link.url

    return open_link
