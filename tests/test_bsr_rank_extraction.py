"""Regression tests for Best Sellers Rank extraction."""

import pytest
from bs4 import BeautifulSoup

from kdp_scout.collectors.product_scraper import ProductScraper


@pytest.mark.parametrize(
    "text, expected_rank, expected_categories",
    [
        (
            "#45,678 in Books",
            45678,
            {},
        ),
        (
            "#1,234 in Kindle Store",
            1234,
            {},
        ),
        (
            "#12 in Books on Gardening",
            None,
            {"Books on Gardening": 12},
        ),
        (
            "#8 in Kindle Store Bargains",
            None,
            {"Kindle Store Bargains": 8},
        ),
        (
            "#12 in Books on Gardening\n#45,678 in Books",
            45678,
            {"Books on Gardening": 12},
        ),
        (
            "#45,678 in Books\n#85 in Word Search",
            45678,
            {"Word Search": 85},
        ),
        (
            "No ranking information available",
            None,
            {},
        ),
        (
            "#25,000 in Amazon Books",
            25000,
            {},
        ),
    ],
)
def test_bsr_fallback_extraction(
    text, expected_rank, expected_categories
):
    scraper = ProductScraper.__new__(ProductScraper)
    soup = BeautifulSoup(text, "html.parser")

    rank, categories = scraper._parse_bsr_from_text(soup)

    assert rank == expected_rank
    assert categories == expected_categories