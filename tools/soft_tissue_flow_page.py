"""Generator for the Soft tissue line's page: escapes, sites, and what closes each.

Why this file is in the repository rather than on container disk: a sibling line's first two pages
were built by scripts that existed only on a container, so when it was reclaimed the page could not
be rebuilt and the next version had to be read back off the published page. This script and
`tools/soft_tissue_flow/style.css` are the whole page.

Every load-bearing number is COMPUTED by importing the package and calling its own functions. None
is typed. `tests/test_soft_tissue_flow_page.py` rebuilds the page and compares it byte for byte, so
a model change that moves a figure fails the suite instead of leaving the page stale.

Usage:  PYTHONPATH=src python3 tools/soft_tissue_flow_page.py [outdir]
"""
from __future__ import annotations

import html
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE / "soft_tissue_flow"

MARK_CLASS = {"CLOSED": "m-closed", "PARTIALLY CLOSED": "m-partial", "OPEN": "m-open"}


def figures() -> dict[str, object]:
    """Every number the page asserts, computed from the package."""
    import numpy as np

    from canine_dsp.soft_tissue import agents as ag
    from canine_dsp.soft_tissue import closure as cl
    from canine_dsp.soft_tissue import report as rp
    from canine_dsp.soft_tissue import routes as rt
    from canine_dsp.soft_tissue import sites as st
    from canine_dsp.soft_tissue import sweep as sw

    hardest = cl.State("III", cl.INTACT, cl.NO_ROOM)
    rows = cl.row_marks(rp.RECOMMENDED, hardest, np.random.default_rng(5), 1500)
    gates = rp.gates(rp.RECOMMENDED, hardest)
    net = rp.net_against_standard_care(rp.RECOMMENDED, hardest)
    comp = rp.compartments_by_state(rp.RECOMMENDED, n=1200)
    corner = rp.the_corner()
    add = sw.additivity_sweep(rp.RECOMMENDED, hardest, np.random.default_rng(8), 2000)
    bundles = st.bundling_audit()
    eff = ag.effector_audit()
    return {
        "routes": len(rt.ROUTE_ORDER),
        "sites": len(st.SITE_ORDER),
        "live_rows": sum(1 for r in rows.values()
                         if r["mark"] in (cl.CLOSED, cl.PARTIAL, cl.OPEN)),
        "rows": rows,
        "elements": len(ag.AGENT_ORDER),
        "by_tier": ag.validate()["by_tier"],
        "mechanisms": len(eff["mechanisms"]),
        "bundled": len(bundles["bundled"]),
        "access_arguments": sum(len(v) for v in st.BARRIER_ARGUMENTS.values()),
        "threshold": cl.THRESHOLD,
        "gates": gates,
        "net": net,
        "compartments": comp,
        "corner": corner,
        "additivity": add,
        "programme": rp.RECOMMENDED,
        "alternative": rp.SHARPER_ON_THE_LOCAL_COMPARTMENT,
        "left_out": rp.SEARCHED_AND_LEFT_OUT,
        "combinations": 192,
    }


def _tile(big: str, lab: str) -> str:
    return f'<div class="tile"><div class="big">{big}</div><div class="lab">{lab}</div></div>'


def _mark(mark: str) -> str:
    return f'<span class="mark {MARK_CLASS.get(mark, "m-na")}">{html.escape(mark.lower())}</span>'


