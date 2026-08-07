from __future__ import annotations

from pathlib import Path

import pandas as pd

from models.transaction import Transaction
from src.reports import transactions_to_dataframe


def export_csv(
    transactions: list[Transaction],
    output_path: str | Path = "outputs/transactions.csv",
) -> Path:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    df = transactions_to_dataframe(transactions)
    if not df.empty:
        df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    df.to_csv(output, index=False, encoding="utf-8-sig")
    return output
