"""命令行 EDA 小工具：快速查看 CSV 数据的规模、字段与缺失情况。

用法:
    python src/eda.py path/to/data.csv
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd


def summarize(df: pd.DataFrame) -> None:
    """打印数据集的基础概览信息。"""
    print("=" * 60)
    print(f"数据规模: {df.shape[0]} 行 × {df.shape[1]} 列")
    print("-" * 60)

    print("\n[字段类型]")
    print(df.dtypes.to_string())

    print("\n[缺失值统计]")
    missing = df.isna().sum()
    missing = missing[missing > 0]
    if missing.empty:
        print("无缺失值")
    else:
        print(missing.to_string())

    numeric = df.select_dtypes(include="number")
    if not numeric.empty:
        print("\n[数值字段描述性统计]")
        print(numeric.describe().round(2).to_string())

    print("\n[前 5 行预览]")
    print(df.head().to_string())
    print("=" * 60)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CSV 数据快速探索工具")
    parser.add_argument("csv_path", type=Path, help="CSV 文件路径")
    args = parser.parse_args(argv)

    if not args.csv_path.is_file():
        print(f"错误: 文件不存在 -> {args.csv_path}", file=sys.stderr)
        return 1

    try:
        df = pd.read_csv(args.csv_path)
    except Exception as exc:  # noqa: BLE001 - 面向 CLI 用户展示友好错误
        print(f"读取 CSV 失败: {exc}", file=sys.stderr)
        return 1

    if df.empty:
        print("警告: 数据集为空", file=sys.stderr)
        return 0

    summarize(df)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
