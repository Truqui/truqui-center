from django.core.exceptions import ValidationError
from django.test import SimpleTestCase

from src.infrastructure.utils.rich_text import complete_links


class CompleteLinksTest(SimpleTestCase):
    def test_adds_missing_protocol(self) -> None:
        cases = {
            "example.com": "https://example.com",
            "www.example.com/a?b=1": "https://www.example.com/a?b=1",
            "ana@example.com": "mailto:ana@example.com",
        }
        for typed, expected in cases.items():
            with self.subTest(typed):
                self.assertEqual(
                    complete_links(f'<a title="a" href="{typed}">a</a>'),
                    f'<a title="a" href="{expected}">a</a>',
                )

    def test_keeps_complete_links(self) -> None:
        for url in (
            "https://example.com",
            "mailto:ana@example.com",
            "tel:+34600000000",
            "/teams/",
            "#rules",
        ):
            with self.subTest(url):
                html = f'<a href="{url}">a</a>'
                self.assertEqual(complete_links(html), html)

    def test_keeps_addresses_outside_links(self) -> None:
        html = "<p>Visit example.com</p>"

        self.assertEqual(complete_links(html), html)

    def test_rejects_unrecognized_links(self) -> None:
        for url in ("hello", "teams/"):
            with self.subTest(url), self.assertRaises(ValidationError):
                complete_links(f'<a href="{url}">a</a>')
