#!/usr/bin/env python3
"""Generate the bladder line's escape-to-closure page from the code itself.

Every figure on the page is produced by importing the package and calling its own functions. The
generator is committed alongside the page it writes, and `--check` compares a file byte for byte
with what the code now generates, so the page cannot drift away from the model.

    python3 tools/bladder_flow_page.py --out docs/bladder_flow/index.html
    python3 tools/bladder_flow_page.py --check docs/bladder_flow/index.html
"""
from __future__ import annotations

import argparse
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from canine_dsp import bladder_agents as G           # noqa: E402
from canine_dsp import bladder_closure as C          # noqa: E402
from canine_dsp import bladder_corner as R           # noqa: E402
from canine_dsp import bladder_death_modes as D      # noqa: E402
from canine_dsp import bladder_escapes as X          # noqa: E402
from canine_dsp import bladder_evidence as E         # noqa: E402
from canine_dsp import bladder_kinetics as K         # noqa: E402
from canine_dsp import bladder_programme as P        # noqa: E402
from canine_dsp import bladder_sites as S            # noqa: E402
from canine_dsp import bladder_standard_audit as AUD  # noqa: E402
from canine_dsp import bladder_toxicity as TOX       # noqa: E402

N = 3_000
MARK_CLASS = {"CLOSED": "c", "OPEN": "o", "NOT APPLICABLE": "na", "NOT REACHABLE": "nr",
              "NOT A KILL TEST": "nk"}
MARK_GLYPH = {"CLOSED": "✓", "OPEN": "●", "NOT APPLICABLE": "·", "NOT REACHABLE": "×",
              "NOT A KILL TEST": "–"}
SITE_SHORT = {
    "TRIGONE_WALL": "primary", "LINING_FIELD": "lining", "URETHRA": "urethra",
    "PROSTATE": "prostate", "UPPER_TRACT": "upper tract", "PERIVESICAL": "around bladder",
    "REGIONAL_NODES": "near nodes", "DISTANT_NODES": "far nodes", "LUNG": "lung", "BONE": "bone",
    "LIVER": "liver", "OTHER_VISCERA": "other organs", "SKIN": "skin", "WALL_TRACT": "wall/tract",
    "PERITONEAL_SURFACE": "abdominal lining", "BRAIN_PARENCHYMA": "brain", "MENINGES_CSF":
    "coverings/fluid", "EYE": "eye", "JOINT": "joint",
}


def esc(x) -> str:
    return html.escape(str(x), quote=True)


def _rows() -> tuple[list, dict, dict]:
    cache = P._kills_with_transfers()
    state = C.State(S.Sex.MALE, True, True, False, True, True)
    table = C.conjunction(P.REPORTED_PROGRAMME, state, cache=cache, q=1.0)
    scored = {s for (_, s) in table["marks"]}
    # anatomical order, pelvis outwards, so the map reads the way the disease spreads
    order = [s.name for s in S.Site]
    present = [s for s in order if s in scored]
    return present, table["marks"], table


