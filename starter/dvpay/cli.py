"""Command line:  python -m dvpay run --data data --cycle 2026-11-C2 --out out [--pay-date 2026-11-23]"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from .cycle import parse_cycle_id
from .loaders import load_collections, load_input_sales, load_loans, load_growers, load_opening_carry_forward  # noqa: F401
from .rates import load_charts  # noqa: F401


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dvpay", description="Devamalai ten-day payment run (fictional co-operative).")
    sub = p.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="compute bills and write all output files for one cycle")
    run.add_argument("--data", type=Path, default=Path("data"), help="folder with the input CSV files")
    run.add_argument("--cycle", required=True, help="cycle id, for example 2026-11-C2")
    run.add_argument("--out", type=Path, default=Path("out"), help="output root; files go to OUT/<cycle-id>/")
    run.add_argument("--pay-date", type=date.fromisoformat, default=None,
                     help="payment date YYYY-MM-DD (default: 3 days after the cycle ends)")
    return p


def run_cycle(data_dir: Path, cycle_id: str, out_root: Path, pay_date: date | None) -> int:
    """Do the whole payment run and write every file listed in PAYMENT-RULES.md section 9.

    Collections file name: data/collections_<cycle-id>.csv
    Return 0 on success. On a bad cycle id or a missing input file, print one clear
    line to stderr and return 1 (no traceback).
    """
    cycle = parse_cycle_id(cycle_id)  # noqa: F841
    # TODO
    raise NotImplementedError("run_cycle")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "run":
        return run_cycle(args.data, args.cycle, args.out, args.pay_date)
    return 2


if __name__ == "__main__":
    sys.exit(main())
