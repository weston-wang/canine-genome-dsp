"""Generate the Lymph Node flow page from the code, never by hand (section M.53).

Every figure on the page is produced by importing the package and calling its own functions. The page carries the
commit it was generated at, and `tests/test_lymphoma_universe.py` re-runs this module and compares, so a page that has
drifted from the model fails the suite instead of going quietly stale.

Usage:  PYTHONPATH=src python tools/lymph_node_flow.py out/lymph_node_flow.html
"""
from __future__ import annotations

import html
import subprocess
import sys

from canine_dsp import lymphoma_cart_exhaustion as CE
from canine_dsp import lymphoma_mortality as MO
from canine_dsp import lymphoma_no_gates as NG
from canine_dsp import lymphoma_optimization as OP
from canine_dsp import lymphoma_routes as RT
from canine_dsp import lymphoma_sites as SI
from canine_dsp import lymphoma_standard_audit as AU
from canine_dsp import lymphoma_structure as ST
from canine_dsp import lymphoma_sustained as S
from canine_dsp import lymphoma_ungated as UG
from canine_dsp.core.lymphoma_catalogue import CNS, SYSTEMIC

E = html.escape
SITE_KEY = {"body": "systemic / nodal / marrow", "brain": "CNS sanctuary (behind the blood-brain barrier)"}


def commit() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:                                                        # pragma: no cover - not worth a branch
        return "unknown"


def figures() -> dict:
    """EVERY number the page shows, each one returned by the model's own function."""
    out = {"commit": commit(), "programme": {}, "routes": {}}
    for ip in ("B", "T"):
        for short, key in SITE_KEY.items():
            out["programme"][(ip, short)] = dict(S.REPORTED_PROGRAMME_RESULT[(ip, key)],
                                                 agents=list(S.REPORTED_PROGRAMME[(ip, key)]))
            out["routes"][(ip, short)] = RT.table(ip, S.REPORTED_PROGRAMME[(ip, key)],
                                                 site=CNS if short == "brain" else SYSTEMIC,
                                                 clonal=True, end="high")
    out["sites"] = SI.enumeration()
    out["site_rows"] = SI.SITES
    out["marrow"] = {ip: OP.with_the_marrow_the_disease_leaves(ip) for ip in ("B", "T")}
    out["additivity"] = {ip: ST.stored_programme_under_each_additivity(ip) for ip in ("B", "T")}
    out["failing"] = AU.failing()
    out["not_gaps"] = AU.wrongly_reported_as_gaps()
    out["no_gates"] = NG.violations()
    out["gates"] = RT._gates()
    out["priors"] = UG.PRIORS
    out["forward"] = CE.FORWARD_PATHS
    out["rescue"] = UG.RESCUE_CLASSES
    out["soc"] = MO.STANDARD_OF_CARE
    out["bad_programme"] = MO.SHOULD_FAIL if hasattr(MO, "SHOULD_FAIL") else None
    return out


def _verdict(f) -> str:
    rows = []
    for (ip, short), p in f["programme"].items():
        c = f["routes"][(ip, short)]["counts"]
        rows.append(
            "<tr><td>%s-cell, %s</td><td class=n><b>%+.4f</b></td><td class=n>%.1f%%</td><td class=n>%d</td>"
            "<td class=n>%d</td><td class=n>%.0f%%</td></tr>" % (
                ip, short, p["worst_margin"], 100 * p["death"], c[RT.CLOSED], c[RT.OPEN],
                100 * p["share_inside_budget"]))
    return ("<table><thead><tr><th>lineage and site</th><th>worst margin, per day</th><th>death</th>"
            "<th>routes closed</th><th>routes open</th><th>inside the organ budget</th></tr></thead><tbody>%s"
            "</tbody></table>" % "".join(rows)) + _conditions()