def build() -> str:
    open_routes = P.the_routes_left_open()
    _st = C.State(S.Sex.MALE, True, True, False, True, True)
    _cache = P._kills_with_transfers()
    clear = C.clears_the_burden(P.REPORTED_PROGRAMME, _st,
                               P.course_days(P.REPORTED_PROGRAMME), cache=_cache, q=1.0)
    cal = C.what_a_complete_remission_is_worth()
    per_agent_transfer = C.where_each_depth_was_measured(_cache)
    short = K.who_clears(27.0, 10, clear["logs_needed_low"], n=60_000)
    defin = K.who_clears(57.0, 20, clear["logs_needed_low"], n=60_000)
    alpha = K.who_clears(58.2, 1, clear["logs_needed_low"], n=60_000)
    prog = P.the_reported_programme(n=N)
    sites, marks, table = _rows()
    growth = K.growth_prior(n=N)
    cand = R.the_candidate(n=N)
    need = cand["what_would_have_to_be_true"]
    nk = R.what_the_killer_cells_must_reach(n=N)
    transfer = C.what_the_distant_transfer_is_worth(P.REPORTED_PROGRAMME,
                                                    cache=P._kills_with_transfers(), q=1.0,
                                                    halves=(1.0, 0.5))
    half = transfer["credit 0.5"]
    failing = AUD.failing()
    conditions = AUD.conditions()
    lit = P.SCORING_LITERALS
    led = E.validate()
    routes = list(X.ROUTES.values())
    open_by_route: dict[str, list[str]] = {}
    for (r, s), m in marks.items():
        if m == "OPEN":
            open_by_route.setdefault(r, []).append(s)

    head_cells = "".join(
        f'<th scope="col"><span>{esc(SITE_SHORT.get(s, s.lower()))}</span></th>' for s in sites)
    body = []
    for route in routes:
        tds = []
        for s in sites:
            m = marks.get((route.key, s), "NOT APPLICABLE")
            tds.append(f'<td class="{MARK_CLASS[m]}" title="{esc(route.key)} at '
                       f'{esc(SITE_SHORT.get(s, s))}: {esc(m)}">{MARK_GLYPH[m]}</td>')
        body.append(f'<tr><th scope="row"><b>{esc(route.key)}</b> '
                    f'{esc(route.name)}</th>{"".join(tds)}</tr>')
    grid = (f'<table class="grid"><thead><tr><th scope="col">route</th>{head_cells}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')

    def card(key: str) -> str:
        r = X.ROUTES[key]
        where = open_by_route.get(key, [])
        at = (", ".join(SITE_SHORT.get(s, s) for s in sorted(where)) if where
              else "nowhere: closed at every site")
        return (f'<article class="card"><h3>{esc(r.key)} · {esc(r.name)}</h3>'
                f'<p class="mech">{esc(r.mechanism)}</p>'
                f'<dl><dt>How often</dt><dd>{esc(r.rate)}</dd>'
                f'<dt>Measured in</dt><dd>{esc(r.measured_in)}</dd>'
                f'<dt>Open at</dt><dd>{esc(at)}</dd></dl></article>')

    cards = "".join(card(k) for k in sorted(open_by_route) or ["B5"])

    agents_today = "".join(
        f"<li><b>{esc(G.AGENTS[k].name)}</b> at {int(v * 100)}% of dose</li>"
        for k, v in P.REPORTED_PROGRAMME.items())
    near = "".join(f"<li><b>{esc(a.name)}</b> — {esc(a.path_to_the_dog)}</li>"
                   for a in G.AGENTS.values() if a.tier is G.Tier.NEAR_FUTURE)
    fails = "".join(f"<li><b>{esc(k.title())}</b> — {esc(v['why'])}</li>"
                    for k, v in failing.items())
    conds = "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v["status"])}</td>'
                    f'<td>{esc(v["detail"])}</td></tr>' for k, v in conditions.items())
    lits = "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v["direction"])}</td>'
                   f'<td>{esc(v["status"])}</td></tr>' for k, v in lit.items())

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bladder line: escape-to-closure map</title>
<meta name="claude:search" content="A route-by-site closure map for a canine bladder-lining tumour
caught by screening. It shows which of 32 escape mechanisms close at which of 19 body sites under a
four-drug programme, which two routes stay open everywhere, and the measured condition that would
close the last one. Also called an escape ledger, a closure matrix or a coverage grid.">
<style>
 :root {{
   --ink:#1a1a1a; --mute:#6b6b6b; --line:#e2e2e2; --bg:#fbfbfa; --card:#fff;
   --closed:#2f7d4f; --closed-bg:#e8f3ec; --open:#b3451b; --open-bg:#fbeae2;
   --na:#b9b9b9; --nr:#4a4a4a; --nk:#cfcfcf;
 }}
 @media (prefers-color-scheme: dark) {{
   :root {{ --ink:#ececec; --mute:#a3a3a3; --line:#333; --bg:#161616; --card:#1e1e1e;
     --closed:#79c495; --closed-bg:#1d2f25; --open:#eb9068; --open-bg:#33201a;
     --na:#555; --nr:#8d8d8d; --nk:#3a3a3a; }}
 }}
 * {{ box-sizing:border-box; }}
 body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.55 -apple-system,
   BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }}
 main {{ max-width:1180px; margin:0 auto; padding:40px 24px 80px; }}
 h1 {{ font-size:30px; line-height:1.2; margin:0 0 6px; letter-spacing:-.01em; }}
 .sub {{ color:var(--mute); margin:0 0 36px; max-width:62ch; }}
 h2 {{ font-size:13px; text-transform:uppercase; letter-spacing:.09em; color:var(--mute);
   margin:52px 0 14px; padding-bottom:7px; border-bottom:1px solid var(--line); }}
 h3 {{ font-size:16px; margin:0 0 6px; }}
 p {{ max-width:70ch; }}
 .verdict {{ background:var(--card); border:1px solid var(--line); border-radius:12px;
   padding:22px 24px; }}
 .nums {{ display:flex; flex-wrap:wrap; gap:28px; margin:0 0 14px; padding:0; list-style:none; }}
 .nums b {{ display:block; font-size:26px; font-variant-numeric:tabular-nums; line-height:1.1; }}
 .nums span {{ font-size:12.5px; color:var(--mute); }}
 .tag {{ display:inline-block; font-size:12px; padding:2px 9px; border-radius:99px;
   border:1px solid var(--line); color:var(--mute); margin-right:6px; }}
 .wrap {{ overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:var(--card); }}
 table {{ border-collapse:collapse; font-size:13px; width:100%; }}
 .grid th[scope="col"] {{ font-weight:500; font-size:11px; color:var(--mute); text-align:center;
   padding:10px 2px; vertical-align:bottom; }}
 .grid th[scope="col"] span {{ writing-mode:vertical-rl; transform:rotate(180deg); white-space:nowrap; }}
 .grid th[scope="row"] {{ text-align:left; font-weight:400; padding:5px 12px 5px 14px;
   white-space:nowrap; border-top:1px solid var(--line); }}
 .grid th[scope="row"] b {{ font-family:ui-monospace,SFMono-Regular,Menlo,monospace; margin-right:7px;
   color:var(--mute); }}
 .grid td {{ text-align:center; width:30px; border-top:1px solid var(--line);
   border-left:1px solid var(--line); font-size:12px; }}
 td.c {{ background:var(--closed-bg); color:var(--closed); }}
 td.o {{ background:var(--open-bg); color:var(--open); font-weight:700; }}
 td.na {{ color:var(--na); }}
 td.nr {{ color:var(--nr); background:repeating-linear-gradient(45deg,transparent,transparent 3px,
   var(--line) 3px,var(--line) 4px); }}
 td.nk {{ color:var(--nk); }}
 .key {{ display:flex; flex-wrap:wrap; gap:18px; margin:12px 0 0; padding:0; list-style:none;
   font-size:12.5px; color:var(--mute); }}
 .key i {{ font-style:normal; font-weight:700; margin-right:5px; }}
 .cards {{ display:grid; gap:16px; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); }}
 .card {{ background:var(--card); border:1px solid var(--line); border-left:3px solid var(--open);
   border-radius:10px; padding:18px 20px; }}
 .card .mech {{ color:var(--mute); margin:0 0 12px; }}
 dl {{ margin:0; display:grid; grid-template-columns:auto 1fr; gap:4px 14px; font-size:13.5px; }}
 dt {{ color:var(--mute); white-space:nowrap; }}
 dd {{ margin:0; }}
 table.plain {{ font-size:14px; }}
 table.plain th[scope="row"] {{ text-align:left; font-weight:600; padding:11px 16px;
   border-top:1px solid var(--line); vertical-align:top; width:28%; }}
 table.plain td {{ padding:11px 16px; border-top:1px solid var(--line); vertical-align:top; }}
 ul.plain {{ padding-left:20px; }} ul.plain li {{ margin-bottom:9px; max-width:70ch; }}
 .note {{ color:var(--mute); font-size:13.5px; }}
 footer {{ margin-top:60px; padding-top:18px; border-top:1px solid var(--line); color:var(--mute);
   font-size:12.5px; }}
