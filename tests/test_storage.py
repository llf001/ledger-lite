from datetime import date
from decimal import Decimal
from pathlib import Path
from ledger.storage import load_transactions, save_transactions
from ledger.transaction import Transaction


def test_to_dict_from_dict_roundtrip():
    """测试 Transaction 的 to_dict 和 from_dict 方法的正确性。"""
    tx = Transaction(date(2025, 1, 15), Decimal("32.5"), "餐饮", "午饭")
    restored = Transaction.from_dict(tx.to_dict())
    assert restored.describe() == tx.describe()


def test_save_and_load_file(tmp_path: Path):
    """测试 save_transactions 和 load_transactions 函数的正确性。"""
    tx = Transaction(date(2025, 1, 15), Decimal("32.5"), "餐饮", "午饭")
    file = tmp_path / "a.json"
    # 保存交易到文件并从文件加载交易
    save_transactions([tx], file)
    loaded = load_transactions(file)
    # 断言加载的交易与原始交易相同
    assert len(loaded) == 1
    assert loaded[0].describe() == tx.describe()
