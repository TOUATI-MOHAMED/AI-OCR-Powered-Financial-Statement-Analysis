import pandas as pd

from finsight.financial_checks import (
    parse_financial_amount,
    validate_balance_sheet,
)


def test_parse_financial_amount():
    assert parse_financial_amount("$1,250,000") == 1250000.0
    assert parse_financial_amount("(2,500)") == -2500.0


def test_balance_sheet_equation_passes():
    frame = pd.DataFrame(
        [
            ("Total Assets", 1200),
            ("Total Liabilities", 550),
            ("Total Equity", 650),
        ],
        columns=["line_item", "amount"],
    )
    assert validate_balance_sheet(frame)["equation_passed"] is True


def test_balance_sheet_equation_fails():
    frame = pd.DataFrame(
        [
            ("Total Assets", 1200),
            ("Total Liabilities", 550),
            ("Total Equity", 600),
        ],
        columns=["line_item", "amount"],
    )
    assert validate_balance_sheet(frame)["equation_passed"] is False
