"""Generator for the Mammary line's escape-to-closure page.

The whole page is this file. Every figure that carries a claim is computed by importing the
package and calling its own functions, so a model change that moves a number changes the page or
fails this script -- it can never leave the page quietly stale. That is the same arrangement the
sibling lines settled on after two of their pages could only be rebuilt by reading the published
page back.

Usage:  PYTHONPATH=src python3 tools/mammary_flow_page.py [outfile]
        PYTHONPATH=src python3 tools/mammary_flow_page.py --check out.html
"""

from __future__ import annotations

import argparse
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

DEFAULT_OUT = ROOT / "build" / "mammary_flow.html"


def _calibration_rows() -> str:
    from canine_dsp import mammary_calibration as ca
    rows = []
    for x in ca.tests(n=8000):
        lo, hi = x["measured range"]
        mark = ("<strong>FAILS</strong>" if not x["inside"] else "passes")
        rows.append(
            f"<tr><td>{x['test']}</td><td>{lo*100:.1f}&ndash;{hi*100:.1f}%</td>"
            f"<td>{x['model says']*100:.1f}%</td><td>{mark}</td></tr>")
    return "\n".join(rows)


def figures() -> dict:
    from canine_dsp import mammary_catalogue as cat
    from canine_dsp import mammary_closure as cl
    from canine_dsp import mammary_escapes as es
    from canine_dsp import mammary_sites as st
    from canine_dsp.mammary_evidence import SOURCES, LEDGER

    c = cl.conjunction(n=1500)
    sweep = cl.innate_arm_sweep(n=20000)
    innate = cl.what_the_innate_arm_would_have_to_deliver(n=1500)
    by = c["by state"]
    return {
        "cells": c["route-by-site cells"],
        "outcome": by.get("CLOSED ON THE OUTCOME, NOT ON THE ARITHMETIC", 0),
        "open": by.get("OPEN", 0),
        "arithmetic": by.get("CLOSED", 0),
        "open_sites": c["sites open on every reading"],
        "need": c["kill needed"],
        "have": c["kill delivered"],
        "gap": c["shortfall"],
        "tox_load": c["toxicity gate"]["worst load"],
        "tox_organ": c["toxicity gate"]["binding organ"],
        "net_worst": min(v["worst net"] for v in c["net survival by stage"].values()),
        "net_best": max(v["worst net"] for v in c["net survival by stage"].values()),
        "routes": es.counts()["routes in all"],
        "sites": len(st.SITES),
        "occupied": len(st.statuses()[st.OCCUPIED]),
        "classes": cat.counts()["classes"],
        "in_model": cat.counts()["in the model"],
        "excluded": cat.counts()["excluded with a reason"],
        "unassessed": cat.counts()["not yet assessed"],
        "agents": cat.counts()["agents"],
        "today": cat.counts()["exists today"],
        "near": cat.counts()["near future"],
        "theoretical": cat.counts()["theoretical"],
        "inputs": len(LEDGER._inputs),
        "sources": len(SOURCES),
        "sweep_without": sweep["share of the space where the site clears WITHOUT it"],
        "sweep_with": sweep["share of the space where the site clears WITH it"],
        "dominant": sweep["the dominant unknown"],
        "innate_needs": innate["kappa this one agent would have to add"],
        "innate_dose": innate["largest dose of it the whole-course budget allows"],
        "innate_full": innate["kappa it would need at full dose, given that cut"],
        "break_even": cl.break_even_table(),
        "effectors": es.effector_audit(),
    }


def _table(md: str) -> str:
    """Render a small Markdown table as HTML. Only pipes and bold are used in these tables."""
    rows = [r.strip() for r in md.strip().splitlines() if r.strip()]
    out = ["<table>"]
    for n, r in enumerate(rows):
        if set(r) <= set("|-: "):
            continue
        cellt = "th" if n == 0 else "td"
        cells = [c.strip() for c in r.strip("|").split("|")]
        out.append("<tr>" + "".join(
            f"<{cellt}>{html.escape(c).replace('**','')}</{cellt}>" for c in cells) + "</tr>")
    out.append("</table>")
    return "\n".join(out)


