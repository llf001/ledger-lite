import json
from pathlib import Path
from ledger.transaction import Transaction


def save_transactions(transactions: list[Transaction], path: Path) -> None:
    """把一组账目存到文件。"""
    data = [tx.to_dict() for tx in transactions]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
def load_transactions(path: Path) -> list[Transaction]:
    """从文件读出所有账目。"""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return [Transaction.from_dict(item) for item in data]