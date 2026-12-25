"""Estimate the cost of uncensored DeepSeek V4.1 Flash 1214 on each provider in prices.csv.

python cost.py REQUESTS INPUT_TOKENS OUTPUT_TOKENS
"""
from csv import DictReader
from decimal import Decimal
from pathlib import Path
import sys


def cost(row, requests, tokens_in, tokens_out):
    each = Decimal(row["input_usd_per_1m"]) * tokens_in + Decimal(row["output_usd_per_1m"]) * tokens_out
    return each * requests / 1_000_000


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    usage = [int(value) for value in sys.argv[1:]]
    with (Path(__file__).parent / "prices.csv").open(encoding="utf-8", newline="") as file:
        for row in sorted(DictReader(file), key=lambda row: cost(row, *usage)):
            print(f"{row['provider']:<16} ${cost(row, *usage):.2f}")
