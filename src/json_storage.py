from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

from models.transaction import Transaction
from src.exceptions import StorageError


class JSONStorage:
    """JSON persistence layer."""

    def __init__(self, file_path: str | Path = "data/transactions.json") -> None:
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self._write([])

    def _write(self, data: list[dict]) -> None:
        try:
            self.file_path.write_text(
                json.dumps(data, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
        except OSError as exc:
            raise StorageError(f"Could not write JSON file: {exc}") from exc

    def get_all(self) -> list[Transaction]:
        try:
            raw = json.loads(self.file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise StorageError(f"Could not read JSON file: {exc}") from exc

        if not isinstance(raw, list):
            raise StorageError("JSON root must be a list.")

        return [Transaction.from_dict(item) for item in raw]

    def add(self, transaction: Transaction) -> Transaction:
        transactions = self.get_all()
        existing_ids = [t.id for t in transactions if t.id is not None]
        transaction.id = (max(existing_ids) + 1) if existing_ids else 1
        transactions.append(transaction)
        self._write([t.to_dict() for t in transactions])
        return transaction

    def delete(self, transaction_id: int) -> bool:
        transactions = self.get_all()
        remaining = [t for t in transactions if t.id != transaction_id]
        if len(remaining) == len(transactions):
            return False
        self._write([t.to_dict() for t in remaining])
        return True

    def replace_all(self, transactions: Iterable[Transaction]) -> None:
        self._write([t.to_dict() for t in transactions])
