#!/usr/bin/env python3
"""One sentence: the optimistic lie told every morning."""

from __future__ import annotations

import os
import sys
from pathlib import Path

SENTENCE = (
    "Today I will answer messages like a functioning adult, eat lunch "
    "away from my keyboard, and go to bed at a time that would not make "
    "my alarm clock file a formal complaint."
)
MAX_LENGTH = 240


def gate(sentence: str) -> list[str]:
    """Collect every reason the sentence should not ship."""
    problems: list[str] = []
    if not sentence.strip():
        problems.append("blank sentence")
    if "\n" in sentence:
        problems.append("contains a newline")
    if len(sentence) > MAX_LENGTH:
        problems.append(f"{len(sentence)} chars exceeds {MAX_LENGTH}")
    return problems


def resolve_target() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def emit(sentence: str, target: Path) -> None:
    temporary = target.parent / f".{target.name}.{os.getpid()}.tmp"
    temporary.write_text(sentence + "\n", encoding="utf-8")
    os.replace(temporary, target)
    os.chmod(target, 0o644)
    confirmed = target.read_bytes().decode("utf-8")
    if confirmed != sentence + "\n":
        raise OSError("verification failed after writing entry.txt")


def run() -> int:
    issues = gate(SENTENCE)
    if issues:
        print("; ".join(issues), file=sys.stderr)
        return 1
    target = resolve_target()
    emit(SENTENCE, target)
    print(f"morning lie saved to {target} ({len(SENTENCE)}/{MAX_LENGTH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
