from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any


VALID_TYPES = {"income", "expense"}


@dataclass(slots=True)
class Transaction:
    """Represents one income or expense transaction."""

    amount: float
    category: str
    transaction_type: str
    date: str
    description: str = ""
    id: int | None = None

    def __post_init__(self) -> None:
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if self.transaction_type not in VALID_TYPES:
            raise ValueError("Transaction type must be 'income' or 'expense'.")
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        datetime.strptime(self.date, "%Y-%m-%d")

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "transaction_type": self.transaction_type,
            "date": self.date,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Transaction":
        return cls(
            id=int(data["id"]) if data.get("id") is not None else None,
            amount=float(data["amount"]),
            category=str(data["category"]),
            transaction_type=str(data["transaction_type"]),
            date=str(data["date"]),
            description=str(data.get("description", "")),
        )