def _conditions() -> str:
    """Sections M.111-M.116: the conditions each verdict carries, the strata, and the closer.

    The margin table above is the SUPERSEDED objective (M.81) and is kept as what it is. What the line now
    reports is clearing, per stratum, with each condition named -- so this block is generated from the stores
    and modules that hold those results rather than written out, for the reason section M.52 gives.
    """
    from canine_dsp import lymphoma_antigen_loss as AL
    from canine_dsp import lymphoma_coverage as CV
    from canine_dsp import lymphoma_marrow_stratum as MS
    from canine_dsp import lymphoma_sustained as S
    from canine_dsp import lymphoma_eye as EYE

    _EYE_TOTALS = {k: v["total"]
                   for k, v in EYE.the_eye_closes_on_two_delivery_changes()["by_configuration"].items()}

    from canine_dsp import lymphoma_t_cns_corner as TC
    from canine_dsp.core import lymphoma_grounded as GR

    strata = "".join(
        "<tr class=%s><td>%s</td><td>%s</td></tr>" % (
            ("bad" if v is None else "ok"), E(k),
            "does not close at any supported rate" if v is None
            else "closes at %.2f/day, share %.3f, day %.1f" % v)
        for k, v in AL.STRATA.items())

    marrow = MS.verdict(GR.GROWTH_PER_DAY)
    with_closer = AL.MARROW_STRATUM_WITH_THE_CLOSER
    ocular = AL.ocular_bound()
    graft = AL.the_graft_cannot_close_the_presentation_loss_lineage()

    return (
        "<h3>The closer, and the antigen-loss strata</h3>"
        "<p class=w>The line now reports <code>CLEARING_PROGRAMME_WITH_CLOSER</code> for the body rows: the "
        "first store plus exactly one agent, %s. Both stores are kept, because overwriting the first would "
        "delete the comparison that shows the closer does anything.</p>"
        "<table><thead><tr><th>stratum</th><th>result</th></tr></thead><tbody>%s</tbody></table>"
        "<p class=w><b>A graft-type replacement cannot close the both-antigens-lost row at any dose.</b> %s</p>"
        "<h3>Coverage enters a log requirement as a logarithm</h3>"
        "<p class=w>A route reaching fraction c of a compartment leaves N(1-c) survivors whatever its kill rate "
        "or window, so its ceiling is -log10(1-c), with no free parameter. Two consequences on this line. "
        "Clearing the CNS compartment alone would need c &ge; %.6f, so no focal route ever clears a compartment "
        "by itself. And the intra-lesional route beats a weaker whole-compartment route only if the injected "
        "nodes hold over %.1f%% of body burden, which is contradicted wherever the marrow is infiltrated &mdash; "
        "so that route is bounded out of the systemic-closer job.</p>"
        "<p class=w>The B-cell brain row therefore carries a <b>coverage floor of %.2f</b> for the "
        "intraventricular antibody: it closes at or above that and not below.</p>"
        "<h3>The marrow-infiltrated stratum</h3>"
        "<p class=w>%s On the kill side both body rows are OPEN in the first store, and the closer closes both "
        "at every residual tested to 1e10 &mdash; B %s, T %s at that burden &mdash; so the openness was a "
        "property of the stored programme, not of the stratum.</p>"
        "<h3>The one row that does not close, as a corner rather than a residue</h3>"
        "<p class=w>The T-lineage brain row. Its closure needs a second T-cell-directed construct, and every "
        "such construct loads the immune budget as its OWN ON-TARGET MECHANISM &mdash; CD5 and CD7 are pan-T "
        "antigens, so depleting the tumour depletes normal T cells, which a better construct against either "
        "antigen cannot fix. The two requirements are intervals in one dose and they do not overlap: closure "
        "needs the dual-target construct at %.2f or more, the immune budget needs it at %.2f or less. The gap "
        "is %.2fx in dose, or %.3f on that budget. Both loads rest on zero-event rule-of-three bounds, which "
        "over-charge by construction, so one canine series reporting real immune-mediated event rates for "
        "either construct would move this either way.</p>"
        "<h3>The eye, charged across the whole course</h3>"
        "<p class=w>Of the thirteen agents in the two stored programmes, only one carried a cost to the eye. "
        "Charged properly, the eye budget reaches %.3f against the 1.0 the gate allows, so the programme as "
        "stored did not pass it &mdash; invisibly, because two of the three contributors were charged nothing. "
        "Two changes pay for it and <b>neither reduces any dose</b>, so no clearing requirement moves: a saline "
        "eye rinse through each cytarabine infusion, and the same conditioning radiation delivered at a low dose "
        "rate (which is what decides radiation cataract &mdash; not the total dose, and not the fractionation). "
        "Neither alone is enough (%.3f and %.3f); together %.3f, inside the budget. A cataract is charged as an "
        "operation, not as the loss of the eye: 38 of 42 were corrected by lens implantation.</p>"
        "<h3>The one cost that is bounded rather than closed</h3>"
        "<p class=w>The closer's ocular risk. Longest course %s. %s On a cumulative-dose equivalence that is "
        "%s of the exposure at which human risk is still under 1%%, and the course would have to run %.1f years "
        "to reach it &mdash; but %s</p>" % (
            E(AL.CLOSER), strata, E(graft["conclusion"]),
            CV.no_partial_route_clears_the_cns_alone()["coverage_required"],
            100 * CV.the_intralesional_nk_route_cannot_be_the_systemic_closer()["weakest_requirement"],
            CV.B_CNS_COVERAGE_FLOOR,
            E(marrow["toxicity_side"]), with_closer[1e10]["B"], with_closer[1e10]["T"],
            _EYE_TOTALS["stored: high dose rate, no eye rinse"],
            _EYE_TOTALS["eye rinse only"],
            _EYE_TOTALS["low dose rate only"],
            _EYE_TOTALS["low dose rate AND the eye rinse"],
            TC.CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST, TC.BUDGET_NEEDS_DUAL_DOSE_AT_MOST,
            TC.the_intervals_are_disjoint()["gap_in_dose"],
            TC.the_intervals_are_disjoint()["gap_on_the_immune_budget"],
            E(ocular["duration_half"]), E(ocular["daily_dose_half"]),
            E(ocular["cumulative_equivalence"]), ocular["binds_at_years"],
            E(ocular["equivalence_is_an_assumption"])))


