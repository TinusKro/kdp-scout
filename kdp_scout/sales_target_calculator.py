"""KDP Scout Enhanced - Sales target calculator."""

from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP


def calculate_sales_target(monthly_target, royalty_per_copy, days=30):
    """Calculate the book sales needed to reach a royalty income target."""

    try:
        target = Decimal(str(monthly_target))
        royalty = Decimal(str(royalty_per_copy))
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid monetary value.")

    if not target.is_finite() or target <= 0:
        raise ValueError("Monthly target must be positive.")

    if not royalty.is_finite() or royalty <= 0:
        raise ValueError("Royalty per copy must be positive.")

    if type(days) is not int or days <= 0:
        raise ValueError("Days must be a positive integer.")

    monthly_sales = int(
        (target / royalty).to_integral_value(
            rounding=ROUND_CEILING
        )
    )

    daily_sales = Decimal(monthly_sales) / Decimal(days)

    estimated_income = Decimal(monthly_sales) * royalty

    return {
        "currency": "USD",
        "monthly_target": float(target),
        "royalty_per_copy": float(royalty),
        "days": days,
        "monthly_sales": monthly_sales,
        "daily_sales": float(
            daily_sales.quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
        ),
        "estimated_monthly_income": float(
            estimated_income.quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
        ),
        "annual_income_target": float(target * 12),
    }