def calc(items):
    """Return the total price of (price, quantity) pairs."""
    return sum(price * qty for price, qty in items)
