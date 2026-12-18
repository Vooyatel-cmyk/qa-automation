import pytest

from src.discount import apply_discount


@pytest.mark.parametrize(
    "price, percent, expected",
    [
        (100, 0, 100.0),
        (100, 1, 99.0),
        (100, 10, 90.0),
        (100, 3, 97.0),
        (100, 5, 95.0),
        (100, 11, 89.0),
        (100, 100, 0.0),
        (99.99, 3, 96.99),
        (50, 50, 25.0)
    ],
    ids=[
        "no_discount",
        "min_discount",
        "regular_10",
        "regular_3",
        "regular_5",
        "regular_11",
        "full_discount",
        "rounding",
        "regular_50"
    ]
)
def test_apply_discount_valid(price, percent, expected):
    assert apply_discount(price, percent) == expected

@pytest.mark.parametrize(
    "price, percent",
    [
        (100, 101),
        (100, 120),
        (-100, 10),
        (0, 10),
        (100, -10),
    ],
    ids=[
        "percent_above_100",
        "percent_far_above_100",
        "negative_price",
        "price_zero",
        "negative_percent"
    ]
)
def test_apply_discount_invalid(price, percent):
    with pytest.raises(ValueError):
        apply_discount(price, percent)