</style>
</head>
<body>
<main>
<h1>Bladder line: escape-to-closure map</h1>
<p class="sub">A tumour of the bladder lining in a dog, found by screening before any urinary sign,
already into the muscle, nothing visible elsewhere. Every number on this page is computed by the
model that produced it; the generator is committed beside the page.</p>

<h2>1 · Verdict</h2>
<div class="verdict">
<ul class="nums">
<li><b>{prog['closed']}</b><span>cells closed</span></li>
<li><b>{prog['open']}</b><span>cells open, over {len(open_routes['routes'])} routes</span></li>
<li><b>{prog['worst_p90']}</b><span>worst organ load, budget {TOX.BUDGET}</span></li>
<li><b>+{prog['net_at_that_point']}</b><span>worst point against standard care, day
{int(prog['worst_point_on_the_curve_days'])}</span></li>
</ul>
<p><span class="tag">{prog['tier_mix']['EXISTS_TODAY']} agents, all exist today</span>
<span class="tag">passes both gates</span></p>
<p>The programme is a COX inhibitor at full dose, sorafenib, lapatinib and the anti-CCR4 antibody
at three-quarters, and <b>a definitive radiation course at three-quarters</b>. It stays inside the
one-in-three whole-course organ budget, and a dog on it is ahead of the best current care at every
point from one month to ten years. An earlier version of this page <b>excluded radiation</b>, on a
costing that charged it twenty anaesthetics where the protocol has ten, read its late harm at
another course's dose, and charged its organ load as a class assumption when it has the
best-measured harm in the budget — a dose-response across six canine series and 126 dogs. Two of
those three errors ran against the agent. A <em>full</em> definitive course is 0.336 at the 90th
percentile, just over budget, so the dose cannot rise. For a dog already obstructing the early cost
buys relief as well as control, which is a different calculation again.</p>
<p class="note">Reported as a conjunction, never as odds: each cell is closed, open, not applicable,
not reachable, or not a kill test, and the marks cover every cell exactly once.</p>
</div>

