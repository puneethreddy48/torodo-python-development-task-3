"""Payment cycles: C1 = days 1-10, C2 = days 11-20, C3 = day 21 to month end."""
from __future__ import annotations

import math  # noqa: F401
import re
from dataclasses import dataclass
from datetime import date, timedelta

_CYCLE_ID = re.compile(r"^(\d{4})-(\d{2})-C([123])$")


@dataclass(frozen=True)
class Cycle:
    id: str        # e.g. "2026-11-C2"
    start: date
    end: date

    @property
    def days(self) -> int:
        return (self.end - self.start).days + 1

    @property
    def shifts(self) -> int:
        """Two shifts (M and E) per day."""
        return self.days * 2

    def contains(self, d: date) -> bool:
        return self.start <= d <= self.end

    @property
    def default_pay_date(self) -> date:
        return self.end + timedelta(days=3)


def parse_cycle_id(cycle_id: str) -> Cycle:
    """'2026-11-C2' -> Cycle('2026-11-C2', date(2026, 11, 11), date(2026, 11, 20))."""
    m = _CYCLE_ID.match(cycle_id)
    if not m:
        raise ValueError(f"not a cycle id: {cycle_id!r} (expected e.g. 2026-11-C2)")
    year, month, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if n == 1:
        start, end = date(year, month, 1), date(year, month, 10)
    elif n == 2:
        start, end = date(year, month, 11), date(year, month, 20)
    else:
        start, end = date(year, month, 21), date(year, month, 30)
    return Cycle(cycle_id, start, end)


def bonus_threshold(cycle_shifts: int) -> int:
    """80% of the cycle's shifts, rounded UP to a whole number (PAYMENT-RULES.md section 4)."""
    # TODO
    raise NotImplementedError("bonus_threshold")
