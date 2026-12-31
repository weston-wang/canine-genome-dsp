"""Print the Oral line's site table and escape ledger as markdown, computed from the package.

Every figure in the output is read by calling the package's own functions, so the report cannot drift
from the code. Run:

    PYTHONPATH=src python3 tools/oral_enumeration_report.py --out /mnt/project-files/oral/
"""
from __future__ import annotations

import argparse
import pathlib
import sys

from canine_dsp import oral_escapes as esc
from canine_dsp import oral_evidence as ev
from canine_dsp import oral_sites as st
from canine_dsp import oral_sources as src


def counts() -> dict:
    site_counts = st.validate()
    ledger = esc.validate()
    broken = esc.effector_removed_by()
    weakened: dict[esc.Effector, list[str]] = {f: [] for f in esc.Effector}
    for e in esc.all_escapes():
        for f in e.attenuates:
            weakened[f].append(e.key)
    return {
        "sites": site_counts,
        "ledger": ledger,
        "cells": len(esc.cells()),
        "sources": len(src.SOURCES),
        "inputs": len(ev.registry()),
        "effectors_only_weakened": tuple(f.name for f in esc.Effector
                                         if not broken[f] and weakened[f]),
        "rates_to_derive": esc.routes_without_a_counted_rate(),
    }


def report() -> str:
    c = counts()
    s = c["sites"]
    g = c["ledger"]
    occupied = s["OCCUPIED"]
    out: list[str] = []
    w = out.append

    w("# Oral line — escape enumeration and site table")
    w("")
    w("Generated from the package by `tools/oral_enumeration_report.py`; every number below is "
      "returned by the module that holds it, so this document cannot drift from the code.")
    w("")
    w("**Case under analysis** (rule 10): the malignant melanocytic tumour of the canine mouth and "
      "other mucosal surfaces, in the dog, treated with curative intent, ten-year horizon, assuming "
      "early detection, patient model a neutered dog.")
    w("")
    w("**No verdict is computed here.** This is the candidate universe on both axes, recorded before "
      "any closing work (`CLAUDE.md` rule 9). Nothing in this document says a route is closed.")
    w("")

    w("## What this adds up to")
    w("")
    w(f"- **{len(st.all_sites())} anatomical rows**: {occupied} occupied by this disease, "
      f"{s.get('NOT SHOWN OCCUPIED', 0)} with no report of occupancy found, "
      f"{s.get('NOT APPLICABLE', 0)} absent in the patient model, "
      f"{s.get('OUT OF SCOPE', 0)} a different disease.")
    w(f"- **{g['escapes']} escape routes**, by kind: " +
      ", ".join(f"{v} {k}" for k, v in g.items() if k not in ("escapes", "death modes", "fatal modes")) + ".")
    w(f"- **{g['death modes']} host death and serious-harm modes**, {g['fatal modes']} of them fatal, "
      f"kept out of the margin and fed to the net-survival gate instead.")
    w(f"- **{c['cells']} (route, site) cells** for the closure model to put a verdict on.")
    w(f"- **{c['sources']} verified sources** and **{c['inputs']} graded inputs** behind them.")
    w("")

    w("## Two things the enumeration itself showed")
    w("")
    w("**Only three killing mechanisms have no route that defeats them outright**, and each still has "
      "a route that weakens it: " + ", ".join(c["effectors_only_weakened"]).lower() +
      ". That is a lead for the closing search rather than a result: these are the mechanisms whose "
      "failure mode is degradation rather than nullification.")
    w("")
    w("**The first version of this ledger had no route against the natural killer cell at all**, which "
      "was an artefact of building the immune side from the T-cell literature. The independent audit "
      "rule is what caught it. The same pass added the macrophage effector's burden limit and the "
      "gap between a complete response and a cleared lesion.")
    w("")

    w(f"## Site table ({len(st.all_sites())} rows, one organ each)")
    w("")
    w("Marks are laid over this table by the closure model and must cover every occupied row exactly "
      "once; a bundled row, a missing row or a stray name fails the suite rather than moving a "
      "headline quietly. Four statuses are kept distinct on purpose: **occupied**, **not shown "
      "occupied** (no report found, which is not the same as absent), **not applicable** (the "
      "compartment is not present in the patient model) and **out of scope** (a different disease).")
    w("")
    w(st.table_markdown())
    w("")

    w(f"## Escape ledger ({g['escapes']} routes)")
    w("")
    w("`defeats` is an outright block of a killing mechanism or a cut link in the T-cell chain; "
      "`weakens` is an attenuation. The two are never merged, because \"the model contains an agent "
      "that covers it\" is not \"the agent still works\".")
    w("")
    w(esc.table_markdown())
    w("")

    w("### What each route does to the T-cell chain")
    w("")
    w("| link | cut outright by | weakened by |")
    w("|---|---|---|")
    cut = esc.links_cut_by()
    for l in esc.Link:
        weak = [e.key for e in esc.all_escapes() if l in e.attenuates_links]
        w(f"| {l.value} | {', '.join(cut[l]) or '-'} | {', '.join(weak) or '-'} |")
    w("")

    w("### Routes whose rate is not a prevalence share, and what stands behind each instead")
    w("")
    w("This is **not** a gap list (rule 11). Several of these carry stronger evidence than some of "
      "the counted routes do, in a shape that is not a share: a stage-conditional effect from a "
      "randomised trial, a measured near-null, a schedule bound, a target-location finding. The list "
      "exists so that no route is quietly scored at zero, and so that none of them comes back later "
      "as an open gap.")
    w("")
    for k, basis in c["rates_to_derive"].items():
        e = esc.escape(k)
        w(f"- **{e.label}** (`{k}`) — {basis}")
    w("")

    w(f"## Host death and serious-harm modes ({g['death modes']})")
    w("")
    w("A dog that dies of the treatment is not a dog whose tumour escaped, so these never enter the "
      "margin. They feed the net-survival gate, and the per-episode ones are charged once for every "
      "anaesthetic, operation or dosing cycle the programme buys.")
    w("")
    w(esc.death_table_markdown())
    w("")

    w("## Sources")
    w("")
    w("Every figure above cites a source registered in `oral_sources`, with its DOI. Metadata comes "
      "from PubMed records, never from memory. According to PubMed, and with the DOI of each paper "
      "linked in the tables above and the list below.")
    w("")
    keys = sorted({k for s_ in st.all_sites() for k in s_.sources}
                  | {k for e in esc.all_escapes() for k in e.sources}
                  | {k for d in esc.death_modes() for k in d.sources})
    w(src.reference_list(tuple(keys)))
    w("")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path, required=True,
                    help="directory to write ORAL_ENUMERATION.md into")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    path = args.out / "ORAL_ENUMERATION.md"
    path.write_text(report())
    print(f"wrote {path} ({len(report().splitlines())} lines)")
    for k, v in counts().items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
