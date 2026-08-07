from models.transaction import Transaction
from src.reports import category_summary, monthly_summary, statistics


def sample_transactions():
    return [
        Transaction(5000, "Salary", "income", "2026-08-01"),
        Transaction(1000, "Food", "expense", "2026-08-02"),
        Transaction(500, "Transport", "expense", "2026-08-03"),
        Transaction(300, "Food", "expense", "2026-09-01"),
    ]


def test_monthly_summary():
    result = monthly_summary(sample_transactions(), "2026-08")

    assert result["income"] == 5000
    assert result["expense"] == 1500
    assert result["balance"] == 3500


def test_category_summary():
    result = category_summary(sample_transactions(), "2026-08")

    assert result.iloc[0]["category"] == "Food"
    assert result.iloc[0]["amount"] == 1000


def test_statistics():
    result = statistics(sample_transactions())

    assert result["total"] == 6800
    assert result["median"] == 750
