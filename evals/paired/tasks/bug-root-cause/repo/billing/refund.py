from .money import from_cents, to_cents


def refund_amount(paid, fraction):
    """Refund a fraction (0..1) of the paid amount, in whole cents."""
    return from_cents(round(to_cents(paid) * fraction))
