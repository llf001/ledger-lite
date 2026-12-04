from datetime import date
from decimal import Decimal
from ledger.money import format_amount


class Transaction:
    """
    交易类，表示一笔交易。
    occurred_on: 交易发生的日期
    kind: 交易类型
    amount: 交易金额
    category: 交易类别
    note: 交易备注
    """

    def __init__(
        self,
        occurred_on: date,
        amount: Decimal,
        category: str,
        kind: str = "支出",
        note: str = "",
    ) -> None:
        self.occurred_on = occurred_on
        self.amount = amount
        self.category = category
        self.kind = kind
        self.note = note

    def describe(self) -> str:
        """返回交易的描述信息。"""
        return f"{self.occurred_on} {self.kind} {format_amount(self.amount)} {self.category}"

    def to_dict(self) -> dict:
        """将交易信息转换为字典格式。"""
        return {
            "occurred_on": self.occurred_on.isoformat(),
            "amount": str(self.amount),
            "category": self.category,
            "kind": self.kind,
            "note": self.note,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        """从字典格式的数据创建一个 Transaction 实例。"""
        return cls(
            occurred_on=date.fromisoformat(data["occurred_on"]),
            amount=Decimal(data["amount"]),
            category=data["category"],
            kind=data["kind"],
            note=data["note"],
        )
