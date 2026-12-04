"""Financial amount parsing and simple balance-sheet reconciliation."""
from __future__ import annotations

import math
import re
import pandas as pd


def parse_financial_amount(value):
    """Parse currency symbols, separators and parenthesized negatives."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return float("nan")
    text = str(value).strip().replace(" ", "")
    if not text:
        return float("nan")
    negative = text.startswith("(") and text.endswith(")")
    text = text.strip("()")
    text = re.sub(r"[^0-9,.-]", "", text)
    if "," in text and "." not in text:
        parts = text.split(",")
        text = "".join(parts) if len(parts[-1]) == 3 else text.replace(",", ".")
    else:
        text = text.replace(",", "")
    try:
        number = float(text)
        return -number if negative else number
    except ValueError:
        return float("nan")


def validate_balance_sheet(items: pd.DataFrame, tolerance: float = 0.01) -> dict:
    """Check Assets = Liabilities + Equity; this is not an audit opinion."""
    required = {"line_item", "amount"}
    if not required.issubset(items.columns):
        raise ValueError(f"items must include columns: {sorted(required)}")
    data = items.copy()
    data["key"] = (
        data["line_item"].astype(str).str.lower()
        .str.replace(r"[^a-z0-9]+", " ", regex=True).str.strip()
    )
    data["value"] = data["amount"].apply(parse_financial_amount)
    lookup = dict(zip(data["key"], data["value"]))

    def get(terms):
        for key, value in lookup.items():
            if any(term in key for term in terms) and pd.notna(value):
                return float(value), key
        return float("nan"), None

    assets, a_key = get(["total assets", "assets total"])
    liabilities, l_key = get(["total liabilities", "liabilities total"])
    equity, e_key = get([
        "total equity", "shareholders equity", "stockholders equity"
    ])
    rhs = (
        liabilities + equity
        if pd.notna(liabilities) and pd.notna(equity)
        else float("nan")
    )
    difference = assets - rhs if pd.notna(assets) and pd.notna(rhs) else float("nan")
    relative = (
        abs(difference) / max(abs(assets), 1.0)
        if pd.notna(difference) else float("nan")
    )
    return {
        "total_assets": assets,
        "total_liabilities": liabilities,
        "total_equity": equity,
        "liabilities_plus_equity": rhs,
        "difference": difference,
        "relative_difference": relative,
        "tolerance": tolerance,
        "equation_passed": bool(pd.notna(relative) and relative <= tolerance),
        "matched_labels": {
            "assets": a_key, "liabilities": l_key, "equity": e_key
        },
    }
