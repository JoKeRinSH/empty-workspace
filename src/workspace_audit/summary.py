"""Formatting helpers for short project summaries."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


def summarize(config: Mapping[str, Any]) -> str:
    """Return a one-line summary for a normalized configuration."""

    name = str(config.get("name", "workspace"))
    workers = int(config.get("workers", 1))
    state = "enabled" if config.get("enabled", True) else "disabled"
    return f"{name}: {state} with {workers} worker(s)"
