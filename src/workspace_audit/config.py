"""Configuration loading helpers used by the example package."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


DEFAULTS: dict[str, Any] = {
    "name": "workspace",
    "enabled": True,
    "workers": 2,
}


def _as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        normalized = value.strip().lower()
        if normalized in {"1", "true", "yes", "on"}:
            return True
        if normalized in {"0", "false", "no", "off"}:
            return False
    return bool(value)


def load_config(values: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """Return a normalized configuration mapping with defaults applied."""

    merged = dict(DEFAULTS)
    if values:
        merged.update(values)

    name = str(merged.get("name") or "").strip()
    if not name:
        raise ValueError("configuration name must not be empty")

    try:
        workers = int(merged.get("workers", DEFAULTS["workers"]))
    except (TypeError, ValueError) as exc:
        raise ValueError("workers must be an integer") from exc
    if workers < 1:
        raise ValueError("workers must be at least 1")

    return {
        "name": name,
        "enabled": _as_bool(merged.get("enabled")),
        "workers": workers,
    }
