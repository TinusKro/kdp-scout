
"""KDP Scout Enhanced - US paperback royalty calculator.

Based on official Amazon KDP rates checked on 2026-12-02.
Supports standard Amazon.com distribution.
"""

from decimal import Decimal, ROUND_HALF_UP


def calculate_printing_cost(
    pages, ink_type="black", trim_size="regular"
):
    """Estimate US paperback printing cost in dollars."""

    if type(pages) is not int or pages < 24 or pages > 828:
        raise ValueError("Invalid page count.")

    if pages % 2 != 0:
        raise ValueError("Use the final even page count.")

    if trim_size not in ("regular", "large"):
        raise ValueError("Invalid trim size.")

    large = trim_size == "large"

    if ink_type == "black":
        if pages <= 110:
            cost = Decimal("2.84" if large else "2.30")
        else:
            rate = Decimal("0.017" if large else "0.012")
            cost = Decimal("1.00") + pages * rate

    elif ink_type == "standard_color":
        if not 72 <= pages <= 600:
            raise ValueError(
                "Standard color requires 72-600 pages."
            )

        rate = Decimal("0.0402" if large else "0.0255")
        cost = Decimal("1.00") + pages * rate

    elif ink_type == "premium_color":
        if pages <= 40:
            cost = Decimal("4.20" if large else "3.60")
        else:
            rate = Decimal("0.08" if large else "0.065")
            cost = Decimal("1.00") + pages * rate

    else:
        raise ValueError("Invalid ink type.")

    return float(
        cost.quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
    )


def calculate_paperback_royalty(
    price, pages, ink_type="black", trim_size="regular"
):
    """Estimate US paperback royalty per copy."""

    price = Decimal(str(price))

    if not price.is_finite() or not 0 < price <= 250:
        raise ValueError("Invalid book price.")

    if price != price.quantize(Decimal("0.01")):
        raise ValueError("Price must use whole cents.")

    printing_cost = Decimal(str(
        calculate_printing_cost(
            pages, ink_type, trim_size
        )
    ))

    rate = (
        Decimal("0.60")
        if price >= Decimal("9.99")
        else Decimal("0.50")
    )

    royalty = price * rate - printing_cost

    if royalty < 0:
        raise ValueError(
            "Selling price does not cover printing costs."
        )

    royalty = royalty.quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )

    return {
        "marketplace": "Amazon.com",
        "currency": "USD",
        "price": float(price),
        "pages": pages,
        "ink_type": ink_type,
        "trim_size": trim_size,
        "printing_cost": float(printing_cost),
        "royalty_rate": float(rate),
        "royalty_per_copy": float(royalty),
    }


def calculate_minimum_price(
    pages, ink_type="black", trim_size="regular"
):
    """Estimate the minimum US paperback list price."""
    from decimal import ROUND_CEILING

    printing_cost = Decimal(str(
        calculate_printing_cost(
            pages, ink_type, trim_size
        )
    ))

    threshold = Decimal("9.99")
    cent = Decimal("0.01")

    price_at_50 = (
        printing_cost / Decimal("0.50")
    ).quantize(cent, rounding=ROUND_CEILING)

    if price_at_50 < threshold:
        minimum_price = price_at_50
    else:
        price_at_60 = (
            printing_cost / Decimal("0.60")
        ).quantize(cent, rounding=ROUND_CEILING)

        minimum_price = max(threshold, price_at_60)

    return float(minimum_price)