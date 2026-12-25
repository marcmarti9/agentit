def to_cents(amount):
    """Convert a decimal amount in currency units to integer cents."""
    return int(amount * 100)


def from_cents(cents):
    return cents / 100
