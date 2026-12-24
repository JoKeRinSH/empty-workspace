"""Text summaries for parsed ledger rows."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from decimal import Decimal

from .parser import LedgerRow


def totals_by_account(rows: Iterable[LedgerRow]) -> dict[str, Decimal]:
    totals: defaultdict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    for row in rows:
        totals[row.account] += row.amount
    return dict(sorted(totals.items()))


def render_summary(rows: Iterable[LedgerRow]) -> str:
    totals = totals_by_account(rows)
    return "\n".join(f"{account}: {amount}" for account, amount in totals.items())
