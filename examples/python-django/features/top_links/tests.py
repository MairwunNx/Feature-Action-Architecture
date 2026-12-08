from unittest import TestCase

from .top_links_action import make_top_links


class FakeTopLinksQuery:
    def __call__(self, limit):
        self.limit = limit
        return []


class TopLinksTest(TestCase):
    def test_passes_the_limit_to_the_query(self):
        query = FakeTopLinksQuery()
        make_top_links(query)(5)
        self.assertEqual(query.limit, 5)

    def test_clamps_the_limit_to_one_through_ten(self):
        query = FakeTopLinksQuery()
        top_links = make_top_links(query)

        top_links(0)
        self.assertEqual(query.limit, 1)
        top_links(99)
        self.assertEqual(query.limit, 10)
