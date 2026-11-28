import argparse
from datetime import date
from decimal import Decimal
from pathlib import Path
from ledger.exceptions import ValidationError
from ledger.money import format_amount, parse_amount
from ledger.transaction import Transaction
from ledger.storage import load_transactions, save_transactions
from ledger.dates import month_key

DATA_FILE = Path("ledger_data.json")

def handle_add(args: argparse.Namespace) -> None:
    """处理 add 命令"""
    # 1. 把 args.date 变成 date 对象：date.fromisoformat(args.date)
    try:
        args.date = date.fromisoformat(args.date)
    except ValueError:
        raise ValidationError("日期格式错误")
    # 2. 把 args.amount 变成 Decimal 对象，并验证合法性：parse_amount(args.amount)
    args.amount = parse_amount(args.amount)
    # 3. 创建 Transaction 对象
    tx = Transaction(
        occurred_on=args.date,
        amount=args.amount,
        category=args.category,
        note=args.note
    )
    # 4. 如果 DATA_FILE 存在，用 load_transactions 读出来；不存在就是空列表 []
    if DATA_FILE.exists():
        transactions = load_transactions(DATA_FILE)
    else:
        transactions = []
    # 5. 把新对象 append 进去，然后 save_transactions 存盘
    transactions.append(tx)
    save_transactions(transactions, DATA_FILE)
    # 6. print("添加成功！")
    print("添加成功！")

def filter_by_month(transactions: list[Transaction], month: str | None) -> list[Transaction]:
    """根据月份过滤账目。如果 month 为空，返回全部。"""
    if month:
        transactions = [tx for tx in transactions if month_key(tx.occurred_on) == month]
    return transactions

def handle_list(args: argparse.Namespace) -> None:
    if not DATA_FILE.exists():
        print("账本空空如也")
        return
    transactions = load_transactions(DATA_FILE)
    filtered = filter_by_month(transactions, args.month)
    if not filtered:
        print("没有找到符合条件的账目")
        return
    for tx in filtered:
        print(tx.describe())

def handle_summary(args: argparse.Namespace):
    if not DATA_FILE.exists():
        print("账本空空如也")
        return
    transactions = load_transactions(DATA_FILE)
    result=summarize_by_category(transactions,args.month)
    totalexpenditure=0
    print(f'=== {args.month} 账单汇总 ===')
    for key,value in result.items():
        print(f'{key}：{format_amount(value)}')
        totalexpenditure+=value
    print(f'-----------------------')
    print(f'总支出: {totalexpenditure}')

def summarize_by_category(transactions: list[Transaction], month: str | None = None) -> dict[str, Decimal]:
    """按分类汇总金额。可以指定月份。"""
    # 用 filter_by_month 过滤数据
    transactions=filter_by_month(transactions,month)
    # 准备空字典 result = {}
    result = {}
    #   遍历过滤后的账目。对于每条账目：
    #   如果它的分类 (tx.category) 已经在字典里，就把金额加上去；
    #   如果不在，就把它加进字典，初始金额就是这个 tx.amount。
    for tx in transactions:
        if tx.category in result:
            result[tx.category]+=tx.amount
        else :
            result[tx.category]=tx.amount
    # 提示 4：最后返回这个字典
    return result
