import unittest

from textutils import normalize_identifier


class TextUtilsTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual("hello-world", normalize_identifier("Hello World"))
