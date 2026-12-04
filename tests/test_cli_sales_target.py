"""Tests for the KDP Scout sales target command."""

from click.testing import CliRunner

from kdp_scout.cli import main


def test_sales_target_help():
    runner = CliRunner()

    result = runner.invoke(main, ["sales-target", "--help"])

    assert result.exit_code == 0
    assert "--price" in result.output
    assert "--pages" in result.output
    assert "--target" in result.output
    assert "--days" in result.output


def test_sales_target_command():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "9.99",
        "--pages", "80",
        "--ink", "black",
        "--trim", "large",
        "--target", "500",
    ])

    assert result.exit_code == 0
    assert "Sales Target Calculator" in result.output
    assert "$3.15" in result.output
    assert "159" in result.output
    assert "5.30" in result.output
    assert "$500.85" in result.output
    assert "$6,000.00" in result.output


def test_sales_target_custom_days():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "9.99",
        "--pages", "80",
        "--trim", "large",
        "--target", "500",
        "--days", "25",
    ])

    assert result.exit_code == 0
    assert "6.36" in result.output


def test_sales_target_invalid_target():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "9.99",
        "--pages", "80",
        "--target", "-500",
    ])

    assert result.exit_code != 0
    assert "Monthly target must be positive." in result.output


def test_sales_target_invalid_price():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "invalid",
        "--pages", "80",
        "--target", "500",
    ])

    assert result.exit_code != 0
    assert "Invalid monetary value." in result.output


def test_sales_target_invalid_days():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "9.99",
        "--pages", "80",
        "--target", "500",
        "--days", "32",
    ])

    assert result.exit_code != 0
    assert "--days" in result.output


def test_sales_target_missing_target():
    runner = CliRunner()

    result = runner.invoke(main, [
        "sales-target",
        "--price", "9.99",
        "--pages", "80",
    ])

    assert result.exit_code != 0
    assert "--target" in result.output