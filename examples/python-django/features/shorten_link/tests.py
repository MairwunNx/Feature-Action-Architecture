from types import SimpleNamespace
from unittest import TestCase

from shared.infra.config import Config
from shared.lib.errors import InvalidInput

from .shorten_link_action import make_shorten_link

config = Config(port=0, base_url="https://s.example", db_path=":memory:")


class FakeLinkDal:
    def __init__(self):
        self.saved = {}

    def create(self, code, url):
        self.saved[code] = url
        return SimpleNamespace(code=code, url=url, clicks=0)


class ShortenLinkTest(TestCase):
    def test_saves_the_url_under_a_new_code(self):
        link_dal = FakeLinkDal()
        shorten_link = make_shorten_link(link_dal, lambda: "abc123", config)

        self.assertEqual(shorten_link("https://example.com/a/long/path"), {"code": "abc123", "shortUrl": "https://s.example/abc123"})
        self.assertEqual(link_dal.saved, {"abc123": "https://example.com/a/long/path"})

    def test_refuses_anything_but_http_and_https(self):
        shorten_link = make_shorten_link(FakeLinkDal(), lambda: "abc123", config)

        with self.assertRaises(InvalidInput):
            shorten_link("javascript:alert(1)")