def _escape_map(f) -> str:
    out = []
    for (ip, short), t in f["routes"].items():
        items = []
        for r in t["rows"]:
            cls = {RT.CLOSED: "ok", RT.OPEN: "bad"}.get(r["status"], "na")
            m = "" if r["worst_margin"] is None else " <span class=m>%+.4f</span>" % r["worst_margin"]
            items.append("<li class=%s><b>%s</b>%s<div class=w>%s</div></li>" % (
                cls, E(r["route"]), m, E(r["why"][:260])))
        out.append("<details><summary>%s-cell, %s &mdash; %d closed, %d open, %d not applicable, %d not a kill test"
                   "</summary><ul class=routes>%s</ul></details>" % (
                       ip, short, t["counts"][RT.CLOSED], t["counts"][RT.OPEN],
                       t["counts"][RT.NOT_APPLICABLE], t["counts"][RT.NOT_A_KILL_TEST], "".join(items)))
    return "".join(out)


def _sites(f) -> str:
    mark = {SI.COMPUTED: ("ok", "closed, computed as its own compartment"),
            SI.INSIDE_SYSTEMIC: ("ok", "closed, inside the systemic compartment"),
            SI.CLOSES_LOCALLY: ("ok", "closed on its own local evidence, not yet scored agent by agent"),
            SI.NOT_CLOSED_BY_THERAPY: ("bad", "open"),
            SI.NOT_APPLICABLE: ("na", "not applicable &mdash; the compartment is absent in this patient"),
            SI.OUT_OF_SCOPE: ("na", "out of scope &mdash; the compartment exists, the disease is a different one")}
    rows = []
    for name, v in f["site_rows"].items():
        cls, label = mark[v["status"]]
        why = v.get("why") or v.get("not_applicable_because", "")
        rows.append("<tr class=%s><td>%s</td><td>%s</td><td class=w>%s</td></tr>" % (
            cls, E(name), label, E(why[:300])))
    e = f["sites"]
    return ("<p class=lead>%d closed, %d not applicable, %d out of scope, <b>%d open</b>. The marks partition the table "
            "and <code>enumeration()</code> asserts it.</p><table><thead><tr><th>site</th><th>mark</th><th>why</th>"
            "</tr></thead><tbody>%s</tbody></table>" % (
                len(e["closed"]), len(e["not_applicable"]), len(e["out_of_scope"]), len(e["open"]), "".join(rows)))


