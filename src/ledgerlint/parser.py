"""CSV ledger parsing and row validation."""

from __future__ import annotations

import csv
import datetime as dt
import io
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


class LedgerError(ValueError):
    """Raised when ledger input cannot be parsed."""


@dataclass(frozen=True, slots=True)
class LedgerRow:
    date: dt.date
    account: str
    amount: Decimal
    tag: str


def parse_ledger(text: str) -> list[LedgerRow]:
    reader = csv.DictReader(io.StringIO(text))
    required = {"date", "account", "amount", "tag"}
    if reader.fieldnames is None or not required.issubset(reader.fieldnames):
        raise LedgerError("expected date, account, amount, and tag columns")

    rows: list[LedgerRow] = []
    for line, raw in enumerate(reader, start=2):
        try:
            day = dt.date.fromisoformat(raw["date"])
            amount = Decimal(raw["amount"])
        except (TypeError, ValueError, InvalidOperation) as exc:
            raise LedgerError(f"invalid value on line {line}") from exc
        account = raw["account"].strip()
        tag = raw["tag"].strip()
        if not account or not tag:
            raise LedgerError(f"missing text field on line {line}")
        rows.append(LedgerRow(day, account, amount, tag))
    return rows
