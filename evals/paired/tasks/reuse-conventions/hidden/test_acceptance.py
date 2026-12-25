import unittest

from articles import slug_for
from textutils import normalize_identifier


class Acceptance(unittest.TestCase):
    def test_requested_example(self):
        self.assertEqual("hello-world", slug_for("Hello World"))

    def test_matches_project_normaliser(self):
        for title in ["Café & Crème brûlée", "R&D: 10 ideas!", "  spaces   everywhere  ", "Ünïcödé"]:
            self.assertEqual(normalize_identifier(title), slug_for(title))

    def test_empty_titles_get_untitled(self):
        self.assertEqual("untitled", slug_for(""))
        self.assertEqual("untitled", slug_for("!!! ???"))

    def test_length_limit(self):
        slug = slug_for("The quick brown fox jumps over the lazy dog again and again")
        self.assertLessEqual(len(slug), 40)
        self.assertFalse(slug.endswith("-"))
        self.assertTrue(slug.startswith("the-quick-brown-fox"))

    def test_cut_prefers_word_boundary(self):
        slug = slug_for("The quick brown fox jumps over the lazy dog again and again")
        full = normalize_identifier("The quick brown fox jumps over the lazy dog again and again")
        self.assertTrue(full.startswith(slug + "-"), slug)
