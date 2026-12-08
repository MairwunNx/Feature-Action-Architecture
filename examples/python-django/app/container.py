from dataclasses import dataclass
from typing import Callable

from django.http import HttpRequest, HttpResponse

from entities.link.dal import LinkDal
from features.open_link import make_open_link, make_open_link_view
from features.shorten_link import make_shorten_link, make_shorten_link_view
from features.top_links import make_top_links, make_top_links_query, make_top_links_view
from shared.infra.config import Config, load_config
from shared.lib.code import new_code

type View = Callable[[HttpRequest], HttpResponse]


@dataclass(frozen=True)
class Container:
    shorten_link: View
    open_link: View
    top_links: View


def create_container(config: Config | None = None) -> Container:
    """Wires the layers bottom up: shared, entities, features."""
    config = config or load_config()
    link_dal = LinkDal()
    return Container(
        shorten_link=make_shorten_link_view(make_shorten_link(link_dal, new_code, config)),
        open_link=make_open_link_view(make_open_link(link_dal)),
        top_links=make_top_links_view(make_top_links(make_top_links_query())),
    )
