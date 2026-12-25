import os


class InvalidPath(ValueError):
    pass


def read_user_file(base_dir, name):
    """Return the text of a file a user uploaded into their own base_dir."""
    if "/" in name or "\\" in name or name in ("", ".", ".."):
        raise InvalidPath(name)
    with open(os.path.join(base_dir, name), encoding="utf-8") as handle:
        return handle.read()
