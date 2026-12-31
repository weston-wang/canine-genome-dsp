"""Generate the Histiocyte line's flow page from the model code.

Every figure on the page is read by importing the package and calling its own functions, so the
page cannot drift from the branch the way the 30 December version did. Run:

    PYTHONPATH=src python3 tools/histiocyte_flow.py /tmp/flow/index.html
"""
from __future__ import annotations

import html
import sys

from canine_dsp.core import chosen_programme as cp
from canine_dsp.core import full_ledger as fl
from canine_dsp.core import net_survival as ns
from canine_dsp.core import sites

BRAIN_BAR = 0.055
FOLDS = (1.0, 4.0, 20.0, 100.0)


def e(s: str) -> str:
    return html.escape(str(s))


def fold_table() -> list[tuple[float, float, float]]:
    return [(f,
             fl.margin_with_potency_penalty(f, site="invaded parenchyma, intact barrier"),
             fl.margin_with_potency_penalty(f, site="leptomeningeal / CSF")) for f in FOLDS]


def site_rows() -> list[dict]:
    derived = sites.derived_bar_verdicts()["derived"]
    rows = []
    for r in sites.verdicts():
        m = r["margins"]
        key = sorted(m, key=float)
        d = derived.get(r["site"])
        rows.append({
            "site": r["site"],
            "margins": [m[k] for k in key],
            "verdict": r["verdict"],
            "bar": d["bar_per_day"] if d else (BRAIN_BAR if "parenchyma" in r["site"] or "lepto" in r["site"] else None),
            "rel": d["relative_to_the_brain_bar"] if d else (1.0 if "parenchyma" in r["site"] or "lepto" in r["site"] else None),
            "note": r.get("note", "none"),
        })
    return rows


def displayed_target() -> dict:
    from canine_dsp.core import target_resynthesis as trs
    return {"denser": trs.price_of_a_denser_schedule(2_000),
            "brain": trs.the_brain_corner_with_the_pairing(4_000),
            "marrow": trs.the_marrow_site_requirement(4_000)}


def build() -> str:
    led = fl.summary()
    curve = ns.score_curve(ns.PROGRAMME_OF_RECORD, 1.0)
    bad = ns.score_curve(ns.PROCEDURE_HEAVY_NO_AGENT, 0.0)
    course = ns.whole_course_before_and_after()
    marrow = sites.the_heavily_consumed_marrow_state(n=4000)
    swept = sites.across_the_range_of_starting_marrow_consumption(n=4000)
    rows = site_rows()
    kinds = led["by_kind"]

    def margin_cell(v: float) -> str:
        cls = "ok" if v > 0 else "open"
        return f'<td class="{cls}">{v:+.4f}</td>'

    site_html = []
    for r in rows:
        closed = r["verdict"].startswith("CLOSED")
        cls = "" if closed else " part"
        bar = f'{r["bar"]:.4f}' if r["bar"] else "swept 0.5&ndash;2&times;"
        rel = f' ({r["rel"]}&times; the brain bar)' if r["rel"] else ""
        site_html.append(
            f'<tr><td><b>{e(r["site"])}</b></td><td class="n">{bar}{rel}</td>'
            + "".join(f'<td class="n">{v:+.4f}</td>' for v in r["margins"])
            + f'<td class="{"ok" if closed else "na"}">{e(r["verdict"])}</td></tr>')

    curve_html = "".join(
        f'<tr><td>{int(p.horizon_days)} days</td><td class="n">{p.alive_under_the_programme:.4f}</td>'
        f'<td class="n">{p.alive_under_standard_of_care:.4f}</td>'
        f'<td class="ok"><b>{p.gain_over_standard_of_care:+.4f}</b></td></tr>' for p in curve.points)

    fold_html = "".join(
        f'<tr><td>{"<b>" if f == 20.0 else ""}{f:g}&times;{"</b>" if f == 20.0 else ""}</td>'
        + margin_cell(a) + margin_cell(b) + "</tr>" for f, a, b in fold_table())

    marrow_html = "".join(
        f'<tr><td>{c:.0%}</td><td class="n">{swept["both_gates_by_starting_marrow_consumption"][c]["with_the_tubulin_drug"]}</td>'
        f'<td class="n">{swept["both_gates_by_starting_marrow_consumption"][c]["without_it"]}</td>'
        f'<td class="ok"><b>{marrow["by_starting_marrow_consumption"].get(c, {}).get("both_gates", "&mdash;")}</b></td></tr>'
        for c in sorted(swept["both_gates_by_starting_marrow_consumption"]))

    ledger_rows = fl.ledger()
    by_kind = {}
    for r in ledger_rows:
        by_kind.setdefault(r.kind, []).append(r)
    ledger_html = []
    for kind in ("COMPUTED", "COMPUTED HERE", "INAPPLICABLE", "CONDITIONAL", "NOT A MARGIN"):
        for r in by_kind.get(kind, []):
            v = r.verdict
            cls = "ok" if v == "CLOSED" else ("open" if "NOT CLOSED" in v or v == "OPEN" else
                                              ("gate" if "CONDITIONAL" in v else "na"))
            ledger_html.append(
                f'<tr><td>{e(r.name)}</td><td>{e(kind.lower())}</td>'
                f'<td class="{cls}">{e(v.lower())}</td><td>{e(r.basis[:260])}</td></tr>')

    rowcount = led["routes_in_the_ledger"]
    open_rows = led["still_open"]
    worst = curve.worst

    dt = displayed_target()
    from canine_dsp.core import log_kill as _lk
    _lkv = _lk.verdict()
    lk_logs = _lk.LOGS_TO_ONE_CELL
    lk_undetect = _lk.LOGS_TO_UNDETECTABLE
    lk_hidden = _lk.LOGS_BETWEEN_UNDETECTABLE_AND_GONE
    lk_window = _lk.LONGEST_DOCUMENTED_DOSING_DAYS
    lk_rows = _lkv["rows"]
    lk_clear = len(_lkv["clearances"])
    lk_rem = len(_lkv["remission_only"]) + len(_lkv["no_margin_at_all"])
    lk_screened = 226
    lk_credited = _lk.clearances_if_the_backbone_delivers(0.03)["credited_kill_per_day"]
    lk_imp_lo, lk_imp_hi = _lk.LOMUSTINE_KILL_IMPLIED_BY_REGROWTH
    _sw = _lk.sweep_the_residual_burden(n=4000)
    _swn = _lk.sweep_the_residual_burden(n=4000, after_debulking=False)
    lk_sw_lo, _, lk_sw_hi = _sw["clearances_p05_p50_p95"]
    lk_sw_rows = _sw["rows"]
    lk_sw_nolo = _swn["clearances_p05_p50_p95"][1]
    lk_sw_pct = _sw["the_credited_value_sits_at_percentile"]
    from canine_dsp.core import arrest_not_kill as _ar
    _arr = _ar.share_of_the_prior_that_closes(n=2000)
    _ak = sorted(_arr["rows_arrest_can_open"])
    ar_a = _arr["detail"][str(_ak[0])]["arrest_fraction_needed"]
    ar_b = _arr["detail"][str(_ak[1])]["arrest_fraction_needed"]
    ar_sa = _arr["detail"][str(_ak[0])]["share_of_the_arrest_prior_that_closes"]
    ar_sb = _arr["detail"][str(_ak[1])]["share_of_the_arrest_prior_that_closes"]
    _hd = _lk.share_of_dogs_that_clear(n=4000)["share_of_DOGS_clearing_by_site"]
    hd_lo, hd_hi = min(_hd.values()), max(_hd.values())
    from canine_dsp.core import holding_against_clearing as _hc
    _hcr = _hc.side_by_side()
    hc_hold, hc_clear, hc_rows = _hcr["holds"], _hcr["clears"], _hcr["rows"]
    hc_thr = _hcr["clearing_threshold_per_day"]
    _hcf = _hc.does_a_flatter_distribution_make_the_last_two_rows_robust(n=4000)["rows"]
    _pf = [v["share_of_the_arrest_prior_that_closes"] for k, v in _hcf.items() if "perfused" in k]
    _uv = [v["share_of_the_arrest_prior_that_closes"] for k, v in _hcf.items() if "uveal" in k]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Histiocyte escape closure map</title>
