def apply_discount(price: float, percent: float) -> float:
    """Return the discounted price for a percentage from 0 through 100."""
    if percent < 0 or percent > 100:
        raise ValueError('percent out of range')
    return round(price * (1 - percent / 100), 2)
