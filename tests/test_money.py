from decimal import Decimal
from ledger.money import format_amount


def test_format_amount_basic():
    assert format_amount(Decimal("32.5")) == "32.50"
