"""Tests for the KDP Scout sales target calculator."""

import pytest

from kdp_scout.sales_target_calculator import calculate_sales_target


def test_exact_sales_target():
    result = calculate_sales_target(500, 2.50)

    assert result["monthly_sales"] == 200
    assert result["daily_sales"] == 6.67
    assert result["estimated_monthly_income"] == 500.00
    assert result["annual_income_target"] == 6000.00


def test_sales_target_rounds_up():
    result = calculate_sales_target(500, 3.15)

    assert result["monthly_sales"] == 159
    assert result["daily_sales"] == 5.30
    assert result["estimated_monthly_income"] == 500.85


def test_larger_income_target():
    result = calculate_sales_target(1000, 4.00)

    assert result["monthly_sales"] == 250
    assert result["annual_income_target"] == 12000.00


def test_small_income_target():
    result = calculate_sales_target(100, 3.00)

    assert result["monthly_sales"] == 34
    assert result["estimated_monthly_income"] == 102.00


def test_custom_days():
    result = calculate_sales_target(500, 2.50, days=25)

    assert result["days"] == 25
    assert result["daily_sales"] == 8.00


@pytest.mark.parametrize("royalty", [0, -2.50, "NaN", "Infinity"])
def test_invalid_royalty(royalty):
    with pytest.raises(ValueError):
        calculate_sales_target(500, royalty)


@pytest.mark.parametrize("target", [0, -500, "NaN", "Infinity"])
def test_invalid_target(target):
    with pytest.raises(ValueError):
        calculate_sales_target(target, 2.50)


@pytest.mark.parametrize("days", [0, -30, 2.5, True])
def test_invalid_days(days):
    with pytest.raises(ValueError):
        calculate_sales_target(500, 2.50, days=days)


def test_invalid_monetary_input():
    with pytest.raises(ValueError):
        calculate_sales_target("invalid", 2.50)