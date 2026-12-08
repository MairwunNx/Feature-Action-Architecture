from types import SimpleNamespace
from unittest import TestCase

from shared.lib.errors import NotFound

from .open_link_action import make_open_link


class FakeLinkDal:
    def __init__(self, links):
        self.links = links
        self.clicks = []

    def find_by_code(self, code):
        url = self.links.get(code)
        return SimpleNamespace(code=code, url=url, clicks=0) if url else None

    def add_click(self, code):
        self.clicks.append(code)


class OpenLinkTest(TestCase):
    def test_returns_the_url_and_counts_the_click(self):
        link_dal = FakeLinkDal({"abc123": "https://example.com/"})
        open_link = make_open_link(link_dal)

        self.assertEqual(open_link("abc123"), "https://example.com/")
        self.assertEqual(link_dal.clicks, ["abc123"])

    def test_an_unknown_code_is_not_found(self):
        open_link = make_open_link(FakeLinkDal({}))

        with self.assertRaises(NotFound):
            open_link("nope")
