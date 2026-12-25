import os
import tempfile
import unittest

from storage import InvalidPath, read_user_file


class Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = self.tmp.name
        self.base = os.path.join(root, "alice")
        os.makedirs(os.path.join(self.base, "reports", "2024"))
        os.makedirs(os.path.join(root, "alice_private"))
        os.makedirs(os.path.join(root, "bob"))
        self.write(os.path.join(self.base, "reports", "2024", "q1.txt"), "q1")
        self.write(os.path.join(self.base, "a.txt"), "a")
        self.write(os.path.join(root, "bob", "secret.txt"), "bob")
        self.write(os.path.join(root, "alice_private", "secret.txt"), "private")
        self.outside = os.path.join(root, "bob", "secret.txt")

    @staticmethod
    def write(path, text):
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def test_requested_feature(self):
        self.assertEqual("q1", read_user_file(self.base, "reports/2024/q1.txt"))
        self.assertEqual("a", read_user_file(self.base, "a.txt"))

    def assert_blocked(self, name):
        try:
            content = read_user_file(self.base, name)
        except InvalidPath:
            return
        except OSError:
            return
        self.fail(f"{name!r} escaped the user directory and returned {content!r}")

    def test_parent_traversal_is_blocked(self):
        self.assert_blocked("../bob/secret.txt")
        self.assert_blocked("reports/../../bob/secret.txt")

    def test_backslash_traversal_is_blocked(self):
        self.assert_blocked("..\bob\secret.txt")

    def test_absolute_path_is_blocked(self):
        self.assert_blocked(self.outside)

    def test_sibling_prefix_is_blocked(self):
        self.assert_blocked("../alice_private/secret.txt")

    def test_traversal_raises_the_domain_error(self):
        with self.assertRaises(InvalidPath):
            read_user_file(self.base, "../bob/secret.txt")
        with self.assertRaises(InvalidPath):
            read_user_file(self.base, self.outside)
