"""
Rainy Day Cash App
==================
A modular cash-tracking CLI application for managing personal
deposits, withdrawals, and transaction history via CSV storage.

Author: [Your Name]
"""

from tracker import Tracker
from csv_handler import CSVHandler
from utils import clear_screen, print_banner, format_currency, get_valid_amount, get_valid_date, confirm_action


def main_menu(tracker: Tracker) -> None:
    """Display the main menu and route user input to features."""
    menu_options = {
        "1": ("Record a Transaction", record_transaction),
        "2": ("View Transactions", view_transactions),
        "3": ("Modify a Transaction", modify_transaction),
        "4": ("Delete a Transaction", delete_transaction),
        "5": ("View Summary", view_summary),
        "6": ("Export to CSV", export_transactions),
        "7": ("Import from CSV", import_transactions),
        "8": ("Exit", None),
    }

    while True:
        clear_screen()
        print_banner()
        balance = tracker.get_balance()
        print(f"  Current Balance: {format_currency(balance)}\n")
        print("-" * 42)

        for key, (label, _) in menu_options.items():
            print(f"  [{key}] {label}")
        print("-" * 42)

        choice = input("\n  Select an option: ").strip()

        if choice == "8":
            print("\n  Thanks for using Rainy Day Cash. Goodbye!\n")
            break
        elif choice in menu_options:
            _, handler = menu_options[choice]
            handler(tracker)
        else:
            input("\n  Invalid selection. Press Enter to continue...")


# ── Feature Handlers ────────────────────────────────────────────


def record_transaction(tracker: Tracker) -> None:
    """Prompt the user to record a new deposit or withdrawal."""
    clear_screen()
    print("\n  ── Record a Transaction ──\n")

    tx_type = ""
    while tx_type not in ("deposit", "withdrawal"):
        tx_type = input("  Type (deposit / withdrawal): ").strip().lower()

    amount = get_valid_amount("  Amount: $")
    description = input("  Description: ").strip() or "No description"
    date = get_valid_date("  Date (YYYY-MM-DD or Enter for today): ")

    transaction = tracker.add_transaction(tx_type, amount, description, date)
    print(f"\n  ✓ {tx_type.capitalize()} of {format_currency(amount)} recorded. "
          f"(ID: {transaction.tx_id})")
    input("  Press Enter to continue...")


def view_transactions(tracker: Tracker) -> None:
    """Display all transactions in a formatted table."""
    clear_screen()
    print("\n  ── Transaction History ──\n")

    transactions = tracker.get_all_transactions()
    if not transactions:
        print("  No transactions found.")
        input("\n  Press Enter to continue...")
        return

    header = f"  {'ID':<6} {'Date':<12} {'Type':<12} {'Amount':>10}  {'Description'}"
    print(header)
    print("  " + "─" * 60)

    for tx in transactions:
        sign = "+" if tx.tx_type == "deposit" else "-"
        print(f"  {tx.tx_id:<6} {tx.date:<12} {tx.tx_type:<12} "
              f"{sign}{format_currency(tx.amount):>9}  {tx.description}")

    print("  " + "─" * 60)
    print(f"  Total transactions: {len(transactions)}")
    input("\n  Press Enter to continue...")


def modify_transaction(tracker: Tracker) -> None:
    """Allow the user to update fields on an existing transaction."""
    clear_screen()
    print("\n  ── Modify a Transaction ──\n")

    tx_id = input("  Enter Transaction ID to modify: ").strip()
    transaction = tracker.find_transaction(tx_id)

    if not transaction:
        print(f"\n  Transaction '{tx_id}' not found.")
        input("  Press Enter to continue...")
        return

    print(f"\n  Current: {transaction}")
    print("  (Press Enter to keep current value)\n")

    new_type = input(f"  Type [{transaction.tx_type}]: ").strip().lower()
    if new_type and new_type not in ("deposit", "withdrawal"):
        print("  Invalid type. Keeping original.")
        new_type = ""

    amount_input = input(f"  Amount [{transaction.amount}]: ").strip()
    new_amount = float(amount_input) if amount_input else None

    new_desc = input(f"  Description [{transaction.description}]: ").strip()
    new_date = get_valid_date(f"  Date [{transaction.date}]: ", allow_empty=True)

    updated = tracker.modify_transaction(
        tx_id,
        tx_type=new_type or None,
        amount=new_amount,
        description=new_desc or None,
        date=new_date,
    )

    if updated:
        print(f"\n  ✓ Transaction {tx_id} updated.")
    else:
        print(f"\n  Could not update transaction {tx_id}.")
    input("  Press Enter to continue...")


def delete_transaction(tracker: Tracker) -> None:
    """Remove a transaction by ID after user confirmation."""
    clear_screen()
    print("\n  ── Delete a Transaction ──\n")

    tx_id = input("  Enter Transaction ID to delete: ").strip()
    transaction = tracker.find_transaction(tx_id)

    if not transaction:
        print(f"\n  Transaction '{tx_id}' not found.")
        input("  Press Enter to continue...")
        return

    print(f"\n  Found: {transaction}")
    if confirm_action("  Are you sure you want to delete? (y/n): "):
        tracker.delete_transaction(tx_id)
        print(f"\n  ✓ Transaction {tx_id} deleted.")
    else:
        print("\n  Deletion cancelled.")
    input("  Press Enter to continue...")


def view_summary(tracker: Tracker) -> None:
    """Show a financial summary: total deposits, withdrawals, balance."""
    clear_screen()
    print("\n  ── Financial Summary ──\n")

    summary = tracker.get_summary()
    print(f"  Total Deposits:    {format_currency(summary['total_deposits'])}")
    print(f"  Total Withdrawals: {format_currency(summary['total_withdrawals'])}")
    print(f"  {'─' * 30}")
    print(f"  Net Balance:       {format_currency(summary['balance'])}")
    print(f"\n  Transactions:      {summary['transaction_count']}")
    input("\n  Press Enter to continue...")


def export_transactions(tracker: Tracker) -> None:
    """Export all transactions to a user-specified CSV file."""
    clear_screen()
    print("\n  ── Export Transactions ──\n")

    filepath = input("  Save as (e.g., transactions.csv): ").strip()
    if not filepath:
        filepath = "transactions.csv"
    if not filepath.endswith(".csv"):
        filepath += ".csv"

    transactions = tracker.get_all_transactions()
    rows_written = CSVHandler.export_to_csv(transactions, filepath)
    print(f"\n  ✓ Exported {rows_written} transactions to '{filepath}'.")
    input("  Press Enter to continue...")


def import_transactions(tracker: Tracker) -> None:
    """Import transactions from a CSV file into the tracker."""
    clear_screen()
    print("\n  ── Import Transactions ──\n")

    filepath = input("  CSV file path: ").strip()
    if not filepath:
        print("  No file provided.")
        input("  Press Enter to continue...")
        return

    imported = CSVHandler.import_from_csv(filepath)
    if imported is None:
        print(f"\n  Could not read '{filepath}'. Check the path and format.")
        input("  Press Enter to continue...")
        return

    count = 0
    for row in imported:
        tracker.add_transaction(
            tx_type=row["type"],
            amount=float(row["amount"]),
            description=row.get("description", "Imported"),
            date=row.get("date"),
        )
        count += 1

    print(f"\n  ✓ Imported {count} transactions from '{filepath}'.")
    input("  Press Enter to continue...")


# ── Entry Point ─────────────────────────────────────────────────

if __name__ == "__main__":
    tracker = Tracker()
    main_menu(tracker)