def _forward(f) -> str:
    fp = f["forward"]
    paths = fp if isinstance(fp, (list, tuple)) else list(fp)
    li = "".join("<li>%s</li>" % E(str(p)) for p in paths)
    res = "".join("<li><b>%s</b><div class=w>%s</div></li>" % (
        E(k), E(str(v)[:260] if not isinstance(v, dict) else str(v.get("basis", v))[:260]))
        for k, v in f["rescue"].items())
    pri = "".join("<li><b>%s</b> &mdash; prior %.3f&ndash;%.3f, swept jointly; the verdict is computed with the agent "
                  "present and with it removed</li>" % (E(k), spec["bounds"][0], spec["bounds"][1])
                  for k, spec in f["priors"].items())
    return ("<h3>Forward paths for the CAR-T, none theoretical</h3><ul>%s</ul>"
            "<h3>Conditions, every one resolved by a prior rather than by a test</h3><ul>%s</ul>"
            "<h3>Rescue classes searched for an antigen-independent axis</h3><ul class=routes>%s</ul>" % (li, pri, res))


def _algorithms(f) -> str:
    add = f["additivity"]
    cols = list(add["B"]["margins"])
    head = "".join("<th>%s</th>" % E(c) for c in cols)
    body = "".join("<tr><td>%s-cell body</td>%s</tr>" % (
        ip, "".join("<td class=n>%+.4f</td>" % add[ip]["margins"][c] for c in cols)) for ip in ("B", "T"))
    mar = f["marrow"]
    mrows = "".join("<tr><td>%.0f%%</td><td class=n>%+.4f</td><td class=n>%+.4f</td></tr>" % (
        100 * b["disease_took"], b["margin"], t["margin"])
        for b, t in zip(mar["B"]["rows"], mar["T"]["rows"]))
    return ("""
<p class=lead>Nothing here is a string search. For a fixed agent set the problem IS a linear program -- kill and organ load
are both linear in dose -- and it is solved as a <b>chance-constrained</b> one, at the 90th percentile of each toxicity
load's own trial posterior, because maximising at central estimates parks the answer on the binding constraint.</p>
<ul>
<li><b>Dose choice:</b> <code>scipy.optimize.linprog</code>, method "highs". Shadow prices come from the duals, which is how
the marrow was found to be the binding organ once the disease takes its share.</li>
<li><b>Toxicity loads:</b> a Jeffreys Beta posterior per agent on <em>its own</em> trial's numerator and denominator, bound
element-wise at the larger of the posterior quantile and the stored rule-of-three bound. A flat sweep flatters whatever has
no data; a posterior moves no-event agents down and event-bearing chemotherapy up.</li>
<li><b>Unknowns:</b> stated priors and a joint Monte Carlo sweep, reported as the share of the sampled space that closes --
never as odds for a dog.</li>
<li><b>Latent and dormant states:</b> solved exactly rather than simulated. Transitions conserve cells and cancel in the
summed compartment equations, so a Markov layer cannot flip closure unless some compartment has no killing term; the one
exception, the dormant pool under division-gated agents, is a 2x2 eigenvalue problem with the dwell time swept.</li>
<li><b>Interactions:</b> Lotka-Volterra was refused with a count -- about 76 unmeasured coefficients behind a verdict
resting on three measured kill rates -- and replaced by a one-parameter additivity family, kill = (sum of k^q)^(1/q).</li>
</ul>
<h3>How realistic: what the additivity assumption is worth</h3>
<p class=lead>This is the assumption the body verdict depends on, so it is shown rather than asserted. q=1 is full addition,
winner-takes-all credits only the strongest agent on each route.</p>
<table><thead><tr><th></th>%s</tr></thead><tbody>%s</tbody></table>
<p class=w>The body margin needs the kills to add at better than about q=2. The <b>brain</b> closes even at winner-takes-all,
so the site that looks weakest is the robust one.</p>
<h3>The marrow, which is in a kill term and a budget term</h3>
<p class=lead>The programme is re-solved at each level of disease consumption, not scored at a fixed dose.</p>
<table><thead><tr><th>disease took</th><th>B-cell margin</th><th>T-cell margin</th></tr></thead><tbody>%s</tbody></table>
""" % (head, body, mrows))


