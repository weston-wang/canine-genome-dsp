"""Rewrite the computed blocks of docs/SOFT_TISSUE_STATUS.md from the package.

The status document is an append-only dated record with the current answer at the top. Its tables
are not typed: each sits between a pair of markers and is regenerated here, and a test fails when
the document and the package disagree.

Usage:  PYTHONPATH=src python3 tools/soft_tissue_status.py
"""
from __future__ import annotations

import pathlib
import sys

DOC = pathlib.Path(__file__).resolve().parents[1] / "docs" / "SOFT_TISSUE_STATUS.md"


def blocks() -> dict[str, str]:
    from canine_dsp.soft_tissue import enumeration as en

    out = {"enumeration": en.render_markdown()}
    try:
        from canine_dsp.soft_tissue import report
    except ImportError:
        return out
    out.update(report.blocks())
    return out


def rewrite(text: str) -> str:
    for name, body in blocks().items():
        begin, end = f"<!-- {name}:begin -->\n", f"<!-- {name}:end -->"
        if begin not in text or end not in text:
            raise SystemExit(f"markers for the {name} block are missing from {DOC.name}")
        head, rest = text.split(begin, 1)
        _, tail = rest.split(end, 1)
        text = head + begin + body + end + tail
    return text


if __name__ == "__main__":
    DOC.write_text(rewrite(DOC.read_text()))
    sys.stdout.write(f"rewrote the computed blocks of {DOC.name}\n")