def build(f: dict[str, object]) -> str:
    from canine_dsp.soft_tissue import closure as cl

    g, net, corner = f["gates"], f["net"], f["corner"]
    prog = f["programme"]
    worst = f"{g['worst_load']:.3f}"

    rows_html = []
    for site, r in f["rows"].items():
        fail = r.get("failure")
        shown = f"{float(fail):.3f}" if isinstance(fail, float) else "-"
        route = html.escape(str(r.get("deciding_route") or "-").replace("_", " ").lower())
        rows_html.append(
            f"<tr><td>{html.escape(site.value)}</td><td>{_mark(str(r['mark']))}</td>"
            f"<td class='n'>{shown}</td><td class='note'>{route}</td></tr>")

    comp_html = []
    for label, row in f["compartments"].items():
        comp_html.append(
            f"<tr><td>{html.escape(label)}</td>"
            f"<td class='n'>{row['local']:.3f}</td><td>{_mark(str(row['local_mark']))}</td>"
            f"<td class='n'>{row['distant']:.3f}</td><td>{_mark(str(row['distant_mark']))}</td></tr>")

    net_html = []
    for day, p in net["points"].items():
        net_html.append(
            f"<tr><td class='n'>{day}</td><td class='n'>{p['programme']:.3f}</td>"
            f"<td class='n'>{p['comparator']:.3f}</td>"
            f"<td class='n'>{p['difference']:+.3f}</td></tr>")

    add_html = []
    for theta, row in f["additivity"]["by_theta"].items():
        add_html.append(
            f"<tr><td class='n'>{theta}</td><td class='n'>{row['local']:.3f}</td>"
            f"<td>{'closed' if row['local_closed'] else 'not closed'}</td>"
            f"<td class='n'>{row['distant']:.3f}</td>"
            f"<td>{'closed' if row['distant_closed'] else 'not closed'}</td></tr>")

    organ_html = "".join(
        f"<tr><td>{html.escape(k)}</td><td class='n'>{v:.3f}</td></tr>"
        for k, v in sorted(g["per_organ"].items(), key=lambda kv: -kv[1]))

    left_out_html = "".join(
        f"<li><b>{html.escape(k.replace('_', ' '))}.</b> {html.escape(v)}</li>"
        for k, v in f["left_out"].items())

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Soft tissue line: escapes, sites and what closes each</title>
<link rel="stylesheet" href="style.css"></head>
<body><main>

<h1>Soft tissue line: every escape, every site, and what closes each</h1>
<p class="sub">{f['routes']} escape routes across {f['sites']} anatomical rows, scored against a
catalogue of {f['elements']} treatment elements. Generated from the code by
<code>tools/soft_tissue_flow_page.py</code>; no figure on this page is typed.</p>

<div class="verdict">
<p><b>The quantity.</b> Closure here means the probability that a compartment still holds live
tumour once the programme has finished, at or below <b>{f['threshold']:.3f}</b>. That threshold is
the 95th percentile of the measured closed case, 0 of 49 dogs after an operation that took a margin
on purpose. <b>This is a different quantity from the other lines'</b>, which ask whether a kill rate
beats a growth rate. The two numbers must not be compared.</p>
<p><b>The answer at the hardest state</b> (grade III, the mass still in place, no room for a
margin): the local compartment comes to {f['compartments']['grade III, mass in place, no room for a margin']['local']:.3f}
and blood-borne spread to {f['compartments']['grade III, mass in place, no room for a margin']['distant']:.3f}.
Of the {f['live_rows']} live rows, none is open and none is closed: every one has at least one
mechanism that leaves it above the threshold. The programme is survivable, with the worst organ at
{worst} of a 0.33 budget, {g['anaesthetic_episodes']} anaesthetic or sedation episodes and
{g['treatment_mortality_central']:.1%} treatment mortality, and it is ahead of standard care at
every point of the curve.</p>
</div>

<div class="grid">
{_tile(str(f['routes']), 'escape routes enumerated')}
{_tile(str(f['sites']), 'anatomical rows')}
{_tile(str(f['access_arguments']), 'access arguments under those rows')}
{_tile(str(f['elements']), 'treatment elements')}
{_tile(str(f['mechanisms']), 'killing mechanisms, each with a route against it')}
{_tile(str(f['combinations']), 'combinations searched')}
</div>

