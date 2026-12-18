import unittest
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "meta" and values.get("http-equiv") == "Content-Security-Policy":
            self.policy = dict((part.split()[0], part.split()[1:])
                               for part in values["content"].split(";") if part.strip())
        if tag == "script":
            if not hasattr(self, "policy") or not values.get("src", "").startswith("assets/"):
                raise AssertionError("Expected a local script after the policy")


class PolicyTest(unittest.TestCase):
    def test_script_policy(self):
        page = Page()
        page.feed((Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf8"))
        self.assertEqual(page.policy["script-src"], ["'self'"])
        self.assertEqual(page.policy["object-src"], ["'none'"])
