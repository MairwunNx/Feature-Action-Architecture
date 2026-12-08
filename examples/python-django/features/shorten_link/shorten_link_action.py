from typing import Callable
from urllib.parse import urlparse

from entities.link.dal import LinkDal
from shared.infra.config import Config
from shared.lib.code import NewCode
from shared.lib.errors import InvalidInput

type ShortenLink = Callable[[str], dict[str, str]]


def make_shorten_link(link_dal: LinkDal, new_code: NewCode, config: Config) -> ShortenLink:
    """Saves a long URL under a new short code."""

    def shorten_link(url: str) -> dict[str, str]:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise InvalidInput("Only http and https links can be shortened")
        link = link_dal.create(new_code(), url)
        return {"code": link.code, "shortUrl": f"{config.base_url}/{link.code}"}

    return shorten_link