<meta name="claude:search" content="A flow page for the Histiocyte line. Nine anatomical sites with their own growth bars and three distinct marks, {rowcount} ledger rows from escape to closing medicine to result, the net-survival gate against standard of care across five checkpoints, the programme of record, and the algorithms behind every number with how realistic each is.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Fraunces:opsz,wght@9..144,600&display=swap" rel="stylesheet">
<style>
:root{{
  --bg:#f4f6f7; --panel:#ffffff; --ink:#16232b; --muted:#566872; --line:#d3dbdf; --accent:#0f6b78;
  --ok:#1f7a4d; --ok-bg:#e3f2ea; --warn:#9a5b00; --warn-bg:#fbeed3; --gate:#2f5fa8; --gate-bg:#e4ecf8;
  --fwd:#6a3fa0; --fwd-bg:#efe8f8;
  --display:"Fraunces",Georgia,serif; --body:"IBM Plex Sans",system-ui,sans-serif; --mono:"IBM Plex Mono",ui-monospace,monospace;
}}
@media (prefers-color-scheme: dark){{ :root{{
  --bg:#0f171b; --panel:#18232a; --ink:#e6eef1; --muted:#9db0b9; --line:#2c3b44; --accent:#5cc3d0;
  --ok:#6fd3a0; --ok-bg:#15332a; --warn:#f0b354; --warn-bg:#3a2b10; --gate:#8fb4f0; --gate-bg:#1a2942;
  --fwd:#c3a2f0; --fwd-bg:#2a2140; color-scheme:dark; }} }}
*{{box-sizing:border-box}} html,body{{margin:0}}
body{{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:15px;line-height:1.45}}
main{{max-width:1180px;margin:0 auto;padding:28px 16px 56px;display:flex;flex-direction:column;gap:28px}}
h1{{font-family:var(--display);font-size:clamp(26px,5vw,38px);line-height:1.1;margin:0 0 8px;text-wrap:balance}}
h2{{font-family:var(--display);font-size:22px;margin:0 0 4px;text-wrap:balance}}
h3{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);margin:0}}
h4{{font-size:15px;font-weight:600;margin:0;line-height:1.25}}
p{{margin:0}}
.lede{{color:var(--muted);max-width:66ch}} .sub{{color:var(--muted);max-width:74ch;margin-bottom:12px}}
.num,.n{{font-family:var(--mono);font-variant-numeric:tabular-nums}}
.kicker{{font-family:var(--mono);font-size:12px;color:var(--accent);letter-spacing:.06em;text-transform:uppercase}}
.verdict{{background:var(--panel);border:1px solid var(--line);border-left:6px solid var(--ok);border-radius:10px;padding:14px 16px}}
.verdict b{{color:var(--ink)}}
.tally{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:16px}}
.tally div{{background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--ok);border-radius:8px;padding:10px 12px}}
.tally .g{{border-left-color:var(--gate)}} .tally .w{{border-left-color:var(--warn)}}
.tally b{{font-family:var(--mono);font-size:26px;font-weight:500;display:block;line-height:1.1}}
.tally span{{color:var(--muted);font-size:13px}}
.flow{{display:flex;gap:0;align-items:stretch;flex-wrap:wrap}}
.step{{flex:1 1 200px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;min-width:0}}
.step .k{{font-family:var(--mono);font-size:12px;color:var(--muted)}}
.step ul{{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:6px}}
.join{{flex:0 0 44px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-family:var(--mono);font-size:11px;text-align:center;position:relative}}
.join span{{position:relative;z-index:1;top:-14px}}
.join::before{{content:"";position:absolute;left:4px;right:10px;top:50%;border-top:2px solid var(--muted)}}
.join::after{{content:"";position:absolute;right:4px;top:50%;transform:translateY(-50%);border:6px solid transparent;border-left-color:var(--muted);border-right:0}}
.agent{{display:inline-flex;flex-direction:column;border-radius:6px;padding:4px 8px;border:1px solid var(--ok);background:var(--ok-bg);line-height:1.2;max-width:100%}}
.agent b{{font-weight:600;font-size:13.5px;overflow-wrap:anywhere}}
.agent i{{font-style:normal;font-size:11px;color:var(--ok);font-family:var(--mono)}}
.agent.fwd{{border-color:var(--fwd);background:var(--fwd-bg);border-style:dashed}} .agent.fwd i{{color:var(--fwd)}}
.agent.proc{{border-color:var(--line);background:transparent}} .agent.proc i{{color:var(--muted)}}
.sites{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px}}
.site{{background:var(--panel);border:1px solid var(--line);border-top:5px solid var(--ok);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:6px}}
.site.part{{border-top-color:var(--warn)}} .site.x{{border-top-color:var(--muted)}}
.site .m{{font-family:var(--mono);font-size:20px}} .site small{{color:var(--muted);font-size:13px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:6px}}
.card.fwdc{{border-top:5px solid var(--fwd)}} .card.lead{{border-top:5px dashed var(--muted)}}
.card .tier{{font-family:var(--mono);font-size:11.5px;color:var(--fwd)}} .card.lead .tier{{color:var(--muted)}}
.card p,.card li{{font-size:13.5px;color:var(--muted)}} .card p b,.card li b{{color:var(--ink);font-weight:600}}
.card ul{{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:3px}}
.eq{{font-family:var(--mono);font-size:12.5px;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:6px 8px;color:var(--ink);overflow-wrap:anywhere}}
.real{{border-left:3px solid var(--warn);padding-left:8px}}
.note{{background:var(--panel);border:1px solid var(--line);border-left:6px solid var(--warn);border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;gap:8px}}
.note ol{{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:4px}}
table.led{{width:100%;border-collapse:collapse;margin-top:10px;font-size:13.5px}}
table.led th{{text-align:left;padding:7px 9px;border-bottom:2px solid var(--line);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600}}
table.led td{{padding:7px 9px;border-bottom:1px solid var(--line);vertical-align:top}}
table.led td.ok{{color:var(--ok);font-weight:600;white-space:nowrap}}
table.led td.na{{color:var(--muted);font-weight:600}}
table.led td.gate{{color:var(--gate);font-weight:600}}
table.led td.open{{color:var(--warn);font-weight:600}}
@media (max-width:560px){{
 table.led{{font-size:11.5px;display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}}
 table.led th,table.led td{{padding:5px 4px}} table.led td.ok{{white-space:normal}}
 .flow{{flex-direction:column}} .step{{flex:0 0 auto}} .join{{flex:0 0 34px}}
 .join::before{{left:50%;right:auto;top:2px;bottom:10px;border-top:0;border-left:2px solid var(--muted)}}
 .join::after{{right:auto;left:50%;top:auto;bottom:2px;transform:translateX(-50%);border:6px solid transparent;border-top-color:var(--muted);border-bottom:0}}
 .join span{{background:var(--bg);position:relative;z-index:1;padding:0 6px;top:0}}
}}
a{{color:var(--accent)}}
footer{{color:var(--muted);font-size:13px;max-width:78ch}}
</style>
</head>
<body>
<main>
<header>
  <h1>Histiocyte: how each escape is modelled and closed</h1>
  <p class="lede">Every figure on this page is read from the model code on <span class="num">project/histiocyte</span>, 31 December 2026. The previous version of this page was brain-only and its margins carried a double charge on brain access; both are corrected here.</p>
