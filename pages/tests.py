from django.test import Client, TestCase


class HomePageTests(TestCase):
    def test_home_returns_ok(self) -> None:
        response = Client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"OK")
