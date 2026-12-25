from .money import from_cents, to_cents


def invoice_total(lines):
    """lines: iterable of (unit_price, quantity)."""
    cents = sum(to_cents(price) * qty for price, qty in lines)
    return from_cents(cents)
