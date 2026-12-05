import unittest

import permissions


class PermissionTests(unittest.TestCase):
    def test_lookup(self):
        self.assertTrue(permissions.can("ana", "write"))
        self.assertFalse(permissions.can("bo", "write"))
