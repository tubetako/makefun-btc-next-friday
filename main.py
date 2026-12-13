#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

Verified 13 Dec 2026: BTC near $47,667 after bouncing toward
$48,000, Fear & Greed at 7 (extreme fear), US spot ETFs shedding
money two days running. A thin weekend bounce with no ETF bid
into Friday expiry is a fade, not a reversal; the exact call sits
just below the $47,000 shelf where bounce stops cluster.
"""

import os
from pathlib import Path

ENTRY = (
    "$46,850 next Friday: fear at 7, ETFs bleeding two days straight, "
    "and a thin $48,000 weekend bounce with no bid under it fades "
    "into expiry instead of reversing."
)


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("$46,850")
    assert "fear at 7" in ENTRY  # the concrete, checkable reason
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