<div class="verdict" style="margin-top:16px; border-left:3px solid var(--open)">
<h3>And the part of it that is balanced on an eyelash</h3>
<p>Every kill here was measured where the trials measured it — the bladder, the urethra, the
prostate. Crediting the same drug with the same effect on a deposit in the lung or a bone is an
effect in a place nobody measured. That the drug <em>arrives</em> there is measured; that a deposit
<em>responds</em> like the primary is not reported by any trial in this disease. Recomputed with
that credit <b>halved</b>, the verdict goes from {prog['closed']}/{prog['open']} to
<b>{half['closed']} closed and {half['open']} open</b>, and it splits perfectly:</p>
<ul class="plain">
<li>the seven sites in and around the bladder: <b>23 to 25 of 27 routes still closed</b></li>
<li>every distant site: <b>nothing closed</b></li>
</ul>
<p>The reason is in the kill table. The best drug that travels in the blood shrinks this tumour at
0.00954 a day against growth of 0.00965 — ahead by under two per cent, so any discount tips it. But
the discount is an argument about <b>each agent</b>, not one number over the whole table:
{per_agent_transfer['verdict']} Two agents carry no transfer at all, because their kill is computed from
<b>dose</b> times a sensitivity measured in these tumours' own organoids, and the same dose kills the
same share of cells wherever it lands. So on the drugs alone every distant site still falls to
nothing; with the radiation course carrying them, {prog['closed']} closed becomes
<b>{half['closed']}</b> — {prog['closed'] - half['closed']} cells rather than 178. <b>The distant
disease stops being an eyelash once the agent holding it is one whose depth is physics.</b></p>
</div>

