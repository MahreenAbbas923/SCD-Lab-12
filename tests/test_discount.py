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