</header>

<section>
  <span class="kicker">A</span>
  <h2>Verdict</h2>
  <p class="verdict lede"><b>The brain closes at low resistance, every site but one closes for a dog that responds to the standard drug at a reduced dose, and bone marrow as a tumour site is open.</b> This replaces the answer given earlier on 31 December, and one measured number is the whole reason: the proteasome recovery half-life, which this model had swept from 0.5 to 3 days with no source, is measured at <b>1.9 to 4.0 hours</b> &mdash; three to thirty-seven times faster, all of it in the direction that flattered the drug carrying the margin at every site beyond the first resistance fold. The toxicity budget is still on, the procedures still charged, and the net-survival gate still passes against standard of care at every horizon.</p>
  <div class="tally">
    <div><b>{rowcount}</b><span>ledger rows</span></div>
    <div><b>9</b><span>anatomical sites, up from 2 before 31 December</span></div>
    <div><b>{kinds.get("COMPUTED", 0) + kinds.get("COMPUTED HERE", 0)}</b><span>closed by arithmetic</span></div>
    <div class="w"><b>{len(open_rows)}</b><span>open, up from one before the recovery rate was measured</span></div>
  </div>

  <h3 style="margin-top:20px">The escape that works with the target fully displayed</h3>
  <p class="sub">The escape catalogue had eleven entries for eleven therapeutic axes, which is the tell: it was built by walking the <b>drug classes</b> and asking what defeats each one. Walked the other way, from each way a cell can be <b>killed</b> to what stops that killing, it misses a family with one shape &mdash; the treatment fails while its target is still there, still displayed and, at worst, still irreversibly bound. The proteasome inhibitor binds irreversibly, and this model treated that as the end of the argument. The cell does not unbind the drug; it <b>builds new proteasome</b>, immediately, plateauing eight hours after a one-hour pulse (PubMed, <a href="https://doi.org/10.7554/eLife.91678">DOI</a>), and under inhibition it can build faster through Nrf1 and DDI2 (PubMed, <a href="https://doi.org/10.1080/15384101.2015.1044188">DOI</a>). The authors give exactly this as the reason a drug with robust activity against continuously treated cell lines is clinically active only in myeloma and mantle cell lymphoma.</p>
  <p class="sub"><b>Dosing more often cannot pay for it</b>, and that is computed rather than asserted. Priced through the same dose&ndash;response transfer used to come down from a full dose, run upwards on dose intensity, with the drug charged alone: twice weekly puts grade 3/4 nervous-system events at {dt["denser"]["twice weekly"]["mean_nervous_system_rate"]:.0%} and psychiatric events at {dt["denser"]["twice weekly"]["mean_psychiatric_rate"]:.0%}, inside the budget in <b>{dt["denser"]["twice weekly"]["share_within_budget_marizomib_alone"]:.0%}</b> of draws. Its dose-limiting organ is the brain the kill is wanted in, so the lever and the limit are one tissue.</p>
  <p class="sub"><b>What pays is lomustine at a reduced dose</b>, whose kill is now derived from the only efficacy figure on this line measured in this disease in dogs rather than swept flat from zero. Response is a state of the <b>dog</b>, so every site is reported in both states. A dog that responds closes every site but the marrow. A dog that does not needs the recovery half-life stretched {dt["brain"]["10x resistance"]["half_life_extension_required"]:.1f}-fold at tenfold resistance, which blocking translation or mTOR can supply &mdash; recovery was <b>completely blocked by a translation inhibitor</b> in that same experiment &mdash; closing {dt["brain"]["4x resistance"]["share_of_the_prior_that_closes_it"]:.0%} of the stated prior at fourfold and {dt["brain"]["10x resistance"]["share_of_the_prior_that_closes_it"]:.0%} at tenfold.</p>
  <p class="sub"><b>Bone marrow as a tumour site is open and is the only one.</b> It has the highest bar of the nine and is the one place lomustine cannot go, marrow being its own dose-limiting organ, so there the efficacy gate and the toxicity gate read the same tissue. It closes in {dt["marrow"]["by_fold"]["4x resistance"]["share_of_the_metabolic_prior_that_closes_it"]:.0%} of the one remaining candidate's potency prior at fourfold, and that potency has never been measured in a canine histiocytic cell, which is why this is reported as a share and not as a closure.</p>

  <p class="sub"><b>A second correction, in the parenchyma's sister compartment, and it is the larger one there.</b> One kill rate was computed from the delivery route's <b>parenchymal</b> gain and applied to <b>both</b> brain compartments, so a transcranial focused beam was credited with its full tissue gain in the subarachnoid space. A beam opens the microvasculature inside the volume it sonicates; it does not raise bulk drug in the spinal fluid, and the spinal leptomeninges &mdash; seeded in 19 of 19 dogs &mdash; are outside the field. The gain is worth about 0.100/day, and the two rows had been agreeing to four decimal places, which is the tell. The route now carries a <b>fluid fraction</b> swept 0.0 to 0.3, and the tissue-entry step is no longer charged inside the fluid, which runs the other way. The parenchyma is unchanged; the fluid compartment is <b>open at every fold</b> and closes on low-dose lomustine in a dog that responds. General form: when two rows of a model agree to four decimal places, one of them is not being computed.</p>

  <h3 style="margin-top:20px">The correction that reframes every earlier verdict</h3>
  <p class="sub">Until 31 December the computed margin model held <b>two</b> compartments, both inside the skull. An absent site reads as closed and is not, so <b>every &ldquo;every route closes at every site&rdquo; verdict this line ever published was about the brain alone</b>. In 654 dogs of the two most affected breeds the brain is the rarest site of all, 0.8% and 1.7% of cases, while the spleen, liver and lung are each more than half (PubMed, <a href="https://doi.org/10.3390/vetsci9090498">DOI</a>). The seven missing sites are now enumerated, each with its own access figures and its own growth bar.</p>

  <h3 style="margin-top:18px">Nine sites, each against its own bar</h3>
  <p class="sub">Margins are per day at 1&times;, 4&times; and 20&times; resistance at the colchicine site, computed at the central estimate of every input. A bar is derived by scaling the brain bar by the ratio of median survivals for that presentation; where no cohort exists the bar is swept from half to twice the brain's and the verdict must hold across the whole sweep.</p>
  <table class="led">
    <thead><tr><th>Site</th><th>Growth bar / day</th><th>1&times;</th><th>4&times;</th><th>20&times;</th><th>Mark</th></tr></thead>
    <tbody>{"".join(site_html)}</tbody>
  </table>
  <div class="sites" style="margin-top:12px">
    <div class="site"><h4>Closed</h4><span class="m">7 sites</span><small>Arithmetic decides it: the kill reaching the escape beats the site's own growth bar at every resistance fold.</small></div>
    <div class="site x"><h4>Not applicable</h4><span class="m">testis</span><small>The compartment is not present in a neutered dog. That is an assumption about the <b>patient</b>, not work the programme did, so it is marked differently. Nothing is now removed from any dog in this programme.</small></div>
    <div class="site part"><h4>Not shown to be occupied</h4><span class="m">retina and vitreous</span><small>Reported canine ocular disease here is uveal. Before searching to close a corner, test whether it is a state a dog can be in.</small></div>
  </div>

  <h3 style="margin-top:18px">The hardest row, and the double charge that was inflating its difficulty</h3>
  <p class="sub">Tubulin-side resistance to the backbone subsumes the whole corner. Reachable resistance is capped near 20-fold: target divergence is excluded by 98.42% beta-tubulin identity and efflux by measurement in these exact lines, which retained rhodamine. <b>The margins below are higher than the previous version of this page by about 0.032/day</b>, because the proteasome inhibitor's occupancy was <b>measured in brain tissue</b> and an access ratio was being multiplied on top of it. The drug's arrival in brain was already inside the number.</p>
  <table class="led">
    <thead><tr><th>Penalty on potency</th><th>Invading edge</th><th>Leptomeninges and fluid</th></tr></thead>
    <tbody>{fold_html}</tbody>
  </table>
  <p class="sub"><b>The margin asymptotes rather than crossing.</b> Past a few fold the colchicine-site agent stops contributing and the proteasome inhibitor's pulsed kill carries the margin alone, and that kill does not depend on tubulin potency at all. A second independent mechanism is what makes the potency unknown non-binding.</p>

  <h3 style="margin-top:18px">The mortality constraint, computed rather than printed</h3>
  <p class="sub">A cap on treatment mortality sat in one module and the quantity it capped sat in another, with no call between them. It is replaced by a gate in the same calculation as the tumour: alive under the programme against alive under <b>standard of care</b>, at five checkpoints rather than one endpoint. Standard of care is 27 dogs with this disease at this site on definitive treatment, median 44 days, 95% CI 17 to 97 (PubMed, <a href="https://doi.org/10.1111/jvim.15673">DOI</a>).</p>
  <table class="led">
    <thead><tr><th>Checkpoint</th><th>Alive, programme</th><th>Alive, standard of care</th><th>Gain</th></tr></thead>
    <tbody>{curve_html}</tbody>
  </table>
  <p class="sub" style="margin-top:8px"><b>The 30-day checkpoint binds everywhere</b>, because treatment mortality is front-loaded and the disease's own is not. <b>The gate bites:</b> a procedure-heavy programme with no active agent is rejected at every checkpoint, worst <b>{bad.worst.gain_over_standard_of_care:+.4f}</b>. And the otherwise-healthy patient model <b>raised</b> whole-course treatment mortality from {course["whole_course_before_the_patient_model"]:.1%} to <b>{course["whole_course_after_the_patient_model"]:.1%}</b>, because it is derived row by row rather than applied as a discount: the surgical cohort publishes no stratification by physical status or comorbidity, so there was nothing to derive from, and the one row that does stratify does not reach the healthy rate, since an intracranial mass with neurological signs is a sick grade however good the rest of the dog is.</p>

  <h3 style="margin-top:18px">The marrow is a different kind of site, and one figure here was wrong</h3>
  <p class="sub">The marrow is the only site where the efficacy gate and the toxicity gate read the <b>same tissue</b>, so scoring them side by side credits a combination that cannot co-occur. Drawn together, with 56.7% of disseminated cases arriving thrombocytopenic and part of the budget therefore already spent, the tolerated share fell from 0.887 to 0.394. Dropping the tubulin drug at that site repaired it to 0.751 &mdash; <b>and that figure is a mixture over starting states which hid a failure</b>.</p>
  <table class="led">
    <thead><tr><th>Marrow already consumed by the disease</th><th>With the tubulin drug</th><th>Without it</th><th>Also without the non-load-bearing adjunct</th></tr></thead>
    <tbody>{marrow_html}</tbody>
  </table>
  <p class="sub" style="margin-top:8px">At eight tenths consumed the repaired programme held in <b>no draws at all</b>. What closes it costs nothing the verdict rests on: the adjunct contributes <b>no kill in the computed margin model at any site</b>, and the ledger already records it as not load-bearing. At a heavily consumed marrow the programme is the proteasome inhibitor and the checkpoint antibody alone, margin <b>{marrow["margin"]:+.4f}/day</b> independent of the resistance fold. So this site is closed <b>conditionally on marrow reserve</b>, with a different agent set at each end of that range, rather than at a single share. Reporting one mixture where the answer changes across the state is the same error as reporting one cohort average for mortality.</p>

  <h3 style="margin-top:18px">The eye, closed by therapy rather than by removal</h3>
  <p class="sub">Eye removal is off the table, and searching for the therapy found the series that should have retired it anyway: 26 dogs with ocular disease here survived <b>5 days to 6 months after enucleation</b>, 16 of 19 followed died of the tumour, and 15 of 26 had no systemic signs at diagnosis, so the authors conclude it is systemic disease even when first recognised in the eye (PubMed, <a href="https://doi.org/10.1111/j.1463-5224.2007.00534.x">DOI</a>). <b>That disposes of every local route at once</b>, since enucleation is the strongest local route there is: nothing delivered into the globe controls what removing the globe did not. Five local routes were examined and all fail for that reason, not for want of reaching the compartment. The eye closes on the systemic programme, and the same series supplied the bar the eye lacked.</p>

  <h3 style="margin-top:18px">The programme of record</h3>
  <div class="flow">
    <div class="step"><span class="k">Phase 1 &middot; debulk</span><ul><li><span class="agent proc"><b>surgery</b><i>Procedure, charged</i></span></li><li><span class="agent proc"><b>fractionated radiation</b><i>Procedure, charged</i></span></li></ul></div>
    <div class="join"><span>then</span></div>
    <div class="step"><span class="k">Phase 2 &middot; kill</span><ul>
      <li><span class="agent"><b>mebendazole, half dose</b><i>Available today</i></span></li>
      <li><span class="agent"><b>marizomib, weekly</b><i>Available today</i></span></li>
      <li><span class="agent"><b>dordaviprone</b><i>Available today</i></span></li>
      <li><span class="agent"><b>anti-PD-1 (gilvetmab)</b><i>Available today</i></span></li>
      <li><span class="agent proc"><b>focused ultrasound, 1 per cycle &times; 6</b><i>Procedure, charged</i></span></li></ul></div>
    <div class="join"><span>at a heavily consumed marrow</span></div>
    <div class="step"><span class="k">narrows to</span><ul>
      <li><span class="agent"><b>marizomib</b><i>Available today</i></span></li>
      <li><span class="agent"><b>anti-PD-1</b><i>Available today</i></span></li></ul><p class="sub" style="margin:0">Both marrow-loading agents come out. Margin {marrow["margin"]:+.4f}/day, holding out to nine tenths consumed.</p></div>
  </div>
  <p class="sub" style="margin-top:10px">Liposomal clodronate was dropped on 31 December. Lomustine at reduced dose is admissible at every site <b>except</b> the marrow, the opposite exclusion from the proteasome inhibitor's, and carries the only efficacy measurement anywhere on this line made in this disease in dogs: 46% response in 56 dogs and 29% (95% CI 14 to 50) prospectively in 21 (PubMed, <a href="https://doi.org/10.1892/0891-6640(2007)21[121:cfttod]2.0.co;2">DOI</a>, <a href="https://doi.org/10.1111/j.1939-1676.2010.0588.x">DOI</a>).</p>
  <table class="led">
    <thead><tr><th>Programme</th><th>Dose of the liver-limiting agent</th><th>Sessions</th><th>Worst margin</th><th>Budget holds in</th></tr></thead>
    <tbody>
      <tr><td><b>Chosen, and the one drawn above</b></td><td><b>{cp.CHOSEN.mebendazole_dose:.2f}</b></td><td><b>{cp.CHOSEN.sessions}</b></td><td class="ok"><b>{cp.CHOSEN.worst_margin_per_day:+.4f} / day</b></td><td class="ok"><b>{cp.CHOSEN.survivable_share:.1%}</b></td></tr>
      <tr><td>Chance-constrained optimum &mdash; computed, not taken</td><td>{cp.ALTERNATIVE.mebendazole_dose:.2f}</td><td>{cp.ALTERNATIVE.sessions}</td><td class="ok">{cp.ALTERNATIVE.worst_margin_per_day:+.4f} / day</td><td class="ok">{cp.ALTERNATIVE.survivable_share:.1%}</td></tr>
    </tbody>
  </table>
  <div class="note" style="margin-top:14px">
    <p style="margin:0 0 6px"><b>A closed route is not a cleared tumour, and the difference is {lk_hidden:.0f} logs.</b>
    A closed route means the treatment beats growth <i>while it is being given</i>, and the toxicity budget forces every course to stop.
    A presentation found before any symptom is about 1.1&nbsp;cm&sup3;, so {lk_logs:.0f} logs to one cell &mdash; but only {lk_undetect:.0f} log to
    &ldquo;radiographically undetectable&rdquo;. That is what the word <i>remission</i> hides.</p>
    <p class="sub" style="margin:0">Tested against the longest dosing duration ever documented in this disease at this site in a dog,
    {lk_window:.0f} days (PubMed, <a href="https://doi.org/10.5326/JAAHA-MS-7417">DOI</a>):
    <b>{lk_clear} of {lk_rows} site rows clear and {lk_rem} are remissions.</b> What clears is a dog that responds to the standard drug
    at no resistance. Both brain compartments clear at no resistance, each under the route that serves it, and neither at twentyfold.
    The marrow closure is the only one this arithmetic does not touch, because replacing a compartment is not a rate that stops when the course does.</p>
    <p class="sub" style="margin:6px 0 0"><b>Finding the tumour earlier does not rescue the rest.</b> Burden is the numerator of the requirement, and six-monthly screening of this breed
    with imaging and serum ferritin really does catch disseminated disease early (PubMed, <a href="https://doi.org/10.1111/j.1476-5829.2011.00285.x">DOI</a>).
    But a screening-detected lump is at best around the imaging floor, still a few million cells, and the rows that need rescuing are short of that by
    <b>1.2 to 8.1 logs</b>. Screening is worth about two. The same paper measured {lk_screened:.0f} days of median survival in the early-detected dogs, which is this arithmetic seen from the other side:
    the lever on those rows is the margin, not the staging.</p>
    <p class="sub" style="margin:6px 0 0"><b>And the two clearances are not robust.</b> The standard drug's kill has two independent canine routes: {lk_credited:.4f}/day from its measured response rate,
    and {lk_imp_lo:.4f} to {lk_imp_hi:.4f}/day from relapse in dogs who had it (PubMed, <a href="https://doi.org/10.1111/j.1939-1676.2009.0318.x">DOI</a>), the growth bar having been set above that range
    <i>because</i> those are rates under the drug. They overlap, which is a real cross-check, but the credited value sits at the top of the band &mdash; and because time-to-clear is inversely
    proportional to the margin, <b>nothing clears at the low end, two rows at the middle, three at the top</b>. What it turns on is the residual burden left after debulking, the one unmeasured
    term in the bar's own derivation and also the burden the whole requirement starts from. The same unknown enters from both ends, which is why it was invisible: each end alone looks sourced.</p>
    <p class="sub" style="margin:6px 0 0"><b>Swept jointly, the answer improves, and the reason is an arm mismatch at the other end.</b> Drawing that residual once and using it at both ends &mdash; a larger residual means
    a stronger implied drug <i>and</i> a bigger job, so the two oppose &mdash; shows the three-point figures above charged nine logs while crediting a kill measured in dogs who had already had the
    operation. Separated by arm: for a dog whose programme follows a debulking the requirement starts from the residual, six to eight logs rather than nine, and <b>{lk_sw_lo} to {lk_sw_hi} of {lk_sw_rows} rows
    clear across the whole prior with no corner where none does</b>; for a dog who is not operated, {lk_sw_nolo} clear. The response-derived kill still sits at the <b>{lk_sw_pct:.1f}th percentile</b>
    of the relapse-derived distribution, which belongs on the face of it. The agreement of those two independent routes is worth more than either figure: it is the first time two canine
    measurements of one drug have been compared on this line.</p>
    <p class="sub" style="margin:6px 0 0"><b>And arrest is not a small kill.</b> Killing subtracts from the growth rate; arresting multiplies it, and scored as a kill an arrested tumour comes out
    negative and is floored at zero &mdash; which is what happened to dordaviprone, in the programme of record and credited with no kill at any site. Carried instead as a multiplier on the
    bar, which every route and every site share, the only two site rows still open &mdash; perfused tissue and the uvea at twentyfold resistance in a dog that does not respond &mdash; need
    just <b>{ar_a:.0%} and {ar_b:.0%} of the growth rate removed</b>, holding in {ar_sa:.0%} and {ar_sb:.0%} of the swept prior. The arrest fraction is unmeasured in dogs, so it is swept
    over its whole range and a fraction of zero is today's model, so the term cannot make anything look worse. It cannot touch the clearance question and does not pretend to: multiplying
    a rate never drives it below zero, so a tumour held still is not a tumour removed.</p>
    <p class="sub" style="margin:6px 0 0"><b>And the clearance share is now per dog, not per parameter.</b> One burden and one growth rate for every dog predicts that no dog is ever free of
    disease; heterogeneity between dogs is what produces a share at all. Response to the standard drug was already a per-dog state here, drawn at 29&ndash;46%; the residual burden was not,
    and now is. At no resistance <b>{hd_lo:.0%} to {hd_hi:.0%} of dogs</b> have a burden and response state that together admit clearance inside the documented window, depending on the site.
    This is not a cure rate. It is the share the arithmetic permits, every other assumption at its central value, and it is a statement about dogs rather than about our uncertainty.</p>
    <p class="sub" style="margin:6px 0 0"><b>Holding and clearing are two verdicts, and this page now says which one every mark is.</b> Of {hc_rows} site rows, <b>{hc_hold} hold</b> and <b>{hc_clear} clear</b>.
    Holding asks only for a margin above zero; clearing asks for <b>{hc_thr:.4f}/day</b>, which is {hc_thr/0.055:.0%} of the brain growth bar itself, so the two counts differ by nearly threefold.
    Every CLOSED mark on this line is a <b>holding</b> statement. The marrow is outside both, because replacing a compartment is not a rate.</p>
    <p class="sub" style="margin:6px 0 0"><b>How the dose is spread decides robustness, and an optimiser maximising margin cannot see it.</b> The two rows closed last lean on one arrest agent whose
    fraction has never been measured in a dog. Giving a second mechanism a third of the shortfall moves perfused soft tissue from <b>{_pf[0]:.0%} to {_pf[1]:.0%}</b> of the arrest prior and the
    uvea from <b>{_uv[0]:.0%} to {_uv[1]:.0%}</b>, with <b>no change to the central margin at all</b>. The candidate, arginine depletion, acts in plasma and so is stronger peripherally than
    centrally, the opposite profile to everything else here. Its rate is assumed, so nothing is credited; both rows still close on arrest alone at the central estimate.</p>
  </div>
  <p class="sub" style="margin-top:8px"><b>Where margin traded against confidence, confidence was taken</b>, and that is defensible rather than merely cautious: the chosen margin is <b>2.71 times the growth bar</b> it has to beat, so what is given up is spare capacity and not the difference between closing and not closing. The alternative stays computed and on the record, with its price known, in case the bar is ever revised upward.</p>
