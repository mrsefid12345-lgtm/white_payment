from __future__ import annotations

import argparse
import logging
from pathlib import Path

from src.csv_exporter import export_csv
from src.database import SQLiteStorage
from src.json_storage import JSONStorage
from src.reports import category_summary, create_monthly_chart, monthly_summary, statistics
from src.transaction_manager import TransactionManager


def setup_logging() -> None:
    Path("outputs").mkdir(exist_ok=True)
    logging.basicConfig(
        filename="outputs/app.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Finance Tracker - income and expense manager"
    )
    parser.add_argument(
        "--storage",
        choices=["sqlite", "json"],
        default="sqlite",
        help="Storage backend (default: sqlite)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Add a transaction")
    add.add_argument("type", choices=["income", "expense"])
    add.add_argument("amount", type=float)
    add.add_argument("category")
    add.add_argument("--date", default=None)
    add.add_argument("--description", default="")

    subparsers.add_parser("list", help="List all transactions")

    summary = subparsers.add_parser("summary", help="Show monthly summary")
    summary.add_argument("--month", default=None, help="YYYY-MM")

    categories = subparsers.add_parser("categories", help="Show expense categories")
    categories.add_argument("--month", default=None, help="YYYY-MM")

    subparsers.add_parser("stats", help="Show NumPy statistics")

    export = subparsers.add_parser("export-csv", help="Export transactions to CSV")
    export.add_argument("--output", default="outputs/transactions.csv")

    chart = subparsers.add_parser("chart", help="Create monthly Matplotlib chart")
    chart.add_argument("--output", default="outputs/monthly_report.png")

    delete = subparsers.add_parser("delete", help="Delete a transaction")
    delete.add_argument("id", type=int)

    return parser


def get_manager(storage_type: str) -> TransactionManager:
    if storage_type == "json":
        storage = JSONStorage()
    else:
        storage = SQLiteStorage()
    return TransactionManager(storage)


def print_transactions(transactions) -> None:
    if not transactions:
        print("No transactions found.")
        return

    print(
        f"{'ID':<5} {'Date':<12} {'Type':<9} "
        f"{'Amount':>14} {'Category':<18} Description"
    )
    print("-" * 85)
    for t in transactions:
        print(
            f"{str(t.id):<5} {t.date:<12} {t.transaction_type:<9} "
            f"{t.amount:>14,.2f} {t.category:<18} {t.description}"
        )


def main() -> int:
    setup_logging()
    parser = build_parser()
    args = parser.parse_args()

    try:
        manager = get_manager(args.storage)

        if args.command == "add":
            transaction = manager.add_transaction(
                amount=args.amount,
                category=args.category,
                transaction_type=args.type,
                transaction_date=args.date,
                description=args.description,
            )
            print(f"Transaction added successfully. ID: {transaction.id}")

        elif args.command == "list":
            print_transactions(manager.list_transactions())

        elif args.command == "summary":
            month = args.month or manager.current_month()
            result = monthly_summary(manager.list_transactions(), month)
            print(f"Month: {month}")
            print(f"Income : {result['income']:,.2f}")
            print(f"Expense: {result['expense']:,.2f}")
            print(f"Balance: {result['balance']:,.2f}")

        elif args.command == "categories":
            month = args.month or manager.current_month()
            df = category_summary(manager.list_transactions(), month)
            if df.empty:
                print("No expenses found.")
            else:
                print(df.to_string(index=False))

        elif args.command == "stats":
            result = statistics(manager.list_transactions())
            for key, value in result.items():
                print(f"{key}: {value:,.2f}")

        elif args.command == "export-csv":
            path = export_csv(manager.list_transactions(), args.output)
            print(f"CSV exported to: {path}")

        elif args.command == "chart":
            path = create_monthly_chart(manager.list_transactions(), args.output)
            print(f"Chart created: {path}")

        elif args.command == "delete":
            if manager.delete_transaction(args.id):
                print("Transaction deleted.")
            else:
                print("Transaction ID not found.")
                return 1

        return 0

    except Exception as exc:
        logging.getLogger(__name__).exception("Application error")
        print(f"Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