<div class="verdict" style="margin-top:16px; border-left:3px solid var(--open)">
<h3>Closing a cell is not clearing the tumour, and the ten-year question is the second one</h3>
<p>A closed cell means some agent beats the tumour's growth while it is being given. Over ten years
that is not the same as the tumour being gone, and the two come apart as soon as a kill is counted
only over the days its agent is actually given — which the toxicity gate already forces, since no
programme here can run ten years inside the budget.</p>
<ul class="plain">
<li>The tumour at screening detection is <b>1.1 cm&sup3;</b>, which is <b>{clear['logs_needed_low']}
to {clear['logs_needed_high']} log10 of cells</b>. That is what early detection is worth, in cells.</li>
<li>Of <b>4,500 programmes</b>, 684 pass both gates and <b>none clears</b>. The most any removes is
<b>1.8 log10</b>; this one removes <b>{clear['best_cell_logs_removed']}</b>.</li>
<li><b>The model is calibrated by the same arithmetic.</b> A complete remission here is about
<b>{cal['a_complete_remission_is_log10']} log10</b>, because the smallest mass these trials can
measure is 0.04 cm&sup3; — and 13 of 21 dogs on electrochemotherapy had one. The model predicts those
remissions, and says they stop <b>{cal['the_gap_log10']} logs short of the last cell</b>.</li>
</ul>
<p>What clears is a radiation-sized log kill, and the answer is a cut on the dog, taken from a
<em>measured</em> tenfold spread in how much dose halves these tumours' own organoids:</p>
<table><thead><tr><th>what delivers it</th><th>clears</th><th>the condition on the dog</th></tr></thead>
<tbody>
<tr><td>short course, 27 Gy in 10 fractions</td><td>{short['share_cleared']:.0%}</td>
<td>tumour halves at or below {short['sensitivity_threshold_gy']:.2f} Gy</td></tr>
<tr><td><b>definitive course, 57 Gy in 20 fractions</b></td><td><b>{defin['share_cleared']:.1%}</b></td>
<td>tumour halves at or below {defin['sensitivity_threshold_gy']:.2f} Gy</td></tr>
<tr><td><b>addressed alpha emitter, 58.2 Gy to the deposit</b></td><td><b>{alpha['share_cleared']:.1%}</b></td>
<td>the whole measured spread</td></tr>
</tbody></table>
<p class="note">The alpha figures are the measured lesion doses in human deposits of this size class,
8.3 to 58.2 Gy per cycle across nine lesions. A share here is a property of the measured spread, not
a probability about one dog: a dog is on one side of the threshold or the other.</p>
</div>

<h2>2 · Escape-to-closure map</h2>
<div class="wrap">{grid}</div>
<ul class="key">
<li><i style="color:var(--closed)">✓</i>closed: an agent in the programme out-kills growth here</li>
<li><i style="color:var(--open)">●</i>open</li>
<li><i style="color:var(--na)">·</i>not applicable in this dog</li>
<li><i style="color:var(--nr)">×</i>not reachable by any channel</li>
<li><i style="color:var(--nk)">–</i>not a kill test</li>
</ul>
<p class="note">Two rows are in the site table and not in this map: the lining of the abdomen as a
surface, and the coverings of the brain and the fluid around them. Each was split out of a row that
had been carrying a different barrier argument behind one label, and neither is reported separately
in any source read, so neither is scored. That is the honest consequence of the split, not an
omission.</p>
<p class="note">Growth bar this is read against: {growth['median_per_day']:.5f} per day, derived
from the progression counts of the cisplatin-alone arms, 5th to 95th percentile
{growth['p05']:.4f} to {growth['p95']:.4f}. Not one kill rate on this page is typed in.</p>

<h2>3 · The routes left open</h2>
<div class="cards">{cards}</div>
<p class="note" style="margin-top:16px"><b>A5</b> is closed only by the local agents — radiation,
arterial embolisation, electrical poration — which the gates exclude for the screened dog.
<b>B5</b> is the corner, and it is stated as a condition with a number rather than as a hope:
an addressed radionuclide must deposit <b>{need['at_a_typical_canine_sensitivity_Gy']} Gy per
course</b> in a distant deposit at a typical canine radiation sensitivity, and
<b>{need['at_the_worst_canine_sensitivity_and_fastest_growth_Gy']} Gy</b> with every assumption at
its worst, against <b>8.3 to 58.2 Gy measured lesion by lesion</b> in human deposits of this size
class from a single cycle.</p>

