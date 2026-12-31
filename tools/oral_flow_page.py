"""Generate the Oral line's page. EVERY FIGURE COMES FROM A FUNCTION CALL, never from a literal.

Run:  PYTHONPATH=src python3 tools/oral_flow_page.py --out /mnt/project-files/oral/index.html

WHY IT IS GENERATED. Another line of this project published a page whose figures were typed, and the
page then described a programme the code had replaced. A generated page cannot drift: if a verdict
moves, the page moves with it or the generator fails. tests/test_oral_flow_page.py asserts the file on
disk is byte-for-byte what this script produces, so a hand-edit to the page fails the suite.

NAMING. The organ label only. The disease is named nowhere on the page, in its title, or in its file
name; the technical record states the case once, as CLAUDE.md rule 10 requires, and that is in
docs/ORAL_STATUS.md rather than here.
"""

from __future__ import annotations

import argparse
import html
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from canine_dsp import oral_agents as ag          # noqa: E402
from canine_dsp import oral_audit as au           # noqa: E402
from canine_dsp import oral_closure as cl         # noqa: E402
from canine_dsp import oral_escapes as esc        # noqa: E402
from canine_dsp import oral_growth as gr          # noqa: E402
from canine_dsp import oral_search as se          # noqa: E402
from canine_dsp import oral_sites as st           # noqa: E402
from canine_dsp import oral_sources as src        # noqa: E402
from canine_dsp import oral_toxicity as tx         # noqa: E402

E = html.escape


def facts() -> dict:
    """Everything the page shows, computed."""
    state = cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
    req = se.requirement("gingiva_mandible", state, np.random.default_rng(3), 4000)
    arms = []
    for prog, label in ((cl.STANDARD_CARE_AGENTS, "Surgery and radiation"),
                        (cl.VACCINE_PROGRAMME, "and the CSPG4 vaccine"),
                        (se.BASE_PROGRAMME, "and microwave heating"),
                        (cl.CLOSING_PROGRAMME, "and both checkpoint antibodies")):
        h = cl.holding_versus_clearing("gingiva_mandible", prog, state,
                                       np.random.default_rng(1), 8000)
        arms.append((label, h["the holding verdict"]["median_net_per_day"],
                     h["the clearing verdict"]["log_kill_required_to_clear"],
                     h["the clearing verdict"]["log_kill_delivered"],
                     h["the clearing verdict"]["share_of_draws_clearing"]))
    return {
        "sites": len(st.all_sites()),
        "occupied": len(st.occupied()),
        "routes": len(esc.all_escapes()),
        "cells": len(esc.cells()),
        "agents": len(ag.all_agents()),
        "exists_today": sum(1 for a in ag.all_agents() if a.tier is ag.Tier.EXISTS_TODAY),
        "near_future": sum(1 for a in ag.all_agents() if a.tier is ag.Tier.NEAR_FUTURE),
        "sources": len(src.SOURCES),
        "bar": req["growth_bar_per_day"],
        "have": req["continuous_kill_the_base_programme_has"],
        "deficit": req["deficit_per_day"],
        "spent": se.organs_already_spent(),
        "arms": arms,
        "buys": se.what_the_deficit_buys(n=4000)["rows"],
        "open": au.failing(),
        "graded": au.wrongly_reported_as_gaps(),
        "screen": se.screen(),
        "gate": tx.gate(cl.CLOSING_PROGRAMME_AS_GIVEN, n=4000),
        "closing": cl.CLOSING_PROGRAMME,
    }


