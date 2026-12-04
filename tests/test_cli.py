from datetime import date
from decimal import Decimal
from ledger.cli import main
import pytest
from ledger.services import filter_by_month
from ledger.transaction import Transaction


def test_filter_by_month():
    # 1. 构造三条假数据
    tx1 = Transaction(date(2025, 1, 10), Decimal("10"), "吃饭")
    tx2 = Transaction(date(2025, 2, 10), Decimal("20"), "打车")
    tx3 = Transaction(date(2025, 1, 20), Decimal("30"), "超市")
    # 2. 放进一个列表
    txs = [tx1, tx2, tx3]
    # 3. 调用过滤函数，查 2025-01
    result = filter_by_month(txs, "2025-01")
    # 4. 断言（Assertions）
    assert len(result) == 2
    assert tx1 in result
    assert tx3 in result
    assert tx2 not in result


def test_filter_no_month_returns_all():
    tx1 = Transaction(date(2025, 1, 10), Decimal("10"), "吃饭")
    tx2 = Transaction(date(2025, 2, 10), Decimal("20"), "打车")
    tx3 = Transaction(date(2025, 1, 20), Decimal("30"), "超市")
    txs = [tx1, tx2, tx3]
    # 传None 返回所有
    result = filter_by_month(txs, None)
    # 4. 断言（Assertions）
    assert len(result) == 3
    assert tx1 in result
    assert tx3 in result
    assert tx2 in result


def test_version_exits_zero():
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])
    assert exc_info.value.code == 0
