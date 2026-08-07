from __future__ import annotations

import logging
from datetime import date

from models.transaction import Transaction
from src.exceptions import ValidationError
from src.validators import (
    validate_amount,
    validate_category,
    validate_date,
    validate_type,
)

logger = logging.getLogger(__name__)


class TransactionManager:
    """Application service for transaction operations."""

    def __init__(self, storage) -> None:
        self.storage = storage

    def add_transaction(
        self,
        amount,
        category: str,
        transaction_type: str,
        transaction_date: str | None = None,
        description: str = "",
    ) -> Transaction:
        transaction = Transaction(
            amount=validate_amount(amount),
            category=validate_category(category),
            transaction_type=validate_type(transaction_type),
            date=validate_date(transaction_date),
            description=description.strip(),
        )
        saved = self.storage.add(transaction)
        logger.info("Added transaction id=%s", saved.id)
        return saved

    def list_transactions(self) -> list[Transaction]:
        return self.storage.get_all()

    def delete_transaction(self, transaction_id: int) -> bool:
        if transaction_id <= 0:
            raise ValidationError("Transaction ID must be positive.")
        deleted = self.storage.delete(transaction_id)
        if deleted:
            logger.info("Deleted transaction id=%s", transaction_id)
        return deleted

    @staticmethod
    def current_month() -> str:
        return date.today().strftime("%Y-%m")
