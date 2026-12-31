"""Regenerate the tables in docs/MAMMARY_STATUS.md from the code.

Every table in the status record that could drift from the model is written by this script and
sits between a pair of markers:

    <!-- BEGIN GENERATED: <name> -->
    ...
    <!-- END GENERATED: <name> -->

Run `python tools/mammary_record.py` to rewrite them in place, or with `--check` to fail if the
committed file differs from what the code produces. A test runs the check, so a table edited by
hand, or a model changed without regenerating the record, fails the suite.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

DOC = ROOT / "docs" / "MAMMARY_STATUS.md"


def _cell(text: str) -> str:
    return str(text).replace("|", "/").replace("\n", " ")


def sites_table() -> str:
    from canine_dsp import mammary_sites as st
    lines = ["| Site | Status | Barrier | Frequency where counted | What the evidence is |",
             "|---|---|---|---|---|"]
    for r in st.table():
        barrier = r["barrier"].split(":")[0]
        figs = "; ".join(r["figures"]) or "no count"
        lines.append(f"| {_cell(r['site'])} | {r['status']} | {_cell(barrier)} | {figs} | "
                     f"{_cell(r['evidence'])} |")
    counts = st.statuses()
    lines.append("")
    lines.append("Counted by the code, not by hand: "
                 + ", ".join(f"{len(v)} {k}" for k, v in counts.items())
                 + f"; {len(st.SITES)} rows in all.")
    return "\n".join(lines)


def escapes_table() -> str:
    from canine_dsp import mammary_escapes as es
    lines = ["| Route | Kind | What it is | How often, where counted | Evidence grade |",
             "|---|---|---|---|---|"]
    for r in es.table():
        lines.append(f"| {_cell(r['key'])} {_cell(r['name'])} | {_cell(r['kind'])} | "
                     f"{_cell(r['plainly'])} | {_cell(r['figures'])} | {_cell(r['basis'])} |")
    counts = es.counts()
    lines.append("")
    lines.append("Counted by the code, not by hand: "
                 + ", ".join(f"{v} {k}" for k, v in counts.items()) + ".")
    return "\n".join(lines)


def second_enumeration_table() -> str:
    from canine_dsp import mammary_escapes as es
    lines = ["| Item of the independent list | Maps to | Note |", "|---|---|---|"]
    for r in es.second_enumeration_rows():
        lines.append(f"| {_cell(r['item'])} | {_cell(r['maps_to'])} | {_cell(r['note'])} |")
    return "\n".join(lines)


GENERATORS = {
    "sites": sites_table,
    "escapes": escapes_table,
    "second enumeration": second_enumeration_table,
}


def render(text: str) -> str:
    def _sub(m: re.Match) -> str:
        name = m.group(1)
        if name not in GENERATORS:
            raise KeyError(f"no generator for the block named {name!r}")
        return (f"<!-- BEGIN GENERATED: {name} -->\n{GENERATORS[name]()}\n"
                f"<!-- END GENERATED: {name} -->")
    return re.sub(r"<!-- BEGIN GENERATED: (.+?) -->.*?<!-- END GENERATED: \1 -->", _sub, text,
                  flags=re.S)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    old = DOC.read_text()
    new = render(old)
    if args.check:
        if old != new:
            print("docs/MAMMARY_STATUS.md is out of date with the code; run "
                  "tools/mammary_record.py")
            return 1
        return 0
    DOC.write_text(new)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
