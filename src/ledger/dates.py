from datetime import date

def month_key(d:date) -> str:
    """返回日期的年月字符串，格式为 "YYYY-MM"。"""
    d=d.isoformat()
    return d[:7]