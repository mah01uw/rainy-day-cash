"""
tracker.py
----------
Core business logic for managing the in-memory transaction ledger.
Handles creation, retrieval, modification, deletion, and summaries.
"""

from typing import Optional
from transaction import Transaction


class Tracker:
    """In-memory transaction ledger with auto-incrementing IDs.

    All mutation methods return the affected Transaction (or None)
    so callers can confirm the operation and display results.
    """

    def __init__(self) -> None:
        self._transactions: list[Transaction] = []
        self._next_id: int = 1

    # ── Private Helpers ─────────────────────────────────────────

    def _generate_id(self) -> str:
        """Produce the next sequential transaction ID."""
        tx_id = f"TXN-{self._next_id:03d}"
        self._next_id += 1
        return tx_id

    def _index_of(self, tx_id: str) -> Optional[int]:
        """Return the list index for a given tx_id, or None."""
        for i, tx in enumerate(self._transactions):
            if tx.tx_id == tx_id:
                return i
        return None

    # ── CRUD Operations ─────────────────────────────────────────

    def add_transaction(
        self,
        tx_type: str,
        amount: float,
        description: str = "No description",
        date: Optional[str] = None,
    ) -> Transaction:
        """Create and store a new transaction, returning it."""
        kwargs: dict = {
            "tx_id": self._generate_id(),
            "tx_type": tx_type,
            "amount": round(amount, 2),
            "description": description,
        }
        if date:
            kwargs["date"] = date

        transaction = Transaction(**kwargs)
        self._transactions.append(transaction)
        return transaction

    def find_transaction(self, tx_id: str) -> Optional[Transaction]:
        """Look up a single transaction by its ID."""
        idx = self._index_of(tx_id)
        return self._transactions[idx] if idx is not None else None

    def get_all_transactions(self) -> list[Transaction]:
        """Return a shallow copy of all transactions (sorted by date)."""
        return sorted(self._transactions, key=lambda tx: tx.date)

    def modify_transaction(
        self,
        tx_id: str,
        tx_type: Optional[str] = None,
        amount: Optional[float] = None,
        description: Optional[str] = None,
        date: Optional[str] = None,
    ) -> Optional[Transaction]:
        """Update one or more fields on an existing transaction.

        Only non-None arguments overwrite the current value.
        Returns the updated Transaction, or None if not found.
        """
        idx = self._index_of(tx_id)
        if idx is None:
            return None

        old = self._transactions[idx]
        self._transactions[idx] = Transaction(
            tx_id=old.tx_id,
            tx_type=tx_type if tx_type else old.tx_type,
            amount=round(amount, 2) if amount is not None else old.amount,
            description=description if description else old.description,
            date=date if date else old.date,
        )
        return self._transactions[idx]

    def delete_transaction(self, tx_id: str) -> Optional[Transaction]:
        """Remove a transaction by ID. Returns it, or None if missing."""
        idx = self._index_of(tx_id)
        if idx is None:
            return None
        return self._transactions.pop(idx)

    # ── Aggregations ────────────────────────────────────────────

    def get_balance(self) -> float:
        """Compute net balance across all transactions."""
        return sum(tx.signed_amount for tx in self._transactions)

    def get_summary(self) -> dict:
        """Return a dict with deposit/withdrawal totals and balance."""
        deposits = sum(tx.amount for tx in self._transactions if tx.tx_type == "deposit")
        withdrawals = sum(tx.amount for tx in self._transactions if tx.tx_type == "withdrawal")
        return {
            "total_deposits": round(deposits, 2),
            "total_withdrawals": round(withdrawals, 2),
            "balance": round(deposits - withdrawals, 2),
            "transaction_count": len(self._transactions),
        }
