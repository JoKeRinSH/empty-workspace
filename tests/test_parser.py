from decimal import Decimal

from ledgerlint.parser import LedgerError, parse_ledger
from ledgerlint.summary import render_summary


def test_parse_and_summarize():
    rows = parse_ledger(
        "date,account,amount,tag\n"
        "2026-01-03,ops,-12.50,hosting\n"
        "2026-01-04,dev,-7.50,tools\n"
    )
    assert rows[0].amount == Decimal("-12.50")
    assert render_summary(rows) == "dev: -7.50\nops: -12.50"


def test_missing_column():
    try:
        parse_ledger("date,account,amount\n2026-01-03,ops,-1\n")
    except LedgerError as exc:
        assert "columns" in str(exc)
    else:
        raise AssertionError("expected LedgerError")