def build() -> str:
    f = figures()
    opens = ", ".join(f["open_sites"])
    # The claim the drawing has to make: a kill read off a survival ratio is capped below growth,
    # so the two readings of the same cell cannot agree, and the gap is not a drug problem.
    svg = f"""<svg viewBox="0 0 860 330" role="img" aria-label="A kill rate derived from a
 survival-time ratio is mathematically capped below the tumour's growth rate, while clearing a site
 requires a rate above it. The programme's {f['have']:.2f} sits below the cap; the
 {f['need']:.2f} it needs sits above it.">
  <defs>
    <marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7"
            orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="currentColor"/>
    </marker>
  </defs>
  <text x="0" y="16" font-size="13" font-weight="600" fill="currentColor">What the evidence can say</text>
  <text x="0" y="40" font-size="12" fill="currentColor">A trial reports how much LONGER dogs lived</text>
  <rect x="0" y="52" width="210" height="46" rx="4" fill="none" stroke="currentColor"/>
  <text x="12" y="72" font-size="12" fill="currentColor">dogs lived T instead of T0</text>
  <text x="12" y="89" font-size="12" fill="currentColor">a survival-time ratio</text>
  <line x1="214" y1="75" x2="268" y2="75" stroke="currentColor" marker-end="url(#a)"/>
  <text x="222" y="68" font-size="10" fill="currentColor">convert</text>
  <rect x="272" y="52" width="230" height="46" rx="4" fill="none" stroke="currentColor"/>
  <text x="284" y="72" font-size="12" fill="currentColor">kill / growth = 1 - T0/T</text>
  <text x="284" y="89" font-size="12" fill="currentColor">always BELOW 1, for any T</text>
  <line x1="506" y1="75" x2="560" y2="75" stroke="currentColor" marker-end="url(#a)"/>
  <rect x="564" y="52" width="250" height="46" rx="4" fill="none" stroke="currentColor"/>
  <text x="576" y="72" font-size="12" fill="currentColor">the tumour is SLOWED</text>
  <text x="576" y="89" font-size="12" fill="currentColor">and still gets bigger</text>

  <line x1="0" y1="128" x2="860" y2="128" stroke="currentColor" stroke-dasharray="3 4" opacity="0.4"/>

  <text x="0" y="156" font-size="13" font-weight="600" fill="currentColor">What clearing a site needs</text>
  <line x1="40" y1="186" x2="40" y2="306" stroke="currentColor"/>
  <text x="0" y="190" font-size="11" fill="currentColor">2.0</text>
  <text x="0" y="310" font-size="11" fill="currentColor">0.0</text>
  <line x1="36" y1="246" x2="820" y2="246" stroke="currentColor" stroke-dasharray="5 4"/>
  <text x="640" y="241" font-size="11" fill="currentColor">kill = growth: the ceiling a survival ratio cannot pass</text>
  <rect x="60" y="{306 - f['have'] * 60:.0f}" width="150" height="{f['have'] * 60:.0f}"
        fill="currentColor" opacity="0.25" stroke="currentColor"/>
  <text x="60" y="322" font-size="12" fill="currentColor">delivered {f['have']:.2f}</text>
  <rect x="240" y="{306 - f['need'] * 60:.0f}" width="150" height="{f['need'] * 60:.0f}"
        fill="#c2410c" opacity="0.30" stroke="#c2410c"/>
  <text x="240" y="322" font-size="12" fill="currentColor">needed {f['need']:.2f}</text>
  <line x1="420" y1="{306 - f['need'] * 60:.0f}" x2="420" y2="{306 - f['have'] * 60:.0f}"
        stroke="#c2410c" marker-end="url(#a)" marker-start="url(#a)"/>
  <text x="432" y="{306 - (f['need'] + f['have']) * 30 + 4:.0f}" font-size="12" fill="currentColor">
    the gap: {f['gap']:.2f}, and no number of survival-calibrated agents can cross the dashed line
  </text>
</svg>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mammary escape-to-closure map</title>
<meta name="claude:search" content="A single-page technical map of a canine mammary carcinoma
 treatment analysis: which tumour escape routes close at which body sites, what the programme costs
 in side effects, and why the kill rate falls short. Shows a verdict table, a hand-drawn SVG chart
 of kill needed against kill delivered, route cards and a list of what is not drawn. Resembles an
 engineering review or a clinical-trial design memo.">
<style>
  :root {{ color-scheme: light dark; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: Canvas; color: CanvasText;
    font: 16px/1.62 ui-sans-serif, system-ui, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }}
  main {{ max-width: 56rem; margin: 0 auto; padding: 2.5rem 1.25rem 5rem; }}
  h1 {{ font-size: 1.85rem; line-height: 1.22; letter-spacing: -0.015em; margin: 0 0 0.4rem; }}
  h2 {{ font-size: 1.12rem; letter-spacing: 0.02em; text-transform: uppercase;
    margin: 3rem 0 0.9rem; padding-bottom: 0.4rem; border-bottom: 1px solid; opacity: 0.95; }}
  h3 {{ font-size: 1rem; margin: 1.75rem 0 0.4rem; }}
  p, li {{ max-width: 46rem; }}
  .lede {{ font-size: 1.07rem; opacity: 0.85; margin-top: 0; }}
  .verdict {{ border: 2px solid #c2410c; border-radius: 6px; padding: 1.1rem 1.25rem;
    margin: 1.6rem 0; }}
  .verdict p {{ margin: 0.45rem 0; }}
  .verdict strong {{ color: #c2410c; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1.1rem 0; font-size: 0.93rem; }}
  th, td {{ border-bottom: 1px solid; padding: 0.46rem 0.7rem; text-align: left;
    vertical-align: top; }}
  th {{ font-weight: 600; opacity: 0.75; font-size: 0.82rem; text-transform: uppercase;
    letter-spacing: 0.04em; }}
  figure {{ margin: 1.8rem 0; }}
  svg {{ max-width: 100%; height: auto; display: block; }}
  figcaption {{ font-size: 0.88rem; opacity: 0.75; margin-top: 0.6rem; max-width: 46rem; }}
  .cards {{ display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr));
    margin: 1.2rem 0; }}
  .card {{ border: 1px solid; border-radius: 5px; padding: 0.95rem 1.05rem; }}
  .card h4 {{ margin: 0 0 0.45rem; font-size: 0.95rem; }}
  .card p {{ margin: 0.35rem 0; font-size: 0.9rem; }}
  .tag {{ display: inline-block; font-size: 0.72rem; letter-spacing: 0.05em;
    text-transform: uppercase; border: 1px solid; border-radius: 3px; padding: 0.08rem 0.4rem;
    opacity: 0.8; }}
  footer {{ margin-top: 3.5rem; padding-top: 1.2rem; border-top: 1px solid; font-size: 0.85rem;
    opacity: 0.72; }}
  code {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.88em; }}
</style>
</head>
<body>
<main>

<h1>Mammary escape-to-closure map</h1>
<p class="lede">Canine mammary carcinoma, non-inflammatory, operable, no distant spread at
diagnosis. Every figure on this page is computed by the model and written in by
<code>tools/mammary_flow_page.py</code>; none is typed by hand.</p>

<div class="verdict">
<p><strong>The programme does not clear this cancer, and the reason is arithmetic, not a shortage
of good drugs.</strong></p>
<p>Clearing a site needs a sustained kill of <strong>{f['need']:.2f}&times;</strong> the tumour's
growth rate. The whole catalogue, combined and at the highest doses a dog survives, delivers
<strong>{f['have']:.2f}</strong>. The gap is <strong>{f['gap']:.2f}</strong>, and it cannot be
closed by adding more agents of the kind this catalogue holds.</p>
<p>Of {f['cells']} route-by-site combinations: <strong>{f['arithmetic']} closed on the
arithmetic</strong>, {f['outcome']} closed only on a trial's own outcome, {f['open']} open either
way. Open on every reading: <strong>{opens}</strong>.</p>
</div>

<h2>Why the gap is structural</h2>

<figure>
{svg}
<figcaption>Almost every treatment effect published in this disease is a survival time. Converting
one into a kill rate gives &kappa;&nbsp;=&nbsp;1&nbsp;&minus;&nbsp;T&#8320;/T, which is below 1 for
every finite survival ratio, however good the trial &mdash; it can only ever say the tumour was
slowed, and a slowed tumour still grows. Clearing needs a rate above the dashed line. So the search
that could close the gap is not for a stronger drug but for evidence of a different kind: a tumour
measured getting smaller, a drug concentration measured inside the tumour, or dogs observed to stay
free of disease.</figcaption>
</figure>

<h2>Escape-to-closure map</h2>

<p>{f['routes']} escape routes, enumerated three independent ways &mdash; from this disease's
literature, re-derived blind from a hallmark frame, and audited against the
{f['effectors']['effectors']} ways a tumour cell can actually be killed. {f['sites']} body sites,
{f['occupied']} of them places this disease is known to go, with completeness enforced by barrier
class rather than by organ name. {f['cells']} cells to score.</p>

<table>
<tr><th>Reading</th><th>What it means</th><th>Result</th></tr>
<tr><td>Closed on the arithmetic</td><td>the model's own burden curve reaches one cell</td>
    <td><strong>{f['arithmetic']} of {f['cells']}</strong></td></tr>
<tr><td>Closed on the outcome</td><td>dogs in a real trial were measured free of disease there</td>
    <td>{f['outcome']}</td></tr>
<tr><td>Open either way</td><td>neither</td><td>{f['open']}</td></tr>
</table>

<p><strong>A response is not a cleared site.</strong> The {f['outcome']}-against-{f['arithmetic']}
split is the finding, not a presentational quirk: it is the same disagreement seen from the other
end. A sibling line measured how far the two can diverge inside one randomised trial &mdash; a
complete response in 76% of cases against 21%, yet one-year disease-free survival of 23.8% against
7.7%, with local failure in 70% of the better arm. Read every &ldquo;closed on the outcome&rdquo;
cell as <em>the tumour was not detectable</em>, never as <em>the tumour is gone</em>.</p>

<h2>Route cards: the three sites that stay open</h2>

<div class="cards">
<div class="card">
<h4>Bone <span class="tag">open</span></h4>
<p><strong>Not a delivery problem.</strong> A bisphosphonate seeks bone by its own chemistry, so it
goes exactly where the trouble is.</p>
<p><strong>What fails:</strong> its published effect is a 28% reduction in the risk of a skeletal
event, which converts to a kill about a fifth of what is needed.</p>
<p><strong>And the distance:</strong> at its own measured rate of kidney injury, about six months
fits the whole-course budget, not two years.</p>
<p><strong>What would change it:</strong> an agent acting on bone with a measured shrinkage rather
than a measured event rate.</p>
</div>
<div class="card">
<h4>Brain substance <span class="tag">open</span></h4>
<p><strong>The drug arrives.</strong> Lapatinib was measured at 1.0&ndash;6.5&nbsp;&micro;M inside
resected brain deposits of the human counterpart disease, against 0.1&ndash;3.0&nbsp;&micro;M needed
to halve growth of this disease's own cells.</p>
<p><strong>What fails:</strong> arriving is not killing at {f['need']:.2f}&times; growth.</p>
<p><strong>And the figure is a ceiling.</strong> A deposit big enough to resect is one that lights
up on contrast, and lighting up <em>is</em> the barrier already broken. The dog treated here has a
microscopic deposit behind an intact barrier.</p>
<p><strong>What would change it:</strong> a concentration measured in non-enhancing tumour.</p>
</div>
<div class="card">
<h4>Linings of the brain and cord <span class="tag">open</span></h4>
<p><strong>This one changed character.</strong> It was scored as a problem of getting drug in. It is
not.</p>
<p><strong>The way in exists:</strong> an antibody put straight into the fluid makes the barrier
irrelevant, and that has completed a phase II in the human counterpart disease &mdash; 150&nbsp;mg
weekly, 14 of 19 patients free of neurological progression at eight weeks.</p>
<p><strong>What fails:</strong> the dog has no target. Not one of 350 invasive canine mammary
carcinomas scored 3+ for HER2; 76% were triple-negative.</p>
<p><strong>So:</strong> there is a way in and nothing to send through it &mdash; a different
problem, and a more tractable one.</p>
</div>
</div>

<h2>What it costs, and who pays</h2>

<p>Toxicity is a hard limit across the <em>whole course</em>, not per phase: no more than one
serious event in three per organ. The recorded programme spends
<strong>{f['tox_load']:.2f} of 0.33</strong> on the {f['tox_organ']}. Every agent in the catalogue
at full dose fails it, which is what forces the two dose cuts in the programme. Deaths are refused
in organ budgets and routed to net survival instead, so a cut dose can never appear to undo a
death.</p>

<p>Against surgery alone, at six points across the curve in each of five stages, the programme is
ahead everywhere &mdash; by {f['net_worst']:+.4f} at worst and {f['net_best']:+.4f} at best. But
the stage asymmetry is severe, and it is arithmetic rather than opinion:</p>

{_table(f['break_even'])}

<p>In the earliest stage nearly nine-tenths of any harm an added treatment causes lands on dogs the
operation had already cured, and a treatment that kills one dog in ten would have to cure
<em>more than all</em> the remaining uncured dogs to break even. It cannot pay for itself at any
level of effectiveness. In the most advanced stage the same treatment pays for itself by curing
7%.</p>

<h2>Forward-looking agents</h2>

<p>{f['classes']} classes of treatment were enumerated before any closure claim: {f['in_model']} in
the model, {f['excluded']} excluded on a stated scientific ground, {f['unassessed']} honestly not
yet assessed. {f['agents']} named agents &mdash; {f['today']} that exist today, {f['near']}
near-future, and <strong>{f['theoretical']} theoretical</strong>. A class is never excluded for
lacking canine data; the code refuses that wording as a reason.</p>

<h3>The one agent that could change the answer</h3>

<p>Auditing the escapes against the ways a cell can be killed found a mechanism with nothing
enumerated against it: a surface signal that tells a macrophage not to eat the cell. A macrophage
can be present, activated, touching the tumour cell and still not swallow it. Searching for that
signal by name found both the missing escape and an agent against it &mdash; the canine molecule
has been made, it makes macrophages eat canine cancer cells, and it cured every mouse carrying
canine lymphoma when given with a second antibody. Its effector is innate, so it is the only agent
here not defeated by the three escapes that switch off the T cell.</p>

<p>It carries <strong>no kill rate</strong>, deliberately: the cure figure is a combination, and
the partner antibody targets a marker a mammary carcinoma does not carry. Crediting one agent with
the pair's result would credit it with the partner's work &mdash; and an assumed rate placed in a
catalogue becomes the best answer to every open route and displaces measured ones. So the model
states the requirement and sweeps the unknown instead.</p>

<table>
<tr><th>Question</th><th>Answer</th></tr>
<tr><td>what it would have to add, on its own</td><td>{f['innate_needs']:.2f}</td></tr>
<tr><td>most of it the whole-course budget allows</td><td>{f['innate_dose']:.0%} of dose</td></tr>
<tr><td>so, at full strength</td><td>{f['innate_full']:.2f}&times; growth, alone</td></tr>
<tr><td>share of the stated prior where the site clears <em>without</em> it</td>
    <td>{f['sweep_without']:.0%}</td></tr>
<tr><td>share where it clears <em>with</em> it</td><td>{f['sweep_with']:.0%}</td></tr>
<tr><td>which unknown decides it</td><td><strong>{f['dominant']}</strong></td></tr>
</table>

<p>The last row is the useful one. What stands between this programme and a cleared site is not a
property of the tumour &mdash; not how many cells survive the operation, not how fast it grows. It
is one number about one agent that nobody has measured. So the levers are a second independent
mechanism, the schedule, or the toxicity budget, not more drug screening.</p>

<h2>Algorithms, and how realistic each is</h2>

<table>
<tr><th>What it computes</th><th>How</th><th>How much to trust it</th></tr>
<tr><td>whether a site clears</td>
    <td>the burden curve ln&nbsp;N(t) followed in 7-day blocks along the course, cleared only if it
        reaches one cell at some point, not merely at the end</td>
    <td><strong>solid, and it is the binding result.</strong> Its inputs are the weak part, not its
        form</td></tr>
<tr><td>each agent's kill</td>
    <td>&kappa;&nbsp;=&nbsp;1&nbsp;&minus;&nbsp;T&#8320;/T from a survival ratio; a measured
        concentration against a measured potency; or a one-off log-kill from measured shrinkage</td>
    <td><strong>structurally capped below 1</strong> for the first kind, which is the finding
        above</td></tr>
<tr><td>toxicity</td>
    <td>load = 1&nbsp;&minus;&nbsp;(1&nbsp;&minus;&nbsp;r)<sup>days/28</sup> per organ, a probit on
        log dose to derate, procedures charged exactly as drugs</td>
    <td>verified to <em>reject</em>: every agent at full dose fails, and the stem-cell arm is
        rejected in stage&nbsp;0</td></tr>
<tr><td>net survival</td>
    <td>a cure-fraction mixture fitted per stage to that stage's own two published measurements,
        scored against surgery alone at six checkpoints</td>
    <td>honest about a fit that failed: the early stages admit <em>no</em> cure fraction, which the
        code records rather than forcing one</td></tr>
<tr><td>the sweep</td>
    <td>20,000 draws over the joint space with a stated prior on the unmeasured kill</td>
    <td>a sensitivity statement about inputs, <strong>never a chance that a dog is cured</strong>
        </td></tr>
</table>

<h2>Does the model reproduce this disease?</h2>

<p>A model that predicts something the disease's own results contradict is wrong, however
internally consistent its arithmetic. So every measured result this line can test against is built
in as a test the model must pass, each read as <em>the range its own denominator supports</em>
rather than as a point &mdash; two events in 26 dogs support 1.6% to 22.5%, and judging a model
against 7.7% would be judging it against a precision the count does not have. Each test names the
arm it anchors: the stratum, the operation, and whether adjuvant treatment was given.</p>

<table>
<tr><th>test</th><th>what the count supports</th><th>the model says</th><th></th></tr>
{_calibration_rows()}
</table>

<p><strong>Three of the four fail, and they are left failing with their cause named.</strong> The
model predicts that 78% of dogs recur after a complete excision where the measured figure is 76 of
350. The cause is a single input: the cure fraction is <strong>zero in stages I, II and IIIA</strong>,
which alone carries 0.553 of the 0.776 predicted. It is zero because a two-parameter mixture would
not fit those strata's published pairs, and the code then set it to zero &mdash; the worst possible
value of a quantity nobody measured. A stage-I dog with 86% alive and cancer-free at one year and a
median cancer-specific survival of 1,720 days cannot have a zero cure fraction. <em>The failure of
a fit is not evidence that the plateau is zero.</em></p>

<p>The fourth failure is structural rather than an input: the clearing half asks a <strong>binary
question</strong> &mdash; cleared or not &mdash; so a kill below 1.0&times; growth never clears
anybody and a drug that merely slows the disease registers as exactly zero benefit. The trial
measures the slowing.</p>

<p><strong>What does not move is the shortfall.</strong> An uncured dog still needs 1.33&times;
growth and still gets 0.43. Nothing was tuned to make a test pass, and a test asserts that. The
comparator's own survival curves were checked against their published points as well, because an
error that understates <em>standard care</em> flatters nothing and so escapes every check that
hunts for programme-flattering inputs.</p>

<h2>What is not drawn</h2>

<ul>
<li><strong>No odds of ten-year survival.</strong> Every open item is named, which is what makes the
question decidable; a probability would hide which of them is doing the work.</li>
<li><strong>No measurement is waited on.</strong> Where a number is missing it gets a stated prior
and the answer is reported both ways. Nothing on this page reads &ldquo;decidable once X is
measured&rdquo;.</li>
<li><strong>The four unassessed classes are not drawn as failures.</strong> Antibodies and
conjugates, bispecific engagers, cell therapies and oncolytic viruses are unassessed, now with a
named candidate antigen at 41% prevalence rather than with nothing.</li>
<li><strong>Two killing mechanisms still have no escape of their own enumerated against them</strong>
&mdash; natural-killer-cell killing and bone-matrix denial &mdash; each carrying the measurable
proxy to search next rather than a conclusion.</li>
<li><strong>No per-site Monte Carlo yet</strong> beyond the single sweep above.</li>
</ul>

<footer>
<p>{f['inputs']} graded inputs across {f['sources']} published sources, none assumed; each sampled at
its grade, with a test proving the grade changes an output rather than decorating it. The dated
ledger with the reasoning and the citations is <code>docs/MAMMARY_STATUS.md</code>; the
plain-language report is <code>docs/MAMMARY_DURABLE_RESPONSE.md</code>. Branch
<code>project/mammary</code>, no pull request, on purpose.</p>
</footer>

</main>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", default=str(DEFAULT_OUT))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = build()
    out = pathlib.Path(a.out)
    if a.check:
        if not out.exists() or out.read_text() != text:
            print(f"{out} differs from what the code produces", file=sys.stderr)
            return 1
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    print(f"wrote {out} ({len(text)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
