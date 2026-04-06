from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TaskResult:
    """Simple result structure for checklist progress."""

    total_items: int
    fixed_items: int


@dataclass(frozen=True)
class FixItem:
    """Structured representation of one fix task."""

    name: str
    fixed: bool = False


def parse_items(raw_text: str) -> list[str]:
    """Split comma-separated fix items into a clean list."""
    return [item.strip() for item in raw_text.split(",") if item.strip()]


def parse_fixes(raw_text: str) -> list[FixItem]:
    """Convert free-form comma-separated text into FixItem objects."""
    return [FixItem(name=item, fixed=False) for item in parse_items(raw_text)]


def collect_fixes(items: list[str], keyword: str) -> list[str]:
    """
    Return items that contain the keyword (case-insensitive).

    If keyword is empty, return all items.
    """
    clean_keyword = keyword.strip().lower()
    if not clean_keyword:
        return list(items)

    return [item for item in items if clean_keyword in item.lower()]


def count_fixed_items(raw_text: str) -> TaskResult:
    """
    Count checklist-like lines.

    A line is considered:
    - fixed when it starts with: [x] or [X]
    - pending when it starts with: [ ]
    """
    fixed = 0
    total = 0

    for raw_line in raw_text.splitlines():
        line = raw_line.strip()
        if line.startswith("[x]") or line.startswith("[X]"):
            fixed += 1
            total += 1
        elif line.startswith("[ ]"):
            total += 1

    return TaskResult(total_items=total, fixed_items=fixed)


def build_report(result: TaskResult) -> str:
    """Build a human-friendly checklist progress report."""
    if result.total_items == 0:
        return "No fix tasks found."

    remaining = result.total_items - result.fixed_items
    return (
        f"Fix Project Status: {result.fixed_items}/{result.total_items} fixed "
        f"({remaining} remaining)"
    )
