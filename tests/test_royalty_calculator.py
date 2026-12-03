
"""Automated tests for KDP Scout Enhanced royalty calculator."""

import pytest

from kdp_scout.royalty_calculator import (
    calculate_printing_cost,
    calculate_paperback_royalty,
)


@pytest.mark.parametrize(
    "pages, ink, trim, expected",
    [
        (24, "black", "regular", 2.30),
        (100, "black", "regular", 2.30),
        (110, "black", "regular", 2.30),
        (40, "black", "large", 2.84),
        (110, "black", "large", 2.84),
        (200, "black", "regular", 3.40),
        (200, "black", "large", 4.40),
        (100, "standard_color", "regular", 3.55),
        (100, "standard_color", "large", 5.02),
        (32, "premium_color", "regular", 3.60),
        (32, "premium_color", "large", 4.20),
        (100, "premium_color", "regular", 7.50),
        (100, "premium_color", "large", 9.00),
    ],
)
def test_printing_cost(pages, ink, trim, expected):
    assert calculate_printing_cost(
        pages, ink, trim
    ) == pytest.approx(expected)


@pytest.mark.parametrize(
    "price, expected_rate, expected_royalty",
    [
        (8.99, 0.50, 2.20),
        (9.98, 0.50, 2.69),
        (9.99, 0.60, 3.69),
        (10.00, 0.60, 3.70),
        (12.99, 0.60, 5.49),
    ],
)
def test_royalty_threshold(
    price, expected_rate, expected_royalty
):
    result = calculate_paperback_royalty(price, 100)

    assert result["royalty_rate"] == expected_rate
    assert result["royalty_per_copy"] == pytest.approx(
        expected_royalty
    )


def test_large_colouring_book():
    result = calculate_paperback_royalty(
        9.99, 40, "black", "large"
    )
    assert result["royalty_per_copy"] == pytest.approx(3.15)


def test_premium_colour_storybook():
    result = calculate_paperback_royalty(
        12.99, 32, "premium_color", "large"
    )
    assert result["royalty_per_copy"] == pytest.approx(3.59)


@pytest.mark.parametrize(
    "pages", [0, -10, 23, 41, 829, 100.5, None]
)
def test_invalid_page_count(pages):
    with pytest.raises(ValueError):
        calculate_printing_cost(pages)


@pytest.mark.parametrize(
    "price", [0, -5, 251, 8.999, "NaN", "Infinity"]
)
def test_invalid_price(price):
    with pytest.raises(ValueError):
        calculate_paperback_royalty(price, 100)


def test_invalid_trim_size():
    with pytest.raises(ValueError):
        calculate_printing_cost(100, "black", "unknown")


def test_invalid_ink_type():
    with pytest.raises(ValueError):
        calculate_printing_cost(100, "unknown", "regular")


def test_standard_colour_minimum_pages():
    with pytest.raises(ValueError):
        calculate_printing_cost(
            40, "standard_color", "regular"
        )


def test_standard_colour_maximum_pages():
    with pytest.raises(ValueError):
        calculate_printing_cost(
            602, "standard_color", "regular"
        )


def test_insufficient_selling_price():
    with pytest.raises(ValueError):
        calculate_paperback_royalty(1.99, 100)


def test_marketplace_and_currency():
    result = calculate_paperback_royalty(9.99, 100)

    assert result["marketplace"] == "Amazon.com"
    assert result["currency"] == "USD"


import pytest

from kdp_scout.royalty_calculator import calculate_minimum_price


@pytest.mark.parametrize(
    "pages, ink_type, trim_size, expected",
    [
        (100, "black", "regular", 4.60),
        (40, "black", "large", 5.68),
        (32, "premium_color", "large", 8.40),
        (90, "standard_color", "large", 9.24),
        (112, "standard_color", "large", 9.99),
        (100, "premium_color", "large", 15.00),
        (102, "premium_color", "large", 15.27),
    ],
)
def test_minimum_price_scenarios(
    pages, ink_type, trim_size, expected
):
    assert calculate_minimum_price(
        pages, ink_type, trim_size
    ) == expected


def test_minimum_price_invalid_pages():
    with pytest.raises(ValueError):
        calculate_minimum_price(10)


def test_minimum_price_invalid_ink():
    with pytest.raises(ValueError):
        calculate_minimum_price(100, "invalid")


def test_minimum_price_invalid_trim():
    with pytest.raises(ValueError):
        calculate_minimum_price(100, "black", "invalid")