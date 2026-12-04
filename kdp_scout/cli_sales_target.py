"""Command-line interface for the KDP sales target calculator."""

from decimal import InvalidOperation

import click

from kdp_scout.royalty_calculator import calculate_paperback_royalty
from kdp_scout.sales_target_calculator import calculate_sales_target


@click.command("sales-target")
@click.option(
    "--price",
    required=True,
    type=str,
    help="Paperback list price in USD.",
)
@click.option(
    "--pages",
    required=True,
    type=int,
    help="Final printed page count.",
)
@click.option(
    "--ink",
    type=click.Choice([
        "black",
        "standard_color",
        "premium_color",
    ]),
    default="black",
    show_default=True,
    help="Interior printing type.",
)
@click.option(
    "--trim",
    type=click.Choice(["regular", "large"]),
    default="regular",
    show_default=True,
    help="Paperback trim size category.",
)
@click.option(
    "--target",
    required=True,
    type=str,
    help="Monthly royalty income target in USD.",
)
@click.option(
    "--days",
    type=click.IntRange(1, 31),
    default=30,
    show_default=True,
    help="Number of days in the month.",
)
def sales_target(price, pages, ink, trim, target, days):
    """Calculate book sales needed to reach a monthly income target."""

    try:
        royalty = calculate_paperback_royalty(
            price, pages, ink, trim
        )

        result = calculate_sales_target(
            target,
            royalty["royalty_per_copy"],
            days,
        )

    except (ValueError, InvalidOperation) as exc:
        raise click.ClickException(
            str(exc) if isinstance(exc, ValueError)
            else "Invalid monetary value."
        ) from exc

    click.echo()
    click.echo("=" * 50)
    click.echo("KDP Scout - Sales Target Calculator")
    click.echo("=" * 50)
    click.echo("Marketplace:          Amazon.com")
    click.echo("Currency:             USD")
    click.echo("Format:               Paperback")
    click.echo(f"Pages:                {pages}")
    click.echo(f"Trim size:            {trim.title()}")
    click.echo(f"Ink type:             {ink}")
    click.echo("-" * 50)
    click.echo(f"List price:           ${royalty['price']:.2f}")
    click.echo(f"Printing cost:        ${royalty['printing_cost']:.2f}")
    click.echo(f"Royalty per copy:     ${result['royalty_per_copy']:.2f}")
    click.echo("-" * 50)
    click.echo(f"Monthly target:       ${result['monthly_target']:,.2f}")
    click.echo(f"Days in month:        {days}")
    click.echo(f"Required book sales:  {result['monthly_sales']:,}")
    click.echo(f"Average daily sales:  {result['daily_sales']:.2f}")
    click.echo(
        f"Estimated royalties:  "
        f"${result['estimated_monthly_income']:,.2f}"
    )
    click.echo(
        f"Annual income target: "
        f"${result['annual_income_target']:,.2f}"
    )
    click.echo("=" * 50)
    click.echo("Estimate only - US standard distribution.")
    click.echo("Before taxes, advertising and other expenses.")
    click.echo()