import pytest

from discount import apply_discount


def test_normal_discount():
    assert apply_discount(200, 10) == 180.0


@pytest.mark.parametrize("percent, expected", [(0, 100.0), (100, 0.0)])
def test_limits(percent, expected):
    assert apply_discount(100, percent) == expected


def test_above_limit():
    with pytest.raises(ValueError):
        apply_discount(100, 150)


def test_rounding():
    assert apply_discount(19.99, 15) == pytest.approx(16.99)

@pytest.mark.parametrize("percent", [-10, -0.01, 100.01])
def test_outside(percent):
    with pytest.raises(ValueError):
        apply_discount(100, percent)


@pytest.mark.parametrize("price, percent, expected", [
    (0, 25, 0.0),
    (12.50, 20, 10.0),
    (80, 12.5, 70.0),
    (100, 99.99, 0.01),
    (100, 0.01, 99.99),
    (50, 20, 40.0),
])
def test_other_prices(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)


def test_negative_price_characterization():
    # The specification leaves negative prices open.
    assert apply_discount(-100, 10) == -90.0


def test_error_message():
    with pytest.raises(ValueError, match="^percent out of range$"):
        apply_discount(50, 101)
