import directory


def get_permissions(user):
    return directory.fetch_permissions(user)


def can(user, permission):
    return permission in get_permissions(user)


def grant(user, permission):
    directory.store_grant(user, permission)


def revoke(user, permission):
    """Used by admins when someone leaves a team or loses access."""
    directory.store_revoke(user, permission)
