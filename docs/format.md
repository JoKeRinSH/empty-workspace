# Ledger CSV format

Ledger files are UTF-8 CSV documents with a header row containing `date`,
`account`, `amount`, and `tag`.

Dates use ISO-8601 (`YYYY-MM-DD`). Amounts use a decimal point and may be
negative. Account names and tags must be non-empty after trimming whitespace.
