"""Rewrite the computed blocks of docs/BONE_STATUS.md from the Bone package.

The status document is an append-only dated record with the current answer at the top. Its tables
are not typed: each sits between a pair of markers and is regenerated here, and a test fails when
the document and the package disagree.

Usage:  PYTHONPATH=src python3 tools/bone_status.py            rewrite the blocks
        PYTHONPATH=src python3 tools/bone_status.py --check    exit 1 if the document is stale
"""
from __future__ import annotations

import pathlib
import sys

DOC = pathlib.Path(__file__).resolve().parents[1] / "docs" / "BONE_STATUS.md"


def blocks() -> dict[str, str]:
    from canine_dsp.bone import report

    return report.blocks()


def linkify_the_prose(text: str) -> str:
    """Render every source in the hand-written prose as a link, the way the tables already are.

    Run over the whole document: linkify() is idempotent, so a source already rendered inside a
    generated block is left as it is.
    """
    from canine_dsp.bone import report

    return report.linkify(text)


def rewrite(text: str) -> str:
    text = linkify_the_prose(text)
    for name, body in blocks().items():
        begin, end = f"<!-- {name}:begin -->\n", f"<!-- {name}:end -->"
        if text.count(begin) != 1 or text.count(end) != 1:
            raise SystemExit(f"the {name} block needs exactly one pair of markers in {DOC.name}")
        head, rest = text.split(begin, 1)
        _, tail = rest.split(end, 1)
        text = head + begin + body + end + tail
    return text


if __name__ == "__main__":
    current = DOC.read_text()
    fresh = rewrite(current)
    if "--check" in sys.argv:
        if fresh != current:
            sys.stdout.write(f"{DOC.name} is stale: run tools/bone_status.py\n")
            raise SystemExit(1)
        sys.stdout.write(f"{DOC.name} matches the package\n")
    else:
        DOC.write_text(fresh)
        sys.stdout.write(f"rewrote the computed blocks of {DOC.name}\n")
