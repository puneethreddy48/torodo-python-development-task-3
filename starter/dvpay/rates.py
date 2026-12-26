"""Rate charts: rows are FLC % (whole numbers), columns are surface moisture % (steps of 0.5),
cells are rupees per kg of green leaf."""
from __future__ import annotations

import csv
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal  # noqa: F401
from pathlib import Path

BELOW_STANDARD_RATE = {"clonal": Decimal("12.00"), "seedling": Decimal("10.00")}


class RateChart:
    def __init__(self, leaf: str, cells: dict[tuple[Decimal, Decimal], Decimal]):
        self.leaf = leaf
        self.cells = cells                                          # {(flc_row, moisture_column): rate}
        self.flcs = sorted({flc for flc, _ in cells})               # e.g. [50, 51, ... 85]
        self.moistures = sorted({moisture for _, moisture in cells})  # e.g. [0.0, 0.5, ... 6.0]

    @classmethod
    def load(cls, leaf: str, path: Path) -> "RateChart":
        cells = {}
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            moistures = [Decimal(h) for h in header[1:]]
            for row in reader:
                flc = Decimal(row[0])
                for moisture, rate in zip(moistures, row[1:]):
                    cells[(flc, moisture)] = Decimal(rate)
        return cls(leaf, cells)

    def rate_for(self, flc: Decimal, moisture: Decimal) -> tuple[Decimal, bool]:
        """Return (rate per kg, is_below_standard) using PAYMENT-RULES.md section 3."""
        # TODO
        raise NotImplementedError("rate_for")


def load_charts(data_dir: Path) -> dict[str, RateChart]:
    return {
        "clonal": RateChart.load("clonal", data_dir / "rate_chart_clonal.csv"),
        "seedling": RateChart.load("seedling", data_dir / "rate_chart_seedling.csv"),
    }
