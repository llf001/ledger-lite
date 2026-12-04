from datetime import date
from ledger.dates import month_key


def test_month_key():
    d = date(2025, 1, 15)
    assert month_key(d) == "2025-01"
