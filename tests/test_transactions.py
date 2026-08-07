from models.transaction import Transaction
from src.json_storage import JSONStorage
from src.transaction_manager import TransactionManager


def test_add_transaction(tmp_path):
    storage = JSONStorage(tmp_path / "transactions.json")
    manager = TransactionManager(storage)

    transaction = manager.add_transaction(
        amount=1000,
        category="Salary",
        transaction_type="income",
        transaction_date="2026-08-01",
    )

    assert transaction.id == 1
    assert transaction.amount == 1000
    assert len(manager.list_transactions()) == 1


def test_delete_transaction(tmp_path):
    storage = JSONStorage(tmp_path / "transactions.json")
    manager = TransactionManager(storage)

    transaction = manager.add_transaction(
        500, "Food", "expense", "2026-08-02"
    )

    assert manager.delete_transaction(transaction.id) is True
    assert manager.list_transactions() == []


def test_transaction_dict_roundtrip():
    original = Transaction(
        id=7,
        amount=250.5,
        category="Transport",
        transaction_type="expense",
        date="2026-08-03",
        description="Taxi",
    )

    restored = Transaction.from_dict(original.to_dict())
    assert restored == original
