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

    def test_a_limit_that_is_not_an_integer_answers_400(self):
        answer = self.client.get("/links/top?limit=abc")
        self.assertEqual(answer.status_code, 400)
        self.assertIn("error", answer.json())

    def test_a_body_that_is_not_json_answers_400(self):
        answer = self.client.post("/links", "not json", content_type="application/json")
        self.assertEqual(answer.status_code, 400)
        self.assertIn("error", answer.json())
