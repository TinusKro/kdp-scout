"""Automated tests for the KDP Scout royalty command."""

from click.testing import CliRunner

from kdp_scout.cli import main


def test_royalty_command_registered():
    result = CliRunner().invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "royalty" in result.output


def test_royalty_help():
    result = CliRunner().invoke(main, ["royalty", "--help"])
    assert result.exit_code == 0
    assert "--price" in result.output
    assert "--pages" in result.output
    assert "--ink" in result.output
    assert "--trim" in result.output


def test_royalty_word_search():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "9.99", "--pages", "100"
    ])
    assert result.exit_code == 0
    assert "$3.69" in result.output
    assert "$4.60" in result.output
    assert "60%" in result.output


def test_royalty_colouring_book():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "7.99",
        "--pages", "40", "--trim", "large"
    ])
    assert result.exit_code == 0
    assert "$1.16" in result.output
    assert "$5.68" in result.output
    assert "50%" in result.output


def test_royalty_picture_book():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "12.99",
        "--pages", "32", "--ink", "premium_color",
        "--trim", "large"
    ])
    assert result.exit_code == 0
    assert "$3.59" in result.output
    assert "$8.40" in result.output
    assert "Premium colour" in result.output


def test_royalty_insufficient_price():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "1.99", "--pages", "100"
    ])
    assert result.exit_code == 1
    assert "Selling price does not cover printing costs" in result.output


def test_royalty_invalid_pages():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "9.99", "--pages", "10"
    ])
    assert result.exit_code == 1
    assert "Invalid page count" in result.output


def test_royalty_invalid_ink():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "9.99",
        "--pages", "100", "--ink", "invalid"
    ])
    assert result.exit_code == 2
    assert "Invalid value" in result.output


def test_royalty_invalid_price():
    result = CliRunner().invoke(main, [
        "royalty", "--price", "abc", "--pages", "100"
    ])
    assert result.exit_code == 1
    assert "Invalid book price" in result.output


def test_royalty_missing_options():
    result = CliRunner().invoke(main, ["royalty"])
    assert result.exit_code == 2
    assert "Missing option" in result.output