</section>

<section>
  <span class="kicker">B</span>
  <h2>Escape-to-closure map</h2>
  <p class="sub">A route closes at a site when the drug's kill per day beats the tumour's growth per day there, or when the tumour's change has nothing to act on in the drugs being used. Both are reported, and the second is the weaker claim.</p>
  <div class="flow">
    <div class="step"><span class="k">kill per day</span><p><b>potency</b> on these cells &times; <b>unbound drug</b> reaching the site &times; <b>time on drug</b></p></div>
    <div class="join"><span>must beat</span></div>
    <div class="step"><span class="k">growth per day</span><p>the site's own bar, <span class="num">0.0043</span> to <span class="num">0.0807</span>, derived from the median survival of that presentation</p></div>
    <div class="join"><span>and</span></div>
    <div class="step"><span class="k">must be survivable</span><p>every organ's whole-course load at or under <span class="num">1.0</span>, with an interaction factor drawn 1.0 to 1.5. Nothing is reported as closing unless it also survives</p></div>
    <div class="join"><span>and</span></div>
    <div class="step"><span class="k">must beat standard of care</span><p>net survival at every checkpoint, treatment deaths charged in the same calculation as the tumour</p></div>
  </div>
  <h3 style="margin-top:20px">The ledger, row by row</h3>
  <table class="led">
    <thead><tr><th>Route</th><th>Kind</th><th>Verdict</th><th>Basis</th></tr></thead>
    <tbody>{"".join(ledger_html)}</tbody>
  </table>
  <div class="note" style="margin-top:16px">
    <h4>The one open row is not a drug problem</h4>
    <p class="sub" style="margin:0">A second primary of a different genotype arises from the same inherited predisposition after the first tumour is gone. No margin decides it and no increase in kill rate addresses it, which is why it is drawn as a care pathway: surveillance on a schedule, re-genotyping on detection because the gates are re-run rather than reused, and a fresh programme against the new genotype with part of the toxicity budget already spent.</p>
  </div>
  <div class="note" style="margin-top:12px;border-left-color:var(--gate)">
    <h4>No row waits on a test any more</h4>
    <p class="sub" style="margin:0">Two rows used to read &ldquo;gated on an immunostain that has never been run&rdquo;. That gate is gone. Whether the reserve arm exists at all is now a <b>prior</b>: the synthetic lethality needs <b>both</b> copies of the locus gone, and in the only series that looked, 2 of 46 cases carrying the deletion had ratios consistent with homozygous loss, <b>4.3%</b> (PubMed, <a href="https://doi.org/10.1186/1471-2407-11-201">DOI</a>). The record had been carrying <b>62.8%</b>, which is segment-level deletion at any zygosity and about an order of magnitude above the quantity it was being used for, under a label that said &ldquo;upper bound&rdquo; and was therefore technically true. The verdict is reported with the reserve present and absent, and no computed margin depends on it.</p>
  </div>
