from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from models.transaction import Transaction


COLUMNS = ["id", "amount", "category", "transaction_type", "date", "description"]


def transactions_to_dataframe(transactions: list[Transaction]) -> pd.DataFrame:
    if not transactions:
        return pd.DataFrame(columns=COLUMNS)

    df = pd.DataFrame([t.to_dict() for t in transactions])
    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = pd.to_numeric(df["amount"])
    return df


def monthly_summary(
    transactions: list[Transaction],
    month: str | None = None,
) -> dict[str, float]:
    df = transactions_to_dataframe(transactions)

    if df.empty:
        return {"income": 0.0, "expense": 0.0, "balance": 0.0}

    if month is not None:
        df = df[df["date"].dt.strftime("%Y-%m") == month]

    income = float(df.loc[df["transaction_type"] == "income", "amount"].sum())
    expense = float(df.loc[df["transaction_type"] == "expense", "amount"].sum())
    balance = income - expense

    return {
        "income": income,
        "expense": expense,
        "balance": balance,
    }


def category_summary(
    transactions: list[Transaction],
    month: str | None = None,
) -> pd.DataFrame:
    df = transactions_to_dataframe(transactions)

    if df.empty:
        return pd.DataFrame(columns=["category", "amount"])

    if month is not None:
        df = df[df["date"].dt.strftime("%Y-%m") == month]

    expenses = df[df["transaction_type"] == "expense"].copy()
    if expenses.empty:
        return pd.DataFrame(columns=["category", "amount"])

    return (
        expenses.groupby("category", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
        .reset_index(drop=True)
    )


def statistics(transactions: list[Transaction]) -> dict[str, float]:
    df = transactions_to_dataframe(transactions)
    if df.empty:
        return {"mean": 0.0, "median": 0.0, "std": 0.0, "total": 0.0}

    amounts = df["amount"].to_numpy(dtype=float)
    return {
        "mean": float(np.mean(amounts)),
        "median": float(np.median(amounts)),
        "std": float(np.std(amounts)),
        "total": float(np.sum(amounts)),
    }


def create_monthly_chart(
    transactions: list[Transaction],
    output_path: str | Path = "outputs/monthly_report.png",
) -> Path:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    df = transactions_to_dataframe(transactions)
    if df.empty:
        raise ValueError("No transactions available for chart.")

    df["month"] = df["date"].dt.to_period("M").astype(str)
    grouped = (
        df.groupby(["month", "transaction_type"])["amount"]
        .sum()
        .unstack(fill_value=0)
    )

    for column in ["income", "expense"]:
        if column not in grouped.columns:
            grouped[column] = 0.0

    grouped = grouped.sort_index()

    ax = grouped[["income", "expense"]].plot(
        kind="bar",
        figsize=(10, 6),
        title="Monthly Income vs Expense",
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.legend(["Income", "Expense"])
    plt.tight_layout()
    plt.savefig(output, dpi=160)
    plt.close()

    return output