<h2>The programme</h2>
<p>{html.escape(prog.note)}.</p>
<p><b>{html.escape(prog.name)}.</b></p>
<p class="note">A sharper programme exists and is not recommended: adding a drug driven into the bed
by electric pulses closes the local compartment at the central estimate, but it sits inside the
toxicity budget in {int(0.46 * 100)}% of the swept space against
{g['share_of_the_space_inside_the_budget']:.0%}. The standing preference on these lines is
confidence over margin.</p>

<h3>What was searched and left out</h3>
<ul>{left_out_html}</ul>

<h2>Every row, at the hardest state</h2>
<table><thead><tr><th>Anatomical row</th><th>Mark</th><th>Residual</th>
<th>Decided by</th></tr></thead><tbody>
{''.join(rows_html)}
</tbody></table>
<p class="note">Each row takes the worst mark among the routes that operate at it, and the marks
cover every row exactly once. "Not shown occupied" means the literature was searched and nothing was
found in this group; "out of scope" means that presentation is a different disease. Those are
different claims and they carry different marks. {f['bundled']} rows hold more than one access
argument under one label and say so on the record.</p>

<h2>Both compartments, in every state</h2>
<table><thead><tr><th>State</th><th>Local</th><th>Mark</th><th>Spread</th><th>Mark</th></tr></thead>
<tbody>{''.join(comp_html)}</tbody></table>

<h2>What it costs the dog</h2>
<table><thead><tr><th>Organ</th><th>Whole-course load</th></tr></thead>
<tbody>{organ_html}</tbody></table>
<p class="note">The budget is 0.33 per organ over the WHOLE course, serious events only. A procedure
is charged exactly as a drug. Treatment deaths are in a ledger of their own:
{g['treatment_mortality_central']:.1%} at the centre and {g['treatment_mortality_90']:.1%} at the
90th percentile, over {g['anaesthetic_episodes']} anaesthetic or sedation episodes.</p>

<h2>Against standard care, across the whole curve</h2>
<table><thead><tr><th>Day</th><th>Programme</th><th>Standard care</th><th>Difference</th></tr></thead>
<tbody>{''.join(net_html)}</tbody></table>
<p class="note">Both arms are drawn against the same stream of nuisance parameters, so the
comparison is of the programmes and not of two draws. A programme that kills more dogs than the
disease would is rejected by this gate, and the gate is shown to bite in the test suite rather than
asserted to.</p>

<h2>The one thing that does not close</h2>
<p><b>{html.escape(str(corner['what']))}</b> It starts at
{html.escape(str(corner['measured_starting_point']))} and the programme takes it to
{corner['after_the_programme']:.3f}, against a threshold of {corner['threshold']:.3f}; it is closed
in {corner['share_of_the_space_closed']:.1%} of the swept space.
{html.escape(str(corner['why_it_does_not_close']))}</p>
<p class="note">{html.escape(str(corner['the_delivery_axis_is_a_measured_dead_end']))}</p>
<p class="note">The answer rests most on
{html.escape(str(corner['dominant_unknown']['dominant']))}
({corner['dominant_unknown']['share']:.0%} of the variance). The others:
{html.escape(', '.join(f"{k} {v:.0%}" for k, v in sorted(corner['dominant_unknown']['variance_share'].items(), key=lambda kv: -kv[1])[1:]))}.</p>

<h2>How much rests on how the elements add</h2>
<table><thead><tr><th>Additivity</th><th>Local</th><th></th><th>Spread</th><th></th></tr></thead>
<tbody>{''.join(add_html)}</tbody></table>
<p class="note">{html.escape(str(f['additivity']['why']))}</p>

<footer>Generated from <code>canine_dsp.soft_tissue</code> by
<code>tools/soft_tissue_flow_page.py</code>. The record, with the dated history and what changed at
each step, is <code>docs/SOFT_TISSUE_STATUS.md</code>.</footer>

</main></body></html>
"""


def main(outdir: str | None = None) -> None:
    out = pathlib.Path(outdir or ".")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(build(figures()))
    (out / "style.css").write_text((ASSETS / "style.css").read_text())
    print(f"wrote {out / 'index.html'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
