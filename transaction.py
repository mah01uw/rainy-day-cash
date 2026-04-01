"""
transaction.py
--------------
Data model representing a single financial transaction.
"""

from dataclasses import dataclass, field
from datetime import date as date_type


@dataclass
class Transaction:
    """Immutable-style record for a single deposit or withdrawal.

    Attributes:
        tx_id:       Unique identifier string (e.g., "TXN-001").
        tx_type:     Either 'deposit' or 'withdrawal'.
        amount:      Positive float representing the dollar amount.
        description: Freeform text label for the transaction.
        date:        ISO-formatted date string (YYYY-MM-DD).
    """

    tx_id: str
    tx_type: str
    amount: float
    description: str
    date: str = field(default_factory=lambda: str(date_type.today()))

    # ── Validation ──────────────────────────────────────────────

    def __post_init__(self) -> None:
        if self.tx_type not in ("deposit", "withdrawal"):
            raise ValueError(f"Invalid transaction type: '{self.tx_type}'")
        if self.amount < 0:
            raise ValueError("Amount must be non-negative.")

    # ── Convenience ─────────────────────────────────────────────

    @property
    def signed_amount(self) -> float:
        """Return positive for deposits, negative for withdrawals."""
        return self.amount if self.tx_type == "deposit" else -self.amount

    def to_dict(self) -> dict:
        """Serialize the transaction to a plain dictionary."""
        return {
            "id": self.tx_id,
            "date": self.date,
            "type": self.tx_type,
            "amount": f"{self.amount:.2f}",
            "description": self.description,
        }

    def __str__(self) -> str:
        sign = "+" if self.tx_type == "deposit" else "-"
        return (
            f"[{self.tx_id}] {self.date}  {self.tx_type:<10}  "
            f"{sign}${self.amount:,.2f}  {self.description}"
        )