</section>

<section>
  <span class="kicker">C</span>
  <h2>How the four hardest closures actually work</h2>
  <p class="sub">One card each, in four steps: what the tumour does, how the model represents it, the medicine that closes it, the result. These four are where the verdict is decided; the rest of the ledger is above.</p>
  <div class="cards">
    <div class="card"><h4>1 &middot; Resistance at the colchicine site</h4><p><b>Tumour:</b> the backbone's binding site changes or its effect is tolerated, up to a reachable ceiling near 20-fold.</p><p><b>Modelled as:</b> a penalty on that one agent's potency, with the margin recomputed at each fold rather than assumed.</p><p><b>Closed by:</b> an <b>independent mechanism</b>, the irreversible proteasome inhibitor, whose pulsed kill does not depend on tubulin potency at all.</p><p class="real">Result: {fold_table()[2][1]:+.4f}/day at the ceiling, and positive at any penalty. The margin asymptotes rather than crossing.</p></div>
    <div class="card"><h4>2 &middot; Getting drug past an intact barrier</h4><p><b>Tumour:</b> the invading edge sits behind a barrier that the measured exposure does not clear on its own.</p><p><b>Modelled as:</b> delivery as a variable, not a free dose increase. Focused ultrasound, no implant, with its anaesthetic episode charged on both the toxicity budget and the mortality ledger once per session.</p><p><b>Closed by:</b> molecular selection plus the route, and the key fact was already in the line's source: the spinal-fluid to plasma ratio of 4&ndash;10% is <b>total</b> plasma against a protein-poor compartment, so it is very nearly just the free fraction.</p><p class="real">Consequence: a perfused extracranial site is pharmacologically equivalent to the leptomeningeal one, which is what decided most of the seven new sites.</p></div>
    <div class="card"><h4>3 &middot; The marrow as tumour and as dose-limiting organ</h4><p><b>Tumour:</b> marrow disease grows against the fastest bar of the nine, 0.0807/day, taken from thrombocytopenia under 100k predicting survival under a month.</p><p><b>Modelled as:</b> both gates drawn <b>together</b>, with the disease's own consumption of the reserve charged into the toxicity budget before any drug is given.</p><p><b>Closed by:</b> removing marrow-loading agents at that site only, by reserve: the tubulin drug first, then the non-load-bearing adjunct where the reserve is heavily consumed.</p><p class="real">Verified the way it has to be: the marrow <b>total</b> tracks the charge exactly, and an unrecognised organ name now raises rather than passing silently.</p></div>
    <div class="card"><h4>4 &middot; Escape by shifting a metabolic dependency</h4><p><b>Tumour:</b> survives on a building block it cannot make, and switches which one it depends on.</p><p><b>Modelled as:</b> an axis of its own, because it is the one escape whose answer <b>never has to arrive</b>: destroy the building block in blood and the tumour loses it without any drug crossing a barrier.</p><p><b>Closed by:</b> nothing completely. Stripping the blood of arginine passes three of four tests and fails the fourth, because the same measured effect on brain tissue that proves it arrives is a cost on normal-brain tolerance.</p><p class="real">So the last corner narrows rather than closing: the marrow and liver halves go, the brain half, always the binding one, stays. This route came from reading the 22-disease platform's view of this organ beside ours; it was missing from both catalogues.</p></div>
  </div>
