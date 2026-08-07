class FinanceTrackerError(Exception):
    """Base exception for the application."""


class StorageError(FinanceTrackerError):
    """Raised when reading or writing persistent data fails."""


class ValidationError(FinanceTrackerError):
    """Raised when user input is invalid."""