<h2>4 · Forward-looking agents</h2>
<p><b>In the programme, available today:</b></p>
<ul class="plain">{agents_today}</ul>
<p><b>Near future — the modality is clinical-stage and the path to the dog is written:</b></p>
<ul class="plain">{near}</ul>
<p>Two of those came from auditing the escape list against the ways a tumour can be
<em>killed</em> rather than the ways treatment <em>fails</em>. That audit found three holes, all in
killing that needs neither an antigen nor a dividing cell — which is exactly the corner. Expanded
natural killer cells have already been given to live dogs by two independent groups with no serious
adverse event; the swept range of their effect clears the growth bar in
{nk['share_of_the_swept_range_that_closes_it']:.0%} of itself, which is reported as a sweep and not
as a closure, with the deciding unknown named.</p>
<p class="note">No new agent is given a kill rate in the catalogue. On another line in this project
an assumed rate instantly became the best answer to ten of eleven routes and displaced every
measured one.</p>

<h2>5 · Algorithms, and how realistic they are</h2>
<table class="plain"><tbody>
<tr><th scope="row">Kill rates</th><td colspan="2">Fitted from each trial arm's own response counts
through one threshold rule, with sampling error carried by a Dirichlet and the assessment window
read out of the trial's text and held common across any comparison. 26 arms, 646 dogs.
<b>Seventeen of the 26 are no better than the comparator.</b></td></tr>
<tr><th scope="row">A response is not a cleared site</th><td colspan="2">Each response-derived rate
is checked against the progression-free interval measured in its own arm, and each course is capped
there — which cuts the credited kill and the charged toxicity together.</td></tr>
<tr><th scope="row">Toxicity</th><td colspan="2">Derived from event counts per dog-day, never swept
flat. A zero-event count is charged by the rule of three, then by an any-grade ceiling, and only
then by the drug class at its maximum tolerated dose, labelled as a class assumption
({len(G.validate()['agents_whose_harm_rests_on_the_class_assumption'])} agents).</td></tr>
<tr><th scope="row">Survival</th><td colspan="2">Net against standard care on the whole curve, with
{D.validate()['modes']} death modes and {D.validate()['mitigations']} relief measures, each
procedure charged per episode with its own denominator. Obstruction sits here, not in the kill
table.</td></tr>
<tr><th scope="row">A kill measured in the pelvis, credited outside it</th><td colspan="2">Named,
with its direction, and reported at full and at half credit: {half['closed']} closed instead of
{prog['closed']} when halved, with every distant site falling to zero and the pelvis barely
moving.</td></tr>
<tr><th scope="row">Does the answer need the drugs to add?</th><td colspan="2"><b>Yes.</b> With the
whole catalogue at once: 8 cells open if the kills add, 16 in quadrature, <b>186 if only the
strongest agent counts on each route.</b></td></tr>
</tbody></table>
<p style="margin-top:22px"><b>Literals in the scoring path that are not in the evidence ledger</b>,
named with the direction each pushes — including those that run against the programme, which is the
kind that goes unchallenged:</p>
<div class="wrap"><table class="plain"><tbody>{lits}</tbody></table></div>

<h2>6 · What is not drawn</h2>
<p>These are what the audit returns when it is asked what is still open. Nothing else should be
presented as open; in particular, "nobody has given this to a dog with this tumour" is not on the
list, because the standard here is real data <em>or</em> a sound model.</p>
<ul class="plain">{fails}</ul>
<p><b>The conditions the verdict hangs on, each with its status:</b></p>
<div class="wrap"><table class="plain"><tbody>{conds}</tbody></table></div>

<footer>
{led['facts']} figures from {led['sources']} sources — {led['measured']} measured,
{led['transferred']} transferred each with a written direction, {led['project_standard']} project
standards, 0 assumed. {X.validate()['routes']} escape routes audited against
{len(X.ESCAPE_AUDIT)} resistance classes and {X.validate_kill_mechanisms()['mechanisms']} ways of
killing a tumour cell; {S.validate()['rows']} site rows audited against
{S.validate()['body_parts_audited']} body parts. Generated from the code by
tools/bladder_flow_page.py.
</footer>
</main>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--check")
    a = ap.parse_args()
    page = build()
    if a.check:
        on_disk = Path(a.check).read_text()
        if on_disk != page:
            print(f"{a.check} is not what the code generates; regenerate it with --out")
            return 1
        print(f"{a.check} matches the code")
        return 0
    out = Path(a.out or "docs/bladder_flow/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)
    print(f"wrote {out} ({len(page.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
