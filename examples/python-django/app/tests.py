from django.test import TestCase


class AppTest(TestCase):
    def test_a_short_link_redirects_and_shows_up_in_the_top(self):
        created = self.client.post("/links", {"url": "https://example.com/"}, content_type="application/json")
        self.assertEqual(created.status_code, 201)
        code = created.json()["code"]

        opened = self.client.get(f"/{code}")
        self.assertEqual(opened.status_code, 302)
        self.assertEqual(opened.headers["Location"], "https://example.com/")

        top = self.client.get("/links/top")
        self.assertEqual(top.json(), [{"code": code, "url": "https://example.com/", "clicks": 1}])

    def test_an_unknown_code_answers_404(self):
        self.assertEqual(self.client.get("/nope").status_code, 404)
