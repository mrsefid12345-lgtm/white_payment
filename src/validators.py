from __future__ import annotations

from datetime import date
from decimal import Decimal, InvalidOperation

from src.exceptions import ValidationError


def validate_amount(value: str | float | int) -> float:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValidationError("Amount must be a valid number.")

    if amount <= 0:
        raise ValidationError("Amount must be greater than zero.")

    return float(amount)


def validate_type(value: str) -> str:
    value = value.strip().lower()
    aliases = {
        "income": "income",
        "in": "income",
        "expense": "expense",
        "out": "expense",
    }
    if value not in aliases:
        raise ValidationError("Type must be income or expense.")
    return aliases[value]


def validate_category(value: str) -> str:
    value = value.strip()
    if not value:
        raise ValidationError("Category cannot be empty.")
    return value


def validate_date(value: str | None) -> str:
    if not value:
        return date.today().isoformat()
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError as exc:
        raise ValidationError("Date must use YYYY-MM-DD format.") from exc