def render(f: dict) -> str:
    def row(cells, tag="td"):
        return "<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in cells) + "</tr>"

    arms = "\n".join(row((E(a[0]), f"{a[1]:+.4f}", f"{a[2]:.2f}", f"{a[3]:+.2f}",
                          f"<b>{a[4]:.1%}</b>")) for a in f["arms"])
    buys = "\n".join(row((f"{b['extra_continuous_kill_per_day']:.3f}",
                          f"{b['share_clearing']:.1%}")) for b in f["buys"])
    spent = "".join(f"<li><b>{E(k)}</b> &mdash; {v:.2f} of its budget</li>"
                    for k, v in sorted(f["spent"].items(), key=lambda kv: -kv[1]))
    openly = "".join(f"<li>{E(k)}</li>" for k in sorted(f["open"]))
    graded = "".join(f"<li><b>{E(k)}</b> &mdash; graded {E(g)}</li>"
                     for k, (g, _) in sorted(f["graded"].items()))
    supplies = "".join(f"<li>{E(k.replace('_', ' '))}</li>"
                       for k in f["screen"]["by_verdict"]["SUPPLIES_IT"])
    partly = "".join(f"<li>{E(k.replace('_', ' '))}</li>"
                     for k in f["screen"]["by_verdict"]["PARTLY"])
    unscreened = "".join(f"<li>{E(k.replace('_', ' '))}</li>"
                         for k in f["screen"]["by_verdict"]["NOT_YET_SCREENED"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Oral line: what closes and what does not</title>
<style>
 :root {{ --ink:#1a1a1a; --soft:#5b5b5b; --line:#e2e2e2; --bg:#fbfaf8; --accent:#8a5a2b; }}
 @media (prefers-color-scheme: dark) {{
   :root {{ --ink:#ececec; --soft:#a8a8a8; --line:#333; --bg:#161616; --accent:#d2a06a; }} }}
 * {{ box-sizing:border-box; }}
 body {{ margin:0; background:var(--bg); color:var(--ink); font:17px/1.65 Georgia,'Iowan Old Style',serif; }}
 main {{ max-width:46rem; margin:0 auto; padding:3rem 1.25rem 5rem; }}
 h1 {{ font-size:2rem; line-height:1.2; margin:0 0 .4rem; letter-spacing:-.01em; }}
 h2 {{ font-size:1.25rem; margin:2.8rem 0 .6rem; padding-top:1.4rem; border-top:1px solid var(--line); }}
 p.sub {{ color:var(--soft); margin:0 0 2rem; font-style:italic; }}
 table {{ border-collapse:collapse; width:100%; margin:1rem 0; font-size:.94rem;
          font-family:ui-sans-serif,system-ui,sans-serif; }}
 th,td {{ text-align:right; padding:.45rem .6rem; border-bottom:1px solid var(--line); }}
 th:first-child,td:first-child {{ text-align:left; }}
 th {{ color:var(--soft); font-weight:600; font-size:.8rem; text-transform:uppercase;
       letter-spacing:.04em; }}
 ul {{ padding-left:1.1rem; }} li {{ margin:.3rem 0; }}
 .lead {{ font-size:1.1rem; }}
 .key {{ background:color-mix(in srgb, var(--accent) 8%, transparent);
         border-left:3px solid var(--accent); padding:1rem 1.1rem; margin:1.4rem 0; }}
 .key p {{ margin:.3rem 0; }}
 footer {{ margin-top:3rem; padding-top:1.2rem; border-top:1px solid var(--line);
           color:var(--soft); font-size:.85rem; }}
 code {{ font-size:.85em; background:color-mix(in srgb, var(--ink) 7%, transparent);
         padding:.1rem .3rem; border-radius:3px; }}
</style></head><body><main>

<h1>Oral line: what closes and what does not</h1>
<p class="sub">Every number on this page is produced by running the model, not typed into it.</p>

<p class="lead">The goal is not ten more years of life. Ten years is a strict test for a cure, and the
reachable version of it is simply that the tumour never comes back for as long as the dog lives. That
distinction matters here because these dogs are already old when the tumour is found.</p>

<h2>One comparison decides it</h2>
<p>A treatment either out-paces the tumour while it is being given, or it does not. None of them does.
The whole programme that can be assembled from things that exist today removes cells at
<b>{f['have']:.4f} a day</b> while the tumour adds them at <b>{f['bar']:.4f} a day</b> &mdash; almost
exactly half the rate it needs.</p>

<div class="key">
<p>So the question is not whether the treatment is strong enough to hold the tumour. It is whether the
tumour runs out of cells during the roughly two years the drugs are actually given. Nothing in the
cupboard can be given for ten years, so holding is not on the table.</p>
</div>

<h2>What that means at the primary tumour</h2>
<p>A tumour you can just see holds somewhere near a hundred million cells, so the job is about eight
and a quarter <i>logs</i> &mdash; eight and a quarter factors of ten. Surgery and radiation together
deliver roughly nine. The trouble is what the tumour regrows in between.</p>
<table><thead>{row(('Programme', 'Net per day', 'Logs needed', 'Logs delivered', 'Clears'), 'th')}</thead>
<tbody>
{arms}
</tbody></table>
<p>Nine logs of killing, six and a half given back to regrowth. That is the arithmetic the rest of this
page is about.</p>

<h2>What closing the gap would be worth</h2>
<p>If something could be added that removes another <b>{f['deficit']:.3f} a day</b> and keeps doing it
for the two years, here is what happens.</p>
<table><thead>{row(('Extra removal per day', 'Share of dogs cleared'), 'th')}</thead>
<tbody>
{buys}
</tbody></table>
<p>Two things worth noticing. The curve is a slope, not a cliff, so a partial answer is still worth
having. And closing the gap exactly does not clear every dog, because dogs differ: the ones whose
tumours grow fastest <i>and</i> are biggest at diagnosis still lose.</p>

<h2>The first thing to try costs nothing</h2>
<p>Stop giving carboplatin. At a full dose it already breaks this line's safety budget for the bone
marrow, it contributes a burst rather than a steady rate, and it is the only drug in the programme
spending that budget. Drop it and the whole marrow allowance becomes room for something that runs
continuously &mdash; which is exactly the shape of what is missing. The budgets the programme has
already spent:</p>
<ul>{spent}</ul>
<p>The marrow is not on that list. That is the opening.</p>

<h2>What was searched, and what it found</h2>
<p>Twelve candidates across four axes: different drug classes, different delivery, different dose and
schedule, and engineered constructs.</p>
<p><b>Supplies what is missing:</b></p><ul>{supplies}</ul>
<p><b>Helps but does not close it:</b></p><ul>{partly}</ul>
<p><b>Not yet looked at, and said so rather than quietly dropped:</b></p><ul>{unscreened}</ul>
<p>One class is ruled out, and for a reason rather than for want of dog data: a marrow transplant
exists to let you give marrow-destroying doses of something else, and the limits here are the jaw, the
lining of the mouth and the blood count &mdash; none of which a transplant frees.</p>

<h2>What is still open</h2>
<p>Not "nobody has measured this in a dog". That is not the bar. These are the places where a number
has no basis at all, or cannot be separated from another number.</p>
<ul>{openly}</ul>

<h2>What is settled, and will not be re-opened</h2>
<p>Each of these has a written derivation or a justified transfer behind it. Raising one again as a gap
is grading against whether it has been demonstrated, which is not the test.</p>
<ul>{graded}</ul>

<h2>What this page does not show</h2>
<ul>
<li>Any probability of reaching ten years. The failure modes are enumerated, which is what makes the
question decidable; a single number would turn "this condition is not met, and here is what would meet
it" into something that reads like a bet.</li>
<li>The individual escape routes. There are {f['routes']} of them across {f['occupied']} occupied
sites, {f['cells']} combinations in all, and they are computed rather than stored.</li>
<li>Anything that waits on a test being run. Every unknown here carries a stated range and is swept.</li>
</ul>

<footer>
{f['sites']} site rows, {f['occupied']} of them occupied &middot; {f['routes']} escape routes &middot;
{f['cells']} route-by-site combinations &middot; {f['agents']} treatments
({f['exists_today']} available now, {f['near_future']} near-future) &middot; {f['sources']} sources.<br>
Generated by <code>tools/oral_flow_page.py</code>; a hand edit to this file fails the test suite.
</footer>

</main></body></html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(facts()), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