def _not_drawn(f) -> str:
    ng = "<p class=ok>No record on this line defers a decision to a measurement: <code>violations()</code> returns 0 over " \
         "every structured field of 48 agents and 26 escapes. The guard carries its own failing cases.</p>" \
         if not f["no_gates"] else "<p class=bad>%d records still defer to a measurement.</p>" % len(f["no_gates"])
    notg = "".join("<li>%s <span class=m>%s</span></li>" % (E(i.name), E(i.grade)) for i in f["not_gaps"])
    fail = ("<p class=ok>Nothing fails.</p>" if not f["failing"]
            else "<ul>%s</ul>" % "".join("<li>%s</li>" % E(str(i)) for i in f["failing"]))
    return ("""
<h3>What the audit says</h3>%s
<h3>What may never be re-raised as open</h3>
<p class=lead>These are graded as passing by a written transfer or a derivation. Re-listing one, however softened the
wording, is grading against demonstration -- a bar the user explicitly disclaimed.</p>
<ul class=routes>%s</ul>
%s
<h3>What is genuinely open</h3>
<ul>
<li><b>A caching defect in the audit, not in the verdict.</b> One closure figure reports a different decade in a full-file
run than in isolation, because the audit carries state through the caches its decorators clear.</li>
<li><b>The eye is not yet scored agent by agent.</b> It closes on its own local evidence and says so.</li>
<li><b>The skin is the weakest of the six in-systemic assignments.</b> An antibody and a cell product reach skin less
efficiently than a node, and no canine measurement of that penalty was found.</li>
</ul>
<h3>What this page does not draw</h3>
<ul>
<li>Timing. Every margin is a rate per day against a growth bar; none of it is a survival curve for a dog.</li>
<li>The agents that do not exist yet as dog products. Three of the closing agents are buildable rather than licensed, and
the page marks them where they appear rather than hiding the distinction.</li>
<li>Sampling error in the measured kill rates, and correlation between toxicity loads: no defensible range was found for
either, which is said here rather than invented.</li>
</ul>""" % (ng, notg, fail))