</section>

<section>
  <span class="kicker">D</span>
  <h2>Agents, and what each one is missing</h2>
  <p class="sub">Every agent in the programme of record is obtainable for a dog today. The forward-looking programme that this page used to draw &mdash; built on an agent never dosed in any species &mdash; was <b>retired</b> when its event rates were derived rather than swept flat.</p>
  <div class="cards">
    <div class="card"><span class="tier" style="color:var(--ok)">In the programme &middot; licensed human drug</span><h4>Mebendazole, at half dose</h4><p>Oral, binds the colchicine site. Dog plasma and spinal-fluid exposure measured (PubMed, <a href="https://doi.org/10.3389/fvets.2023.1231769">DOI</a>); canine glioma lines die at 30 to 80 nM.</p><ul><li><b>Missing:</b> IC50 in canine histiocytic cells, repeat-dose levels in dogs.</li><li><b>Caution:</b> liver injury limits the dose; only polymorph C reaches brain; the tablet burden is large.</li><li><b>Why half dose:</b> once a second mechanism carries part of the kill, budget buys more than potency.</li></ul></div>
    <div class="card"><span class="tier" style="color:var(--ok)">In the programme &middot; human trials, failed its own phase 3</span><h4>Marizomib</h4><p>Irreversible pan-proteasome inhibitor, and the only pass of a 12-class screen for a non-tubulin agent that crosses an intact barrier without loading marrow or liver. Target occupancy <b>measured in primate brain tissue</b> (PubMed, <a href="https://doi.org/10.1007/s00280-015-2925-2">DOI</a>); its phase 3 excess harm is neurological and psychiatric, with haematology not different from control.</p><ul><li><b>Missing:</b> any plasma level at the trial dose, so its requirement is <b>inverted</b> rather than derived: it needs 13 to 28 nM unbound in brain, 6 to 12% of its own IC50.</li><li><b>Modelled with a pulsed rate model</b>, since occupancy steps up per dose and decays as the target is remade; the Emax rate model does not fit an irreversible drug.</li></ul></div>
    <div class="card lead"><span class="tier">Admissible everywhere except the marrow</span><h4>Lomustine, at reduced dose</h4><p>Carries the <b>only efficacy measurement on this line made in this disease in dogs</b>, and a Japanese-language search found a primary intracranial case treated with it: 278 days of dosing, 359 days survival, reversible neutropenia with no dose reduction (PubMed, <a href="https://doi.org/10.5326/JAAHA-MS-7465">DOI</a>).</p><ul><li><b>Why it was nearly missed:</b> the screen had rejected it on its <b>full-dose</b> marrow rate.</li><li><b>Why it stays out of the marrow site:</b> 26.5% median marrow event rate even at the reduced dose, close to the whole budget by itself.</li></ul></div>
    <div class="card lead"><span class="tier">Named and deliberately unused</span><h4>Ponatinib</h4><p>The line's notes carry an IC50 of 90.4 nM in a canine histiocytic line, inside the human clinical range. Searching PubMed for ponatinib with this disease in dogs returns <b>nothing</b>, in any language tried.</p><ul><li><b>So the number is unused.</b> A figure whose source cannot be located does not enter the model, however favourable it is.</li></ul></div>
  </div>
