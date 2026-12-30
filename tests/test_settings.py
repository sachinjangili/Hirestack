"""Configuration-only tests; no Django project files required."""
import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

SETTINGS = Path(__file__).resolve().parents[1] / "settings.py"
SECRET = "test-only-" + "x" * 40


class SettingsTest(unittest.TestCase):
    def load(self, **env):
        clean = {k: v for k, v in os.environ.items() if not k.startswith("DJANGO_")}
        with patch.dict(os.environ, clean | env, clear=True):
            return runpy.run_path(str(SETTINGS))

    def test_missing_production_secret_fails(self):
        with self.assertRaises(RuntimeError):
            self.load(DJANGO_ALLOWED_HOSTS="example.test")

    def test_local_debug_key_is_generated(self):
        a = self.load(DJANGO_DEBUG="true")
        b = self.load(DJANGO_DEBUG="true")
        self.assertNotEqual(a["SECRET_KEY"], b["SECRET_KEY"])
        self.assertFalse(a["SESSION_COOKIE_SECURE"])

    def test_production_secure_defaults(self):
        s = self.load(DJANGO_SECRET_KEY=SECRET, DJANGO_ALLOWED_HOSTS="example.test")
        self.assertFalse(s["DEBUG"])
        self.assertTrue(s["SESSION_COOKIE_SECURE"])
        self.assertTrue(s["CSRF_COOKIE_SECURE"])
        self.assertTrue(s["SECURE_SSL_REDIRECT"])

    def test_wildcard_hosts_refused(self):
        with self.assertRaises(RuntimeError):
            self.load(DJANGO_SECRET_KEY=SECRET, DJANGO_ALLOWED_HOSTS="*")

    def test_weak_secret_refused(self):
        with self.assertRaises(RuntimeError):
            self.load(DJANGO_SECRET_KEY="weak", DJANGO_ALLOWED_HOSTS="example.test")


if __name__ == "__main__":
    unittest.main()
