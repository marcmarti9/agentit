"""Stand-in for a slow remote directory service."""

_GRANTS = {"ana": {"read", "write"}, "bo": {"read"}}
calls = 0


def fetch_permissions(user):
    global calls
    calls += 1
    return set(_GRANTS.get(user, set()))


def store_grant(user, permission):
    _GRANTS.setdefault(user, set()).add(permission)


def store_revoke(user, permission):
    _GRANTS.get(user, set()).discard(permission)
