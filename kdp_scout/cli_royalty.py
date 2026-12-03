"""Command-line interface for the US paperback royalty calculator."""

from decimal import InvalidOperation

import click

from kdp_scout.royalty_calculator import (
    calculate_paperback_royalty,
    calculate_minimum_price,
)


@click.command("royalty")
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
def royalty(price, pages, ink, trim):
    """Estimate Amazon US paperback royalties."""

    try:
        result = calculate_paperback_royalty(
            price, pages, ink, trim
        )

        minimum = calculate_minimum_price(
            pages, ink, trim
        )

    except (ValueError, InvalidOperation) as exc:
        raise click.ClickException(
            str(exc) if isinstance(exc, ValueError)
            else "Invalid book price."
        ) from exc

    ink_names = {
        "black": "Black and white",
        "standard_color": "Standard colour",
        "premium_color": "Premium colour",
    }

    click.echo()
    click.echo("=" * 46)
    click.echo("KDP Scout - Royalty Calculator")
    click.echo("=" * 46)
    click.echo("Marketplace:       Amazon.com")
    click.echo("Currency:          USD")
    click.echo("Format:            Paperback")
    click.echo(f"Pages:             {pages}")
    click.echo(f"Ink type:          {ink_names[ink]}")
    click.echo(f"Trim size:         {trim.title()}")
    click.echo("-" * 46)
    click.echo(f"List price:        ${result['price']:.2f}")
    click.echo(f"Minimum price:     ${minimum:.2f}")
    click.echo(f"Printing cost:     ${result['printing_cost']:.2f}")
    click.echo(f"Royalty rate:      {result['royalty_rate']:.0%}")
    click.echo("-" * 46)
    click.echo(f"Royalty per copy:  ${result['royalty_per_copy']:.2f}")
    click.echo("=" * 46)
    click.echo("Estimate only - US standard distribution.")
    click.echo()