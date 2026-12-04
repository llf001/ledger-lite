from decimal import Decimal
from ledger.exceptions import ValidationError


def format_amount(value: Decimal) -> str:
    """把金额格式化成两位小数的字符串。"""
    return f"{value:.2f}"


def parse_amount(raw: str) -> Decimal:
    """把用户输入的金额字符串转换成 Decimal 对象，并验证其合法性。"""
    try:
        amount = Decimal(raw)
        if amount < 0:
            raise ValidationError("金额必须大于0")
        return amount
    except Exception:
        raise ValidationError("金额必须是数字")
