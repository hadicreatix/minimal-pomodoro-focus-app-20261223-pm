import unittest
from app_builder import render_html


class TestAppBuilder(unittest.TestCase):
    def test_html_contains_clock(self):
        html = render_html()
        self.assertIn("25:00", html)


if __name__ == "__main__":
    unittest.main()
