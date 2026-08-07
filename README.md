# Finance Tracker

A clean Python command-line finance tracker for recording income and expenses, categorizing transactions, generating monthly reports, exporting CSV files, and creating charts.

## Features

- Add income and expenses
- Categorize transactions
- Store data in SQLite or JSON
- Monthly income/expense/balance summary
- Expense-by-category reports
- NumPy statistics
- Pandas data analysis
- Matplotlib monthly charts
- CSV export
- Input validation and error handling
- Application logging
- Unit tests with pytest
- Jupyter notebook for exploratory analysis
- Git-ready project structure

## Project structure

```text
finance_tracker/
├── .venv/
├── data/
│   ├── transactions.json
│   └── finance.db
├── models/
│   ├── __init__.py
│   └── transaction.py
├── notebooks/
│   └── analysis.ipynb
├── outputs/
├── src/
│   ├── __init__.py
│   ├── csv_exporter.py
│   ├── database.py
│   ├── exceptions.py
│   ├── json_storage.py
│   ├── reports.py
│   ├── transaction_manager.py
│   └── validators.py
├── tests/
│   ├── __init__.py
│   ├── test_reports.py
│   ├── test_storage.py
│   └── test_transactions.py
├── .gitignore
├── main.py
├── pyproject.toml
└── requirements.txt
```

## Setup on Windows

Create and activate the virtual environment:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

Upgrade pip:

```cmd
python -m pip install --upgrade pip
```

Install dependencies:

```cmd
pip install -r requirements.txt
```

Or install the project with development dependencies:

```cmd
pip install -e ".[dev]"
```

## Run

Add income:

```cmd
python main.py add income 5000000 Salary --description "Monthly salary"
```

Add expense:

```cmd
python main.py add expense 250000 Food --description "Groceries"
```

List transactions:

```cmd
python main.py list
```

Monthly report:

```cmd
python main.py summary --month 2026-08
```

If `--month` is omitted, the current month is used.

Expense categories:

```cmd
python main.py categories --month 2026-08
```

NumPy statistics:

```cmd
python main.py stats
```

Export CSV:

```cmd
python main.py export-csv
```

Create a Matplotlib chart:

```cmd
python main.py chart
```

Delete a transaction:

```cmd
python main.py delete 1
```

## JSON storage

To use JSON instead of SQLite:

```cmd
python main.py --storage json add income 5000000 Salary
python main.py --storage json list
python main.py --storage json summary --month 2026-08
```

SQLite is the default storage backend.

## Tests

Run all unit tests:

```cmd
pytest
```

Or:

```cmd
python -m pytest
```

## Git

Initialize the repository:

```cmd
git init
```

Check the repository:

```cmd
git status
```

Create the first commit:

```cmd
git add .
git commit -m "Initial finance tracker project"
```

Recommended future workflow:

```cmd
git add .
git commit -m "Add monthly reporting"
git status
```

## Libraries

### NumPy

Used for numerical statistics such as mean, median, standard deviation and total amounts.

### Pandas

Used for DataFrame-based transaction analysis, grouping, filtering and CSV-related data processing.

### Matplotlib

Used to generate monthly income-versus-expense charts.

### SQLite

Python's built-in `sqlite3` module provides a persistent relational database without requiring an external database server.

### JSON

Used as a simple portable storage option.

### pytest

Used for unit testing the model, storage and reporting layers.

## Data safety

Generated database, JSON and output files are ignored by Git by default. This prevents personal financial data from accidentally being committed.

## Architecture

The project separates concerns:

- `models/` contains data models.
- `src/database.py` handles SQLite.
- `src/json_storage.py` handles JSON.
- `src/transaction_manager.py` contains application logic.
- `src/validators.py` validates user input.
- `src/reports.py` handles Pandas/NumPy/Matplotlib reporting.
- `src/csv_exporter.py` handles CSV export.
- `main.py` is the CLI entry point.
- `tests/` contains unit tests.
- `notebooks/` contains exploratory analysis.
