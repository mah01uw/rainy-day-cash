"""
csv_handler.py
--------------
Handles CSV import, export, and file creation for transaction data.
Uses Python's built-in csv module for reliable, fast parsing.
"""

import csv
import os
import time
from typing import Optional
from transaction import Transaction


# Column order used for all exported CSV files
CSV_COLUMNS = ["id", "date", "type", "amount", "description"]


class CSVHandler:
    """Static utility class for CSV read/write operations.

    All methods are stateless and operate purely on file I/O,
    keeping the module decoupled from the Tracker's internals.
    """

    @staticmethod
    def export_to_csv(transactions: list[Transaction], filepath: str) -> int:
        """Write a list of transactions to a CSV file.

        Args:
            transactions: Ordered list of Transaction objects.
            filepath:     Destination file path (created or overwritten).

        Returns:
            Number of data rows written.
        """
        start = time.perf_counter()

        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)

        with open(filepath, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            for tx in transactions:
                writer.writerow(tx.to_dict())

        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  (CSV export completed in {elapsed_ms:.1f} ms)")
        return len(transactions)

    @staticmethod
    def import_from_csv(filepath: str) -> Optional[list[dict]]:
        """Read transactions from a CSV file into a list of dicts.

        Expected columns: id (optional), date, type, amount, description.
        Rows missing required fields are skipped with a warning.

        Args:
            filepath: Path to the source CSV file.

        Returns:
            List of row dicts on success, or None if the file is unreadable.
        """
        if not os.path.isfile(filepath):
            return None

        start = time.perf_counter()
        results: list[dict] = []

        try:
            with open(filepath, mode="r", newline="", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)

                for row_num, row in enumerate(reader, start=2):
                    # Normalize keys to lowercase and strip whitespace
                    clean = {k.strip().lower(): v.strip() for k, v in row.items() if k}

                    if not clean.get("type") or not clean.get("amount"):
                        print(f"  ⚠ Skipping row {row_num}: missing type or amount.")
                        continue

                    try:
                        float(clean["amount"])
                    except ValueError:
                        print(f"  ⚠ Skipping row {row_num}: invalid amount '{clean['amount']}'.")
                        continue

                    results.append(clean)

        except (csv.Error, UnicodeDecodeError) as exc:
            print(f"  ⚠ CSV read error: {exc}")
            return None

        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"  (CSV import completed in {elapsed_ms:.1f} ms)")
        return results

    @staticmethod
    def create_template(filepath: str = "template.csv") -> str:
        """Generate a blank CSV template with the correct headers.

        Useful for giving non-technical users a starting point for
        bulk-importing their own transaction data.

        Returns:
            The filepath that was written.
        """
        with open(filepath, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(CSV_COLUMNS)
            # Write one example row as guidance
            writer.writerow(["TXN-001", "2025-01-15", "deposit", "250.00", "Paycheck"])

        print(f"  ✓ Template created: {filepath}")
        return filepath
