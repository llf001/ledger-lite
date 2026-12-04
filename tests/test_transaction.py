from datetime import date
from decimal import Decimal
from ledger.transaction import Transaction


def test_describe():
    tx = Transaction(
        occurred_on=date(2025, 1, 15),
        amount=Decimal("32.5"),
        category="餐饮",
        note="午饭",
    )
    assert tx.describe() == "2025-01-15 支出 32.50 餐饮"


def test_note_defaults_to_empty():
    tx = Transaction(
        occurred_on=date(2025, 1, 15),
        amount=Decimal("32.5"),
        category="餐饮",
    )
    assert tx.note == ""