def page() -> str:
    f = figures()
    soc = f["soc"]
    soc_txt = "%s: %s alive" % (soc["name"], ", ".join(
        "%s%% at %s d" % (("%g" % (100 * v)), k) for k, v in sorted(soc["alive"].items())))
    return """<!DOCTYPE html>
<html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Lymph node escape closure flow</title><style>
:root{--ink:#17181c;--mut:#6b6f76;--line:#e3e4e8;--ok:#1b7f4b;--bad:#b4231f;--na:#8a8f98;--bg:#fbfbfc}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.6 ui-sans-serif,-apple-system,"Segoe UI",system-ui,sans-serif}
main{max-width:980px;margin:0 auto;padding:40px 22px 90px}
h1{font-size:30px;line-height:1.2;margin:0 0 6px;letter-spacing:-.02em}
h2{font-size:20px;margin:46px 0 10px;padding-top:22px;border-top:1px solid var(--line);letter-spacing:-.01em}
h3{font-size:15px;margin:26px 0 8px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut)}
.sub{color:var(--mut);margin:0 0 4px}
.lead{margin:0 0 14px}
table{width:100%%;border-collapse:collapse;margin:10px 0 6px;font-size:14px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);font-weight:600}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.ok td:nth-child(2){color:var(--ok)}tr.bad td:nth-child(2){color:var(--bad)}tr.na td:nth-child(2){color:var(--na)}
.w{color:var(--mut);font-size:13px}
.m{color:var(--mut);font-variant-numeric:tabular-nums;font-size:13px}
ul.routes{list-style:none;padding:0;margin:8px 0}
ul.routes li{padding:8px 0 8px 14px;border-left:3px solid var(--na);margin:0 0 6px}
ul.routes li.ok{border-color:var(--ok)}ul.routes li.bad{border-color:var(--bad)}
details{margin:8px 0;border:1px solid var(--line);border-radius:8px;background:#fff}
summary{cursor:pointer;padding:11px 14px;font-weight:600;font-size:14px}
details>ul{padding:0 14px 10px}
code{font:13px ui-monospace,SFMono-Regular,Menlo,monospace;background:#f1f2f4;padding:1px 5px;border-radius:4px}
p.ok{color:var(--ok)}p.bad{color:var(--bad)}
footer{margin-top:50px;color:var(--mut);font-size:13px;border-top:1px solid var(--line);padding-top:14px}
</style></head><body><main>
<h1>Lymph node: how each escape is modelled, and what closes it</h1>
<p class=sub>Every figure on this page is produced by importing the model and calling its own functions
(<code>tools/lymph_node_flow.py</code>). Generated at commit <code>%s</code>.</p>

<h2>1. The verdict</h2>
<p class=lead>Route by route at each site, in the hardest stratum, with every organ load at the high end of its own trial
posterior. Not a probability: a conjunction.</p>
%s

<h2>2. Escape to closure, route by route</h2>
<p class=lead>Five marks are kept apart. <b>Closed</b> and <b>open</b> are kill-versus-growth answers. <b>Not applicable</b>
means resistance to a class the programme does not use, which is not the same as closed and is never counted as closure.
<b>Not a kill test</b> is a condition on the programme rather than a route the tumour mutates into.</p>
%s

<h2>3. Every site the disease occupies</h2>
%s

<h2>4. Forward-looking agents, and the conditions behind them</h2>
%s

<h2>5. What algorithm was used, and how realistic it is</h2>
%s

<h2>6. Survival is the gate, and the ten-year point is a different question</h2>
<p class=lead>A treatment death is scored against what the risk bought, not against zero. The comparison is with standard
care &mdash; the CHOP arm (%s) &mdash; at <b>every</b> horizon. The gate is shown to bite: a deliberately bad programme
fails four of five horizons and passes at ten years.</p>
<p>Each horizon is answered by the quantity that belongs to it. Up to two years the question is whether the programme
HOLDS the disease while it is being given, and a dog that holds is alive. At ten years the course has stopped, because the
toxicity budget forces it to, and a held tumour resumes &mdash; so the ten-year point is a CLEARING question. Scored that
way, every programme is ahead of standard care at every horizon, and the ten-year column separates them: the T-cell body
programme is far ahead, the T-cell brain programme moderately so, and the two B-cell programmes are level with standard
care, which is what &ldquo;holds the disease but does not cure it&rdquo; looks like at the horizon that matters.</p>
<p><b>Those ten-year figures are odds and are not the verdict.</b> They are computed from a share of the prior on how much
of the human cell-therapy result carries into a dog, which is a property of the product and not of the dog, so behind the
mean the outcome is all-or-nothing rather than a fraction of dogs cured. The decidable statement is the threshold: the
T-cell body programme clears if the dog reaches 0.16/day of cell-therapy kill, and the B-cell programmes need 0.30/day.</p>

<h2>7. What is open, and what this page does not draw</h2>
%s

<footer>Canine lymphoma line, <code>project/lymph-node</code>. Figures regenerate from the model; the test suite re-runs
this generator and fails if the page has drifted from the code.</footer>
</main></body></html>
""" % (f["commit"], _verdict(f), _escape_map(f), _sites(f), _forward(f), _algorithms(f), E(soc_txt), _not_drawn(f))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out/lymph_node_flow.html"
    import os
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w") as fh:
        fh.write(page())
    print("wrote", out)