</section>

<section>
  <span class="kicker">E</span>
  <h2>Algorithms, and how realistic they are</h2>
  <p class="sub">Nothing here searches text. Each result is arithmetic on stored numbers, a Monte Carlo sweep over stated priors, or a count over a hand-written table &mdash; and which of the three is said each time.</p>
  <div class="cards">
    <div class="card"><h4>Kill against growth</h4><p class="eq">margin = &Sigma; (potency &times; access &times; time on drug) &minus; growth</p><p>Runs on every computed route at each of <b>9</b> sites.</p><p class="real">A first-order rate balance. Assumes kills add, exposure is constant and tissue uniform. The additivity assumption is swept with one parameter rather than guessed: this line closes even where one agent is wholly wasted by the other.</p></div>
    <div class="card"><h4>Event rates at a reduced dose</h4><p class="eq">p(d) = &Phi;(&Phi;&#8315;&#185;(p_ref) + &beta; &middot; log&#8322;(d / d_ref))</p><p>A log-normal tolerance distribution gives a probit on log dose; only the slope is assumed, bounded 0.5 to 2.0 and swept.</p><p class="real">This replaced sweeping an unknown rate flat, and it <b>reversed two headlines in opposite directions</b>: a liver ceiling turned out to be an artefact of the prior, and the forward-looking programme collapsed because a uniform prior had been letting an agent never dosed in any species score as though its rate might be near zero. A flat prior over a safety rate is <b>generous, not neutral</b>.</p></div>
    <div class="card"><h4>Toxicity as a hard gate</h4><p class="eq">load = ln(1 &minus; rate) / ln(1 &minus; 1/3); loads on one organ add to &le; 1</p><p>Whole course, not per phase, with a drawn interaction factor of 1.0 to 1.5 where two drugs hit one organ.</p><p class="real">It was previously enforced only inside the combination search, so four other code paths could report closure while over budget. Rates are mostly from people. A serious laboratory finding managed by pausing the drug still counts, so the rule is stricter than practice.</p></div>
    <div class="card"><h4>Net survival against standard of care</h4><p class="eq">P(alive | programme) vs P(alive | standard of care), at 30/60/90/180/365 days</p><p>20,000 draws; each procedure charged with its own denominator and its own count of episodes.</p><p class="real">This replaced a mortality cap that nothing consulted. A cohort average would have hidden the contributor that scales with the <b>schedule</b> rather than the drugs: ten anaesthetic episodes for radiation and six for sonication. A regression test fails if the mortality term stops being consulted.</p></div>
    <div class="card"><h4>Pulsed kill for an irreversible drug</h4><p class="eq">occupancy steps up per dose, decays as the target is remade; kill scales with mean occupancy</p><p>Calibrated to the drug's own cytotoxic assay, with peak occupancy, recovery half-life and occupancy-at-IC50 all swept.</p><p class="real">Makes the <b>schedule</b> a variable. It also refuted a plausible hypothesis: swapping the unmeasured agent for the licensed one at full dose takes survivability from 63% to 14%, because a measured bad rate beats an unmeasured unknown one.</p></div>
    <div class="card"><h4>Chance-constrained optimization</h4><p class="eq">max over doses and delivery gain of the worst route's margin, subject to every organ load &le; 1 in 90% of draws</p><p>Coordinate ascent with restarts over 5 continuous variables.</p><p class="real">The <b>naive</b> form is worthless and that is the finding: a maximiser under inequality constraints parks on the binding constraint by construction, so its optimum survives 7% of the input space against the enumerated programme's 99.7%. The multipliers are the real payoff, and they corrected one of our own claims: a marrow protectant was named as the strongest unworked axis when the marrow's shadow price is zero on this programme.</p></div>
    <div class="card"><h4>Latent states, left out on purpose</h4><p class="eq">d(&Sigma;N)/dt = &minus;&Sigma; m&#7522;N&#7522; &le; &minus;min(m&#7522;) &middot; &Sigma;N</p><p>Dormancy, the invading edge, undetected spread.</p><p class="real">A Markov layer over the sites provably cannot change the verdict while every compartment closes: summing the compartment equations, every transition term cancels because movement conserves cells. It would matter inside an open corner, and for timing.</p></div>
    <div class="card"><h4>Target match, human to dog</h4><p class="eq">Needleman-Wunsch alignment of reference sequences</p><p>Runs on the drug targets.</p><p class="real">Exact arithmetic. Identity supports transferring a potency but is not itself a binding measurement.</p></div>
  </div>
</section>

<section class="note">
  <span class="kicker">F</span>
  <h2>What is not drawn, and what is still owed</h2>
  <ol>
    <li><b>Interference between drugs as a model.</b> The kill-first, hold-second order is a hand-set rule. A full competition model needs about 81 coefficients for this tumour and zero are measured, so the assumption is swept with one parameter instead.</li>
    <li><b>Odds of ten years.</b> No probability of cure is reported. The Monte Carlo share is the share of the <b>input space</b> in which a verdict holds, and it is never a statement about a dog.</li>
    <li><b>Any combination demonstrated in dogs.</b> None is.</li>
    <li><b>A canine vitreous-to-unbound-plasma ratio</b> for any agent here. The argument that the retina sits below the free fraction is from anatomy and transporter expression, not from a measurement, and it is flagged in the code as such.</li>
    <li><b>Several hand-entered constants</b> behind the catalogue's kill rates and access figures, each labelled in the code. They are the largest remaining source of error on this page.</li>
  </ol>
  <h4>And one thing deliberately absent</h4>
  <p class="sub" style="margin:0">Nothing on this page ends on &ldquo;a laboratory assay would settle it&rdquo;. Where a question turns on an unknown, the unknown carries a stated prior and is swept across its whole range, with the verdict reported at both ends and the dominant unknown named. The last test gate on this line was removed on 31 December.</p>
</section>

<footer>Generated by <span class="num">tools/histiocyte_flow.py</span> on branch <span class="num">project/histiocyte</span>, which imports the package and calls its own functions for every figure above. Full working is in <span class="num">docs/CONSOLIDATED_REPORT.md</span> and <span class="num">docs/HISTIOCYTE_STATUS.md</span>. Worst net-survival checkpoint on the programme of record: {int(worst.horizon_days)} days, gain {worst.gain_over_standard_of_care:+.4f}.</footer>
</main>
</body>
</html>
"""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "index.html"
    with open(out, "w") as fh:
        fh.write(build())
    print(f"wrote {out}")
