#!/usr/bin/env python3
"""Emit a one-line dating-app bio written by a robot vacuum."""

from __future__ import annotations

import os
from pathlib import Path

BIO = (
    "Will eat your crumbs, lose a fight to a sock, and die an inch from my dock "
    "just to see if you'll carry me to bed."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(BIO.encode("utf-8"))


if __name__ == "__main__":
    main()
