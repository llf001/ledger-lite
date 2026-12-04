from datetime import date
from decimal import Decimal
from ledger.services import summarize_by_category
from ledger.transaction import Transaction


def test_Merge_for_the_same_category():
    """同分类合并"""
    # 1. 构造三条假数据
    tx1 = Transaction(date(2025, 1, 10), Decimal("10"), "吃饭")
    tx2 = Transaction(date(2025, 2, 10), Decimal("20"), "吃饭")
    tx3 = Transaction(date(2025, 1, 20), Decimal("30"), "超市")
    # 2. 放进一个列表
    txs = [tx1, tx2, tx3]
    result = summarize_by_category(txs, None)
    assert result["吃饭"] == Decimal("-30")
    assert result["超市"] == Decimal("-30")


def test_Filter_and_summarize_by_month():
    """按月份过滤汇总"""
    # 1. 构造四条假数据
    tx1 = Transaction(date(2025, 1, 10), Decimal("10"), "吃饭")
    tx2 = Transaction(date(2025, 1, 20), Decimal("30"), "超市")
    tx3 = Transaction(date(2025, 1, 21), Decimal("10"), "超市")
    tx4 = Transaction(date(2025, 2, 10), Decimal("20"), "吃饭")
    # 2. 放进一个列表
    txs = [tx1, tx2, tx3, tx4]
    result = summarize_by_category(txs, "2025-01")
    assert result["吃饭"] == Decimal("-10")
    assert result["超市"] == Decimal("-40")
