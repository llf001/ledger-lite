import argparse
import sys
from ledger.exceptions import ValidationError
from ledger.services import handle_add, handle_list, handle_summary


def main(argv: list[str] | None = None) -> int:
    """主函数，处理命令行参数"""
    parser = argparse.ArgumentParser(prog="ledger", description="个人记账工具")
    parser.add_argument("--version", action="version", version="ledger 0.1.0")
    # 划定子命令区域
    subparsers = parser.add_subparsers(dest="command", required=True)
    # 添加 add 子命令
    parser_add = subparsers.add_parser("add", help="记一笔账")
    parser_add.add_argument("--date", required=True, help="日期，如 2025-01-15")
    parser_add.add_argument("--amount", required=True, help="金额，如 32.5")
    parser_add.add_argument("--category", required=True, help="分类，如 餐饮")
    parser_add.add_argument(
        "--kind",
        choices=["收入", "支出"],
        default="支出",
        help="交易类型，如 收入 或 支出",
    )
    parser_add.add_argument("--note", default="", help="备注（可选）")
    parser_add.set_defaults(func=handle_add)  # 敲了 add，就调用 handle_add
    # 添加 list 子命令
    parser_list = subparsers.add_parser("list", help="查看账本")
    parser_list.add_argument("--month", help="按月份过滤，如 2025-01")
    parser_list.set_defaults(func=handle_list)  # 敲了 list，就调用 handle_list
    # 添加 summary 子命令
    parser_summary = subparsers.add_parser("summary", help="汇总统计")
    parser_summary.add_argument("--month", help="按月份过滤，如 2025-01")
    parser_summary.set_defaults(
        func=handle_summary
    )  # 敲了 summary，就调用 handle_summary
    # 解析参数
    args = parser.parse_args(argv)
    # 调用对应的处理函数
    try:
        args.func(args)
        return 0  # 返回0退出码表示成功
    except ValidationError as e:
        print(f"错误：{e}")
        return 1  # 返回非0退出码表示失败


if __name__ == "__main__":
    sys.exit(main())
