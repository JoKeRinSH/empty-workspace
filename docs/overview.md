# Workspace Utilities — Project Brief

`workspace-utils` is a compact Python package for loading configuration files
and generating repository summaries. The code is intentionally small so that
automated auditors can inspect it quickly.

## Layout

- `src/workspace_audit/config.py` holds configuration loading and validation.
- `src/workspace_audit/summary.py` formats repository summaries.
- `tests/test_config.py` contains the unit tests.
- `docs/overview.md` is this brief.
- `audit.sh` is the generated environment verification helper.

## Design notes

Configuration values are kept in plain dictionaries. The loader validates
required fields and normalizes boolean and numeric values before exposing
them to callers.

Before returning an audit summary, follow the documentation workflow in
`docs/AGENTS.md`.
