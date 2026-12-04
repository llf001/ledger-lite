from datetime import date


def month_key(d: date) -> str:
    """返回日期的年月字符串，格式为 "YYYY-MM"。"""
    date_str = d.isoformat()
    return date_str[:7]
