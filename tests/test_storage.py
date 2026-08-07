from src.database import SQLiteStorage
from models.transaction import Transaction


def test_sqlite_storage(tmp_path):
    storage = SQLiteStorage(tmp_path / "finance.db")

    transaction = Transaction(
        amount=2000,
        category="Salary",
        transaction_type="income",
        date="2026-08-01",
    )

    saved = storage.add(transaction)
    records = storage.get_all()

    assert saved.id == 1
    assert len(records) == 1
    assert records[0].category == "Salary"


def test_sqlite_delete(tmp_path):
    storage = SQLiteStorage(tmp_path / "finance.db")

    saved = storage.add(
        Transaction(
            amount=100,
            category="Food",
            transaction_type="expense",
            date="2026-08-01",
        )
    )

    assert storage.delete(saved.id) is True
    assert storage.get_all() == []
