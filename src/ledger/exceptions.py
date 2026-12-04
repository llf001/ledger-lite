class LedgerError(Exception):
    """所有账本错误的基类"""

    pass


class ValidationError(LedgerError):
    """输入的数据不合法（比如日期错、金额错）"""

    pass
