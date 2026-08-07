from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterable

from models.transaction import Transaction
from src.exceptions import StorageError


class SQLiteStorage:
    """SQLite persistence layer."""

    def __init__(self, db_path: str | Path = "data/finance.db") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        try:
            with self._connect() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS transactions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        amount REAL NOT NULL CHECK(amount > 0),
                        category TEXT NOT NULL,
                        transaction_type TEXT NOT NULL
                            CHECK(transaction_type IN ('income', 'expense')),
                        date TEXT NOT NULL,
                        description TEXT DEFAULT ''
                    )
                    """
                )
                conn.execute(
                    "CREATE INDEX IF NOT EXISTS idx_transactions_date "
                    "ON transactions(date)"
                )
        except sqlite3.Error as exc:
            raise StorageError(f"Could not initialize SQLite: {exc}") from exc

    def add(self, transaction: Transaction) -> Transaction:
        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    """
                    INSERT INTO transactions
                    (amount, category, transaction_type, date, description)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        transaction.amount,
                        transaction.category,
                        transaction.transaction_type,
                        transaction.date,
                        transaction.description,
                    ),
                )
                transaction.id = cursor.lastrowid
            return transaction
        except sqlite3.Error as exc:
            raise StorageError(f"Could not save transaction: {exc}") from exc

    def get_all(self) -> list[Transaction]:
        try:
            with self._connect() as conn:
                rows = conn.execute(
                    "SELECT * FROM transactions ORDER BY date DESC, id DESC"
                ).fetchall()
            return [Transaction.from_dict(dict(row)) for row in rows]
        except sqlite3.Error as exc:
            raise StorageError(f"Could not read transactions: {exc}") from exc

    def delete(self, transaction_id: int) -> bool:
        try:
            with self._connect() as conn:
                cursor = conn.execute(
                    "DELETE FROM transactions WHERE id = ?",
                    (transaction_id,),
                )
            return cursor.rowcount > 0
        except sqlite3.Error as exc:
            raise StorageError(f"Could not delete transaction: {exc}") from exc

    def replace_all(self, transactions: Iterable[Transaction]) -> None:
        try:
            with self._connect() as conn:
                conn.execute("DELETE FROM transactions")
                conn.executemany(
                    """
                    INSERT INTO transactions
                    (amount, category, transaction_type, date, description)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            t.amount,
                            t.category,
                            t.transaction_type,
                            t.date,
                            t.description,
                        )
                        for t in transactions
                    ],
                )
        except sqlite3.Error as exc:
            raise StorageError(f"Could not replace SQLite data: {exc}") from exc
