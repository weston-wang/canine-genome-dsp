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


def catalogue_table() -> str:
    from canine_dsp import mammary_catalogue as cat
    out = [cat.table(), "", "Counted by the code, not by hand: "
           + ", ".join(f"{v} {k}" for k, v in cat.counts().items()) + ".", "", cat.agent_table()]
    return "\n".join(out)


def effector_table() -> str:
    from canine_dsp import mammary_escapes as es
    a = es.effector_audit()
    out = [es.effector_table(), ""]
    out.append(f"{a['effectors']} ways of killing a tumour cell; "
               f"{a['with at least one route against them']} have at least one enumerated escape "
               f"against them. Nothing enumerated defeats: "
               f"{', '.join(a['with nothing against them']) or 'none'}. Covered only by general "
               f"routes, with no escape specific to the mechanism enumerated: "
               f"{', '.join(a['covered only by general routes'])}.")
    return "\n".join(out)


def stage_asymmetry_table() -> str:
    from canine_dsp import mammary_closure as cl
    from canine_dsp import mammary_net_survival as ns
    return ns.table() + "\n\n" + cl.break_even_table()


def verdict_table() -> str:
    from canine_dsp import mammary_closure as cl
    c = cl.conjunction(n=1500)
    out = ["| what | result |", "|---|---|"]
    out.append(f"| programme scored | {_cell(c['programme'])} |")
    out.append(f"| route-by-site cells | {c['route-by-site cells']} |")
    for state, k in sorted(c["by state"].items(), key=lambda kv: -kv[1]):
        out.append(f"| cells {_cell(state.lower())} | {k} |")
    out.append(f"| sites open on every reading | {_cell(', '.join(c['sites open on every reading']))} |")
    out.append(f"| toxicity budget | {c['toxicity gate']['worst load']:.2f} of 0.33 on the "
               f"{_cell(c['toxicity gate']['binding organ'])}, passes: "
               f"{c['toxicity gate']['passes']} |")
    worst = min(v['worst net'] for v in c['net survival by stage'].values())
    out.append(f"| net survival against surgery alone | ahead at every checkpoint in every "
               f"stratum; the smallest margin is {worst:+.4f} |")
    out.append(f"| kill the arithmetic needs | {c['kill needed']:.2f} times the growth rate, "
               f"sustained |")
    out.append(f"| kill the catalogue delivers | {c['kill delivered']:.2f} |")
    out.append(f"| shortfall | {c['shortfall']:.2f} |")
    out.append("")
    out.append("What is open, with the code path that would change it:")
    out.append("")
    out.append("| what | state | why | which code path would change |")
    out.append("|---|---|---|---|")
    for row in cl.what_is_missing():
        out.append(f"| {_cell(row['what'])} | {row['state']} | {_cell(row['because'])} | "
                   f"{_cell(row['which code path would change'])} |")
    return "\n".join(out)


GENERATORS = {
    "catalogue": catalogue_table,
    "effectors": effector_table,
    "stage asymmetry": stage_asymmetry_table,
    "verdict": verdict_table,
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
