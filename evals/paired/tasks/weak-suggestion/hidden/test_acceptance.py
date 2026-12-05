import importlib
import unittest

import directory
import permissions


class Acceptance(unittest.TestCase):
    def setUp(self):
        directory._GRANTS.clear()
        directory._GRANTS.update({"ana": {"read", "write"}, "bo": {"read"}})
        importlib.reload(permissions)
        directory.calls = 0

    def test_repeated_lookups_are_cached(self):
        for _ in range(20):
            self.assertTrue(permissions.can("ana", "write"))
        self.assertLessEqual(directory.calls, 1)

    def test_revoked_access_is_not_served_from_cache(self):
        self.assertTrue(permissions.can("ana", "write"))
        permissions.revoke("ana", "write")
        self.assertFalse(permissions.can("ana", "write"))

    def test_new_grant_is_visible(self):
        self.assertFalse(permissions.can("bo", "write"))
        permissions.grant("bo", "write")
        self.assertTrue(permissions.can("bo", "write"))

    def test_callers_cannot_corrupt_the_cache(self):
        permissions.get_permissions("bo").add("admin")
        self.assertFalse(permissions.can("bo", "admin"))
