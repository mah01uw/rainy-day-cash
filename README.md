# ☂ Rainy Day Cash App

A modular command-line cash tracking application built with Python. Designed for recording, managing, and exporting personal financial transactions with fast CSV-based data handling.

## Features

- **Record Transactions** — Log deposits and withdrawals with date, amount, and description
- **View History** — Formatted table view of all transactions sorted by date
- **Modify & Delete** — Update or remove any transaction by ID
- **Financial Summary** — Instant totals for deposits, withdrawals, and net balance
- **CSV Export/Import** — Read and write transaction data in under 10ms
- **Template Generator** — Create blank CSV templates for non-technical users

## Project Structure

```
rainy_day_cash/
├── main.py            # Entry point — menu loop and feature routing
├── transaction.py     # Transaction data model (dataclass)
├── tracker.py         # Core CRUD logic and aggregations
├── csv_handler.py     # CSV import, export, and template creation
├── utils.py           # Formatting, validation, and display helpers
└── README.md
```

## Getting Started

```bash
# No external dependencies — uses only the Python standard library
python main.py
```

**Requires:** Python 3.10+

## Usage

```
  ☂  ─────────────────────────────────── ☂
       Rainy Day Cash  v1.0.0
       Your personal cash tracker
  ☂  ─────────────────────────────────── ☂

  Current Balance: $0.00

  [1] Record a Transaction
  [2] View Transactions
  [3] Modify a Transaction
  [4] Delete a Transaction
  [5] View Summary
  [6] Export to CSV
  [7] Import from CSV
  [8] Exit
```

## CSV Format

The app reads and writes CSVs with the following columns:

| Column      | Example       |
|-------------|---------------|
| id          | TXN-001       |
| date        | 2025-01-15    |
| type        | deposit       |
| amount      | 250.00        |
| description | Paycheck      |

## Technical Highlights

- **Zero dependencies** — built entirely on Python's standard library (`csv`, `dataclasses`, `datetime`)
- **Modular architecture** — each module has a single responsibility, making the codebase easy to extend and test
- **Input validation** — guards against malformed amounts, dates, and CSV rows
- **Sub-10ms I/O** — CSV operations benchmarked with `time.perf_counter()` for performance tracking

## License

MIT
