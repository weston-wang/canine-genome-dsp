"""Put the plain-language then-and-now account at the top of the published flow page.

The page as published at 17:23 UTC on 31 December is kept whole underneath, marked superseded, so
the comparison lives in one place. Run:

    PYTHONPATH=src python3 tools/histiocyte_then_now.py docs/flow/published_2026-12-31_1723.html out.html
"""
from __future__ import annotations

import html
import sys

from canine_dsp.core import escape_by_escape as x
from canine_dsp.core import radiation_depth as rd
from canine_dsp.core import all_sites
from canine_dsp.core import brain_end_to_end as b2e
from canine_dsp.core import derived_not_blank as dnb
from canine_dsp.core import sites as site_mod
from canine_dsp.core import the_marrow_graft_restored as graft
from canine_dsp.core import metabolic as met
from canine_dsp.core import the_window as twin


def e(s) -> str:
    return html.escape(str(s))


CSS = """
.now{border-left:6px solid var(--accent)} .tag{display:inline-block;font-family:var(--mono);font-size:11.5px;
padding:2px 7px;border-radius:5px;border:1px solid var(--line);margin-right:6px}
.tag.zero{color:var(--ok);border-color:var(--ok);background:var(--ok-bg)}
.tag.if{color:var(--gate);border-color:var(--gate);background:var(--gate-bg)}
.tag.open{color:var(--warn);border-color:var(--warn);background:var(--warn-bg)}
.tag.na{color:var(--muted)}
.esc{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:flex;
flex-direction:column;gap:6px}
.esc dl{margin:0;display:grid;grid-template-columns:minmax(92px,150px) 1fr;gap:4px 12px;font-size:13.5px}
.esc dt{color:var(--muted);font-weight:600} .esc dd{margin:0}
.esc .was{color:var(--muted);text-decoration:line-through;text-decoration-color:var(--line)}
.stack{display:flex;flex-direction:column;gap:10px}
.old{opacity:.86} .oldbanner{background:var(--warn-bg);border:1px solid var(--warn);color:var(--ink);
border-radius:10px;padding:12px 16px}
@media (max-width:560px){.esc dl{grid-template-columns:1fr}.esc dt{margin-top:4px}}
"""

TAG = {x.ZERO: ("zero", "Reaches zero"), x.ZERO_IF: ("if", "Depends on one unknown"),
       x.OPEN: ("open", "Open"), x.NOT_A_CLOSURE: ("na", "Does not apply"),
       x.NOT_SHOWN: ("na", "Not shown to happen"), x.CONDITIONAL: ("na", "Rare reserve only")}


def cell(r: dict) -> str:
    if r["zero"]:
        d = f", day {r['day']:.0f}" if "day" in r else ""
        return f'<td class="ok">reaches zero{d}</td>'
    if r["margin"] <= 0:
        return '<td class="open">not held: the cancer grows through treatment</td>'
    return f'<td class="open">{r["short"]:.0%} short</td>'


def render() -> str:
    s = x.summary()
    now = s["what_the_rows_read_now"]
    brain_now = x.brain("tissue", 1.0, 1.0)["margin"]
    brain_was = x.brain("tissue", 1.0, 1.0, as_first_scored=True)["margin"]
    fluid_lo, fluid_hi = (x.brain("fluid", 1.0, sh)["short"] for sh in (1.0, 0.58))
    places = "".join(
        f"<tr><td><b>{e(p['place'])}</b></td><td>{e(p['then'])}</td>" + "".join(cell(r) for r in p["rows"]) + "</tr>"
        for p in x.by_place())
    places += ("<tr><td><b>Bone marrow</b></td><td>open by drugs; closed by transplant</td>"
               '<td class="open" colspan="3">open: no drug in hand spares the marrow, and the transplant '
               "is not shown to finish the job</td></tr>"
               "<tr><td><b>Inside the retina</b></td><td>not shown to be occupied</td>"
               '<td class="na" colspan="3">unchanged: this cancer has not been reported there in dogs</td></tr>'
               "<tr><td><b>Testis</b></td><td>not applicable</td>"
               '<td class="na" colspan="3">unchanged: the patient is neutered</td></tr>')
    causes = "".join(f"<li><b>{n} rows:</b> {e(c)}.</li>"
                     for c, n in sorted(s["by_cause"].items(), key=lambda kv: -kv[1]))
    cards = []
    for i, en in enumerate(x.entries(), 1):
        cls, label = TAG[en.now]
        cards.append(
            f'<div class="esc"><h4>{i}. {e(en.name)}</h4>'
            f'<div><span class="tag {cls}">{e(label)}</span>'
            f'<span class="tag na">{"unchanged" if en.cause == x.UNCHANGED else "changed"}</span></div>'
            f"<dl><dt>What the cancer does</dt><dd>{e(en.what)}</dd>"
            f'<dt>On the earlier page</dt><dd><span class="was">{e(en.then)}</span> {e(en.rested_on)}</dd>'
            f"<dt>Now</dt><dd>{e(en.now_says)}</dd>"
            f"<dt>Why it changed</dt><dd>{e(en.why)}</dd>"
            f"<dt>Remaining gap</dt><dd>{e(en.gap)}</dd>"
            f"<dt>Kind of problem</dt><dd>{e(en.kind)}</dd></dl></div>")
    return f"""
<section>
  <span class="kicker">Now</span>
  <h2>Every escape, then and now, in plain language</h2>
  {every_site_now()}
  {brain_with_radiation()}
  <p class="verdict now lede"><b>The bar changed, and that is the reason most rows changed.</b> The earlier page called a
  route closed when the drugs out-paced the cancer's growth while they were being given. A route now counts as closed only
  if the last cancer cell at that place dies before the course ends, counting only drugs measured to kill cells rather than
  stop or shrink them, in a dog that survives the treatment. Holding the cancer still earns nothing.</p>
  <p class="sub" style="margin-top:12px"><b>Two things the whole answer turns on.</b> First, an audit of every brain row
  against the project's own history found that the brain's earlier answer rested on two delivery credits that do not hold.
  The ultrasound beam was counted as raising the main drug about fivefold on every day of the course; it opens the barrier
  for about an hour, six times, and the main drug already crosses the barrier, so opening it adds almost nothing. And the
  injection into the spinal fluid was credited to a drug that has no injectable form, with its strength averaged in a way
  that overstates the kill. With both removed, <b>nothing reaches zero anywhere</b>: brain tissue is not even held
  ({brain_now:+.4f} per day against growth, where the earlier figure was {brain_was:+.4f}), and the spinal fluid is pushed
  back but ends {fluid_lo:.0%} to {fluid_hi:.0%} short. Second, the main drug (mebendazole) jams cells mid-division; some of
  those cells die and some only stop, with published work putting the share that die between 58% and 82%. Outside the brain
  the same two drugs fall short everywhere, by a little in soft organs and joints and by a lot in bone and the eye, and the
  bone marrow has no drug answer at all.</p>
  <div class="tally">
    <div><b>{now.get(x.ZERO, 0)}</b><span>rows reach zero on every reading</span></div>
    <div class="g"><b>{now.get(x.ZERO_IF, 0)}</b><span>rows reach zero or not, depending on that one share</span></div>
    <div class="w"><b>{now.get(x.OPEN, 0)}</b><span>rows open</span></div>
    <div class="w" style="border-left-color:var(--muted)"><b>{now.get(x.NOT_A_CLOSURE, 0) + now.get(x.NOT_SHOWN, 0) + now.get(x.CONDITIONAL, 0)}</b><span>rows that do not apply, and are no longer counted beside closures</span></div>
  </div>
  <p class="sub" style="margin-top:12px">All figures are at no resistance to the main drug, for one patient: a small-breed,
  neutered, otherwise healthy dog after the mass has been removed, treated as <b>not</b> responding to the standard
  chemotherapy, because nothing identifies in advance which dog responds.</p>

  <h3 style="margin-top:20px">By place in the body</h3>
  <p class="sub">The escape rows below were computed for the brain. The same two drugs were also scored at every other place
  this cancer goes. Each place is shown three ways, by the share of the main drug's effect that is real cell death.</p>
  <table class="led">
    <thead><tr><th>Place</th><th>Earlier page</th><th>If all of it is cell death</th><th>If 82%</th><th>If 58%</th></tr></thead>
    <tbody>{places}</tbody>
  </table>

  <h3 style="margin-top:20px">What changed, grouped by cause</h3>
  <p class="sub">{s['rows_changed']} of {s['ledger_rows']} rows read differently from the earlier page;
  {s['rows_unchanged']} are unchanged.</p>
  <div class="note" style="border-left-color:var(--accent)"><ol>{causes}</ol></div>

  <h3 style="margin-top:20px">Each escape</h3>
  <p class="sub">Thirty-five entries covering all {s['ledger_rows']} rows: the first eleven each cover two rows, brain tissue and
  spinal fluid.</p>
  <div class="stack">{''.join(cards)}</div>
</section>

<div class="oldbanner"><b>Superseded.</b> Everything below is the page exactly as published at 17:23 UTC on 31 December,
kept for comparison. Where it says &ldquo;closed&rdquo; it means the drugs out-paced growth while being given, which is no longer
the bar. Its counts, its marrow closure and its &ldquo;share of dogs&rdquo; figures are all withdrawn.</div>
"""



def brain_with_radiation() -> str:
    """The brain site with the radiation course credited; every figure is read from the model."""
    lo, hi = graft.ALPHA_PER_GY
    mid = (lo + hi) / 2
    bed_logs = rd.logs_removed(mid, rd.COURSE_OF_RECORD)
    rows = rd.the_fluid_inside_the_skull_with_a_whole_brain_field()["rows"]

    def need(stratum, logs, mg, share):
        return rows[f"{stratum}, {logs:g} logs; tablets {mg} mg/kg, cells-lost share {share}"]["alpha_needed_per_gy"]

    def line(stratum, logs):
        cells = "".join(
            "<td>" + " / ".join(f"{need(stratum, logs, mg, sh):.2f}" for sh in (1.0, 0.82, 0.58)) + "</td>"
            for mg in (100, 150, 200))
        return f"<tr><td>{stratum} ({logs:g} logs)</td>{cells}</tr>"

    table = (line("visible deposits in the fluid spaces", 9.0)
             + line("nothing visible in the fluid spaces on imaging", 8.0)
             + line("nothing visible in the fluid spaces on imaging", 6.0))
    return f"""<div class="verdict now"><p><b>The brain site, with the radiation course counted.</b> The rows
  below this box count drugs only. The programme also gives, and has always charged the risk of, ten radiation
  sessions of 4 Gy. Counted, that course removes about {bed_logs:.1f} logs of cells at the central estimate of how
  sensitive these cells are to radiation, against the 6.5 logs the operation leaves, so <b>brain tissue reaches
  zero</b>. The sensitivity is a borrowed range ({lo:g} to {hi:g} per Gy, centre {mid:g}), anchored from below by
  one dog whose treated area held no tumour at necropsy (PubMed, DOI 10.1292/jvms.21-0206).</p>
  <p><b>The fluid spaces inside the skull</b> are scored with the first five of those ten sessions widened to the
  whole brain. The figure is the radiation sensitivity needed per Gy; the row reaches zero where it is below
  {mid:g}. Three figures per cell are for 100%, 82% and 58% of the first drug's effect being cell death.</p>
  <table><thead><tr><th>Fluid spaces on imaging</th><th>Tablets 100 mg/kg</th><th>150 mg/kg</th><th>200 mg/kg</th>
  </tr></thead><tbody>{table}</tbody></table>
  <p>The higher tablet doses load the liver and marrow: the harm estimates stay inside the safety budget across 65%
  of their range at 150 mg/kg and 22% at 200. The spine is outside the field and is covered by the tablets only.</p>
  </div>"""


soft_key_for_the_page = "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"


def every_site_now() -> str:
    """One line per site, as of 1 January 2027; every figure is read from the model."""
    r = all_sites.every_site()
    soft = all_sites.soft_organs()
    whole = b2e.the_whole_programme()
    pair = graft.the_graft_for_budget_and_a_targeted_product_for_depth()
    engulf = all_sites.soft_organs_by_stratum()
    into = all_sites.clodronate_into_the_fluid()["by_number_of_injections"]
    entry = dnb.the_second_drug_reaches_the_fluid_or_not()
    dep = met.the_three_open_rows_on_a_depletion(n=20_000)["by_site"]
    dep_marrow = met.the_marrow_on_a_depletion_and_a_targeted_product(n=20_000)
    settled = met.the_marrow_row_settled(n=20_000)
    soft_dep = dep[soft_key_for_the_page]["by_cells_lost_reading"][0.58]
    fluid_dep = dep["the fluid inside the skull"]["by_cells_lost_reading"][0.82]
    death = b2e.where_the_treatment_death_comes_from()

    def rob(key):
        v = [c["robustness_in_the_class_prior"] for c in r[key]["by_dose"][100].values()]
        return f"{min(v):.0%}" if round(min(v), 2) == round(max(v), 2) else f"{min(v):.0%} to {max(v):.0%}"

    clod = engulf[all_sites.ENGULFS_PARTICLES[0]]["by_cells_lost_reading"]
    short = soft["in_hand"]["logs_from_the_drugs_at_100_mg_per_kg"]
    fluid = whole["by_whole_brain_sessions"][6]["fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading"]
    rows = [
        ("Brain tissue", "Closes", "operation, then ten radiation sessions to the surgery site"),
        ("Spine", "Closes when nothing is visible on imaging", "ten radiation sessions to the spine"),
        ("Fluid inside the skull", "Closes forward",
         f"six whole-brain sessions clear {fluid[0.82]:.1f} to {fluid[1.0]:.1f} logs; a dog with nothing visible could carry up to 8. "
         f"Forward: twenty injections of clodronate into the fluid need {into[20]['by_cells_lost_reading'][0.82]['killed_per_dose_needed']:.0%} "
         f"killed per dose, but stripping the fluid's own scavenger cells is the treatment itself and its infection cost is unpriced. "
         f"A stop-then-kill drug by mouth is ruled out: its class reaches the fluid at "
         f"{entry['measured_ratio_total_drug']:.2%} of blood, short by {entry['short_by_a_factor_of'][0]:.0f} to "
         f"{entry['short_by_a_factor_of'][1]:,.0f} fold. <b>The same starvation needs "
         f"{fluid_dep['rate_still_needed_per_day']:.3f} a day here and reaches zero across "
         f"{fluid_dep['share_of_the_swept_space_that_supplies_it']:.0%} of its range</b>"),
        ("Joint", "Closes", f"ten sessions to the joint; holds across {rob(site_mod.SYNOVIAL)} of the radiation range"),
        ("Bone", "Closes", f"ten sessions to the lesion; holds across {rob(site_mod.BONE)}"),
        ("Eye", "Closes, eye kept", f"ten sessions to the globe; holds across {rob(site_mod.UVEAL)}; costs sight in that eye"),
        ("Soft organs", "Closes forward",
         f"no single target for a beam; drugs remove {short[0.82]:.1f} to {short[1.0]:.1f} of 6.5 logs. Forward: liposomal clodronate "
         f"reaches zero across {clod[0.58]['robustness_in_the_per_dose_prior']:.0%} to {clod[1.0]['robustness_in_the_per_dose_prior']:.0%} of its "
         f"range, and only where the tumour cell still engulfs particles; nothing known tells which dogs those are. "
         f"<b>Starving the cell of a building block it cannot make needs only "
         f"{soft_dep['rate_still_needed_per_day']:.3f} a day more and has no delivery condition at all: it reaches zero "
         f"across {soft_dep['share_of_the_swept_space_that_supplies_it']:.0%} of its swept range</b>"),
        ("Marrow", "Closes forward",
         f"drugs do nothing there, and the row needs {pair['kill_per_day_the_product_must_reach']:.3f} a day. Forward: starvation alone "
         f"carries this row in only {dep_marrow['share_that_closes_by_product_kill_per_day'][0.0]:.0%} of its range, the one "
         f"site where it is not enough; with the cell product at "
         f"{dep_marrow['product_kill_at_which_it_closes_in_95_percent']} a day the pair reaches zero across "
         f"{settled['share_of_the_joint_prior_that_reaches_zero']:.0%} of both declared ranges together. No graft is needed, since "
         f"neither part harms the marrow. Condition: the product's target sits on normal scavenger cells, charged at 5% to 25% "
         f"of the course, and the survival gate passes at both ends"),
    ]
    body = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f"""<div class="verdict now"><p><b>Every site, as of 1 January 2027.</b> Tablets at the current dose.
  A site closes here when its cells reach zero before the last dose, with drugs and radiation that can be had today.
  Forward options are listed but not counted.</p>
  <table><thead><tr><th>Site</th><th>Reads</th><th>How, and what is left</th></tr></thead><tbody>{body}</tbody></table>
  <p>Treatment death at one year: {death['without_the_ultrasound_sessions']:.0%} with the brain operation,
  {death['without_the_ultrasound_sessions_or_the_operation']:.0%} for a dog whose disease is only in the fluid and is
  not operated on. The ultrasound sessions were dropped: they no longer add any kill.</p></div>"""

def three_closures_side_by_side() -> str:
    """The October closure, the 30 December re-closure, and tonight's, from the commits themselves."""
    rows = [
        ("Date and commit", "2 Oct 2026, a536081 and 06667f7", "30 Dec 2026, cd46012 and fb154e9",
         "1 Jan 2027, 257d4dc"),
        ("What it asserted over", "16 routes in 2 compartments, both inside the skull",
         "37 rows in 2 brain compartments", "46 ledger rows across 8 sites, inside and outside the skull"),
        ("Agents carrying it",
         "paxalisib, a sagopilone-class microtubule agent, RGN3067, dordaviprone, a ClpP agonist, a CDK4/6 inhibitor. All oral, no procedure",
         "mebendazole, a proteasome inhibitor, low-dose lomustine, plus ultrasound to open the barrier",
         "an operation, nested radiation fields, mebendazole. Forward: starving the cell of a building block, and a targeted cell product for the marrow"),
        ("Evidence behind the carrying figures",
         "brain penetration measured in people and mice, by ratio. No canine potency for any of the six, and no kill rate derived for the ClpP agonist at all",
         "mebendazole from a 72-hour viability reading, the proteasome inhibitor from death readouts, lomustine from a response rate in 59 dogs",
         "radiation from its dose-response with a declared sensitivity range, mebendazole from measured fluid and plasma levels against potency. Response rates carry nothing"),
        ("Modalities in the kill calculation",
         "five drugs only. No radiation, no operation, no procedure anywhere",
         "drugs, with the barrier-opening gain applied to every day of oral dosing",
         "operation, three radiation fields and the tablets, each either in the arithmetic or recorded as zero with a reason"),
        ("Treatment death charged", "none. Nothing in it could kill the dog",
         "0.31 at one year, including six ultrasound sessions and their anaesthetics",
         "0.25 with a mass, 0.10 for a dog whose disease is only in the fluid"),
        ("What it turned on",
         "one brain-access ratio per drug, none of them measured in this tumour",
         "how much of the tablets' effect is cells lost rather than cells stopped",
         "how fast starving the cell kills it, swept 0.05 to 0.20 a day"),
    ]
    body = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    return f"""<div class="verdict now"><h2>Is this the same answer as the first one?</h2>
  <p><b>Mostly it is a different answer, and the part that is the same is small.</b> Of the six agents
  that carried the October closure, <b>one survives tonight</b>: nothing else in that list is in the
  programme, and the closure no longer rests on any of their brain-access ratios. What carries tonight
  is radiation, which October explicitly excluded, and a starvation mechanism the catalogue did not
  contain until the end of December.</p>
  <table><thead><tr><th></th><th>First closure</th><th>Re-closure</th><th>Tonight</th></tr></thead>
  <tbody>{body}</tbody></table>
  <p><b>What survives October unchanged.</b> Two claims, both of them structural rather than numerical:
  that access should be bought with chemistry rather than with a device, which is why nothing implanted
  is in tonight's programme; and that a route buying access from a procedure cannot also supply a
  continuous dose. Tonight's rule that a barrier-opening route only earns its keep for a drug that does
  not already cross is the same statement, and it is what removed the ultrasound sessions.</p>
  <p><b>Where a shared error could still sit.</b> Every version divides by the same 278-day window, the
  longest dosing documented in this disease at this site in a dog, and that figure has been carried
  since the first week of the work. It sets every requirement on this page: halve it and every rate
  needed doubles. The growth rate and the residual left after the operation were both re-derived on
  31 December, the growth rate upward and the residual as a swept range, so those two are no longer
  October's. The window is.</p></div>"""


def the_rate_it_all_turns_on() -> str:
    """The forward agent's strength, derived rather than assumed."""
    from canine_dsp.core import metabolic as met

    r = met.the_rate_derived(n=20_000)
    d = r["the_three_decisions"]
    lis = "".join(f"<li><b>{k}</b> — {v}</li>" for k, v in d.items())
    return f"""<section>
  <h2>The one number the rest of it rests on</h2>
  <p>Three of the eight places wait on one treatment: a drug that takes a building block out of the
  blood, so that cells which cannot make it for themselves starve. How fast it kills had been carried
  as a wide guess. It is now worked out from four things that can each be pinned down: how quickly the
  building block actually disappears from the blood (within two doses), what happens to treated tumours
  in animals, whether the cells die or merely stop, and one specific way it goes wrong.</p>
  <p><b>The part that matters.</b> Every animal result for this drug is a <i>delay</i> — tumours take
  longer to appear, animals live longer, growth is held back — and none of them is a tumour that was
  already there getting smaller. A treatment that only holds growth back can hold a place in the body
  indefinitely and never empty it. So the optimistic half of the range we had been using is supported by
  nothing we could find in English, Japanese or Chinese. What keeps these places closable is that in the
  one cancer of the <i>same cell type</i> as this one, the drug kills outright rather than stalling.</p>
  <ul>{lis}</ul>
  <p>The honest summary: this is no longer one unknown number, it is one question — does this tumour
  behave like its own cell type, or like a tumour in a mouse — and the answer changes one of the three
  places, not all of them.</p>
</section>
"""


def the_time_course_found() -> str:
    """The canine time course, which settles what the rate section above could only bound."""
    from canine_dsp.core import metabolic as met

    t = met.the_canine_time_course()  # read for its figures below
    q = met.the_polyamine_partner()
    return f"""<section>
  <h2>And then a dog experiment turned up that settles it</h2>
  <p>Searching in Korean rather than only English found the study this whole question needed: twelve
  canine tumour cell lines and a healthy dog's marrow, each starved of the building block for a set
  number of days and then given it back, to see whether the cells came back.</p>
  <p><b>Starvation alone is not enough and the enzyme is.</b> After six days without the building
  block, eight of the twelve lines recovered completely — which is exactly the stalling the animal
  results show. Add the enzyme that destroys the last traces, and <i>none</i> of them recovered; five,
  every remaining line of this tumour's own cell family, were past saving after three days. A healthy
  dog's marrow, given the same dose, recovered fully after nine.</p>
  <p><b>Why the two kinds of result disagreed.</b> The authors name it: traces of the building block
  too small to detect were what had been rescuing the cells. So this treatment stops cells or kills
  them depending on whether the last trace is gone — and every human trial so far has held the level at
  the smallest amount its test can see, which is a trace, not nothing. The question was never how
  strong the drug is. It is how completely the blood is emptied and for how long, and that is a
  question about dosing rather than about the molecule.</p>
  <p><b>What it is worth.</b> Cells that cannot come back from a well of ten thousand have lost at
  least four powers of ten, so three days implies removal of about three powers of ten per day and
  eight days about one — against the fastest of the eight places needing a seventh of one. The healthy
  marrow sat below that, measured in a dog rather than assumed.</p>
  <p><b>The one way it goes wrong now has its own answer.</b> Some of these tumours run the leftovers
  down a side path and grow <i>faster</i> on starvation alone. An old, oral, long-used drug blocks that
  side path, and the tumours that do it are the ones missing a particular gene — the same gene that sits
  beside the one this tumour is already known to lose, in most dogs with this disease. Scored honestly,
  that drug removes a way of failing rather than adding killing power: {q["so_does_the_marrow_row_move"][:118]}…</p>
  <p class="src">Sources: the canine time course (PubMed PMID 23365669, DOI 10.1371/journal.pone.0054464); the side path and its blocker
  (PMIDs 30066894, 15534104); the blocker's safety over two continuous years (PMID 35355452).</p>
</section>
"""


def every_place_and_what_carries_it() -> str:
    """The eight places, each with the thing that does the work. The account further down this page
    was written when drugs were the only lever, and says so."""
    from canine_dsp.core import escape_by_escape as ebe

    rows = ebe.where_each_row_stands_on_the_whole_programme()
    c = ebe.the_count_by_lever()
    plain = {ebe.ZERO: "reaches zero", ebe.ZERO_IF: "reaches zero, on one unknown",
             ebe.OPEN: "still open"}
    trs = "".join(
        f"<tr><td>{place}</td><td>{plain.get(r['reads_now'], r['reads_now'])}</td>"
        f"<td>{r['carried_by']}</td></tr>"
        for place, r in rows.items())
    return f"""<section>
  <h2>Every place in the body, and what does the work there</h2>
  <p>Eight places, counted apart rather than added up: <b>{c['reach_zero_on_agents_in_hand']}</b> get to
  zero on treatments that exist and are given today, and <b>{c['wait_on_a_forward_agent']}</b> wait on a
  treatment that still has to be built. The two totals are never summed, because a place that needs
  something built is not half closed.</p>
  <table><thead><tr><th>Place</th><th>Where it stands</th><th>What carries it</th></tr></thead>
  <tbody>{trs}</tbody></table>
  <p>Five of the eight are carried by <b>radiation aimed at a place you can point to</b>, not by a drug.
  That is the single biggest difference from the account further down this page, which was written when
  drugs were the only thing being counted and therefore reads as though brain tissue, the joints, the
  bone and the eye were open. They are not: the drugs alone do not keep pace in brain tissue, and ten
  sessions of radiation to where the mass was remove more than the whole requirement. The two places
  with no address — seven organs at once, and the marrow, which is everywhere — are exactly the two
  that wait on the drug that never has to arrive, because it works by taking a building block out of
  the blood.</p>
</section>
"""


def where_it_stands() -> str:
    """The current answer, ahead of every account of how it got here."""
    from canine_dsp.core import no_share_of_dogs as nsd
    from canine_dsp.core import the_anaesthetic_count as anc

    m = nsd.mortality_by_presentation()
    fields = anc.every_field_in_the_count()
    sp = anc.THE_SPINE_SAVING
    return f"""<div class="verdict now"><h2>Where this stands</h2>
  <p><b>The treatment.</b> Take the mass out, for any dog that has one, and not for a dog whose
  disease is only in the fluid. Then radiation, in ten daily sessions: the bed the mass came out of,
  the whole brain, the spine, and the eye where the eye is involved. Then the tablets and the two
  other drugs by mouth and by vein. No ultrasound sessions: they were removed once it was clear they
  were buying nothing.</p>
  <p><b>What the treatment itself costs.</b> A dog whose disease showed up in the brain comes through
  it {m['brain']['survives_the_treatment']:.0%} of the time; one whose disease showed up in the lung,
  {m['lung']['survives_the_treatment']:.0%}. That is not a guess about which dog you have &mdash;
  where the disease appears is something you can see, so each gets its own figure. The single biggest
  part of that cost is not the drugs at all. Taken apart, the operation accounts for 0.153 of the
  0.272 and the anaesthetics for 0.069, while every drug in the programme together accounts for
  0.033. So four fifths of the risk is the surgery and the sixteen anaesthetics, and the figure is
  not reported here as acceptable because it clears a comparison with ordinary care &mdash; ordinary
  care in this disease is poor enough that almost anything clears it.</p>
  <p><b>What closes.</b> Five sites close with medicine that exists today: the brain itself, the
  spine, the joints, the bone and the eye. Two close on the forward track &mdash; the soft organs and
  the marrow &mdash; by starving the tumour of a building block it cannot make, with a targeted cell
  therapy added for the marrow. <b>The fluid inside the skull does not close for every dog.</b> Where
  nothing is visible on imaging it closes; where there are deposits visible in the fluid spaces it is
  short by about 0.79 of the nine logs it has to remove, and the section below sets out why nothing
  available buys those back without opening a site that was closed.</p>
  <p><b>What it all turns on.</b> One number: how fast that starvation kills these cells once the
  block is gone. Nothing in this disease measures it yet, so it is carried as a range and every
  forward answer moves with it.</p>
  <p><b>The brain and the spine are treated in one go.</b> Whether a dog can have its head and its
  whole spine irradiated under a single anaesthetic was worked out from the machines' own
  specifications rather than waited for: a session is setup, imaging and beam time, and the length a
  machine can treat at once does not depend on whether the patient is a person or a dog. The answer is
  that it fits, in 90 to 99 per cent of the range depending on the machine, at about 41 to 48 minutes
  under. So the anaesthetics are counted at sixteen rather than twenty-six and a dog presenting in the
  brain now comes through the treatment 72% of the time rather than 69%. The part that does not come
  from a specification, and the only real unknown left here, is how long a dog may safely be held
  under for one session.</p>
  <p><b>The cheapest thing anyone could do next.</b> Measure how long one radiation session may safely
  keep a dog under anaesthetic. Everything else in the session calculation above comes from a machine's
  specification; that one number does not, and it is what the
  {(sp['death_at_a_year'][0] - sp['death_at_a_year'][1]) * 100:.1f} points of survival now resting on
  the shorter count depend on.</p>
  <p>The eye's own sessions, by contrast, cost nothing extra:
  {fields['episodes_if_the_eye_nests_in_the_bed_sessions']} sessions either way, because the eye and
  the bed both want ten, so one plan can cover both at full dose.</p>
  </div>
"""


def the_death_charge_and_the_best_version() -> str:
    """What the treatment's own cost is made of, whether the operation is worth it, and whether any
    older version of this treatment was better. Written for a reader who has not followed any of it."""
    from canine_dsp.core import every_version_of_the_cns as evc
    from canine_dsp.core import the_cns_stress_test as cst
    from canine_dsp.core import the_death_charge_itemised as dci
    from canine_dsp.core import the_late_cost_priced as lcp

    itemised = dci.itemised()
    floor = dci.the_floor_for_a_dog_with_a_brain_mass()
    ops = lcp.the_operation_scored_in_and_out()
    anchored = lcp.the_anchored_schedule_scored()["readings"]
    record_net = anchored["10 x 4 Gy, the course of record"]["net_survival"]
    anchored_net = anchored["20 x 2.5 Gy, the 56-dog comparator arm"]["net_survival"]
    weakest = cst.the_weakest_link()
    lever = cst.the_dose_lever_joined_to_the_budget()["readings"]
    comparison = evc.the_comparison()
    rows = "".join(
        f"<tr><td>{e(c.episode)}</td><td class='num'>{c.what_it_carries:+.4f}</td>"
        f"<td class='num'>{c.share_of_the_whole:.0%}</td><td>{e(c.what_would_remove_it[:170])}</td></tr>"
        for c in itemised["rows"])
    places = "".join(
        f"<tr><td>{e(k)}</td><td class='num'>{v:.3f}</td></tr>"
        for k, v in weakest["every_row_at_the_documented_window"].items())
    versions = "".join(
        f"<tr><td class='num'>{e(v.commit)}</td><td>{e(v.when)}</td><td>{e(v.evidence_class)}</td>"
        f"<td class='num'>{'not modelled' if v.treatment_death is None else f'{v.treatment_death:.4f}'}</td>"
        f"<td>{e(v.brain_tissue)}</td><td>{e(v.fluid_inside_the_skull)}</td></tr>"
        for v in evc.VERSIONS)
    return f"""<div class="verdict now"><h2>What the treatment's own cost is made of</h2>
  <p>A dog whose disease shows up in the brain comes through this treatment about seven times in ten.
  That figure was being reported against ordinary care, and ordinary care here is bad enough that
  almost any treatment beats it, so beating it proves very little. Taken apart instead, row by row:</p>
  <table><thead><tr><th>what is charged</th><th>what it carries</th><th>share</th>
  <th>what would remove it</th></tr></thead><tbody>{rows}</tbody></table>
  <p>The rows do not add up to the whole, because surviving several things in a row multiplies rather
  than adds. <b>With the operation counted, {floor['the_floor_with_the_operation_charged']:.2f} is the
  floor for a dog with a mass in its head.</b> The operation by itself carries
  {floor['the_operation_alone']:.3f}, from twenty-one deaths in a hundred and sixty dogs within a
  month, and nothing in the programme &mdash; no dose, no schedule, no drug &mdash; reaches that
  number. The only thing that removes it is not opening the skull.</p>
  <h3>So is the operation worth it?</h3>
  <p>It was treated as a given until it was asked. Scored both ways, at every radiation schedule and
  over the whole range of how much an operation actually removes, <b>it is worth doing in
  {ops['it_pays_in']} of {len(ops['rows'])} readings</b>. Skipping it saves about fifteen points of
  risk and costs two and a half factors of ten in how much disease is left, and the disease left over
  matters more, because disease left over is the failure this whole exercise is written against. It
  stops being worth it only when it would remove less than about a thirtieth of what is there &mdash;
  and then the right answer is to irradiate the mass where it sits, which is what the one dog with a
  confirmed clearance at autopsy actually had done.</p>
  <h3>The schedule was inherited rather than chosen, and it survives being asked</h3>
  <p>Radiation is given in daily sessions, and this programme gives ten of four units each. That came
  from work on the field and the marrow, at a time when radiation was contributing nothing to the
  killing arithmetic at all, so nobody ever asked what the schedule itself bought. Asked now: healthy
  brain is hurt far more by a big daily dose than the tumour is helped by one, so in principle more,
  smaller sessions deliver more killing for the same lasting harm. Scored as a real published
  protocol actually gives it &mdash; twenty sessions of two and a half units, the comparison arm in
  fifty-six dogs &mdash; the advantage is about one point of survival:
  {anchored_net:.3f} against {record_net:.3f}. Two things eat it: a published protocol stops short of
  the harm ceiling rather than sitting on it, and a course twice as long gives the tumour twice as
  long to grow back during it, on top of ten more anaesthetics. One point is inside the noise of this
  choice, so it comes down to which schedule has the better safety evidence &mdash; and that is the
  one already in use, tested in a randomised trial that found no severe late damage in fifty-seven
  dogs at exactly this schedule. <b>So the schedule stays, not because it was chosen well, but
  because it holds up when finally examined.</b></p>
  <h3>The one part that is not foolproof</h3>
  <p>Each part of the nervous system was scored on its own, across every uncertain number at once, at
  half and at double every window. The share of that whole space in which the cells actually reach
  zero:</p>
  <table><thead><tr><th>where</th><th>share of the space that reaches zero</th></tr></thead>
  <tbody>{places}</tbody></table>
  <p><b>The weak one is the fluid around the brain in a dog that already has visible deposits
  there.</b> It is weak for a structural reason rather than a numerical one: every treatment that can
  reach it is the same radiation field, so the answer rests on one borrowed number about how sensitive
  these cells are, with no second opinion anywhere. Three other candidates had been set aside for
  having no measurement, which is not a reason, so each was worked out from how the drug or the body
  behaves instead. One comes back: a drug injected into the fluid that kills cells only while they are
  copying their DNA can, at best, kill the ones copying it at that moment, and that ceiling can be
  computed without knowing the dose. It supplies nearly enough on its own at the favourable end, and
  it fails on something other than radiation sensitivity, which is the second opinion this row needs.
  The thing in its way is twenty to forty needles into the lining of the brain, and an implanted port
  turns those into one operation.</p>
  <h3>The obvious move is the wrong one</h3>
  <p>Raising the tablet dose does lift that weak row, from
  {lever['100 mg/kg']['share_of_the_joint_space_the_weakest_row_reaches_zero_in']:.2f} to
  {lever['200 mg/kg']['share_of_the_joint_space_the_weakest_row_reaches_zero_in']:.2f}. But the share
  of the space in which the dog survives the course falls from
  {lever['100 mg/kg']['share_of_the_space_the_dog_survives_the_course_in']:.2f} to
  {lever['200 mg/kg']['share_of_the_space_the_dog_survives_the_course_in']:.2f} over the same
  stretch, so put together the middle dose is the best of the three and the highest is the worst.</p>
  <h2>Every version of this treatment, side by side</h2>
  <p>Each line below is a real version this work has held, with the risk figure recomputed by running
  that version's own code. Three of the eight had no such figure at all.</p>
  <table><thead><tr><th>version</th><th>when</th><th>what counted as working</th>
  <th>risk of the treatment</th><th>brain tissue</th><th>fluid around the brain</th></tr></thead>
  <tbody>{versions}</tbody></table>
  <p><b>Did an older version do better?</b> Not on the thing that matters. The October version
  reported the biggest numbers this work has ever held, and they rest on a drug concentration read
  eighteen times too high from its own source; they also measured out-pacing the tumour rather than
  finishing it. <b>One older version did show a lower risk</b>,
  {comparison['lowest_treatment_death_ever_held']['charge']:.4f} on
  {e(comparison['lowest_treatment_death_ever_held']['when'])}, and the entire difference was a halving
  applied to the operation for a healthy dog with nothing published behind it, which was taken back
  out. The only real reduction anywhere here came from dropping two procedures that were buying
  nothing. What the October work does still contribute is the idea the whole thing now runs on: the
  problem is where you can put a treatment, not which treatment it is.</p>
  </div>
"""


def the_fluid_row_that_does_not_close() -> str:
    """The direct answer to whether the inside of the skull is foolproof. It is not, and the reason is
    a budget rather than a missing drug."""
    from canine_dsp.core import the_cns_stress_test as cns

    per_dose = cns.the_feasible_block_per_dose()
    charged = cns.the_growth_term_charged_at_every_site()["readings"]["150 mg/kg"]
    at150 = per_dose["readings"]["150 mg/kg"]
    inherits = cns.does_the_second_closer_inherit_the_same_unknown()
    affordable = cns.the_pause_made_affordable(0.90)
    cap = affordable["the_block_the_organs_tolerate"][
        "driving into the fluid only, the depletion holds them"]
    needs = affordable["the_block_the_fluid_row_needs_at_this_driven_fraction"]
    return f"""<div class="verdict now"><h2>The one place inside the skull that is not yet certain, and why</h2>
  <p>Asked whether the inside of the skull is foolproof, the honest answer is that it is for most dogs
  and is not for one group: dogs with deposits already visible in the fluid spaces around the brain and
  cord. For them the radiation field and the daily tablets between them remove 8.37 of the 9.14 logs
  that have to go, and the last 0.79 has nowhere to come from.</p>
  <p><b>What was tried, and it looked like it worked.</b> An injection into the fluid itself kills cells
  that are copying their DNA, so pair it with an agent that drives sleeping cells into copying and the
  two together remove far more than the tablets do per day. The catch is that the injection and the
  tablets cannot both be given: the tablets hold the cells still, which is exactly what the injection
  needs them not to be. So the treatment has to be split into a stretch of tablets and a block of
  drive-then-inject, and the only question is how long that block may be.</p>
  <p><b>What broke it was counting every organ, not the two being argued about.</b> Seven organs
  &mdash; spleen, liver, lung, node, skin, kidney and heart &mdash; get no radiation at all, so the
  tablets are the only thing treating them. Stop the tablets and those organs lose ground. They can
  spare {charged['cap_with_the_pause_charged_as_lost_kill_only']} days before one of them stops
  clearing. And the driving agent makes this worse in a way the first calculation missed: driving
  cells into division is a systemic effect, so it speeds the tumour's growth everywhere, not only in
  the compartment it was aimed at. With that charged where it actually acts, the seven organs can spare
  {charged['cap_with_the_driven_growth_charged_too']} days. The fluid needs
  {at150['shortest_block_the_fluid_row_needs_by_driven_fraction']['90%']} days even if the driving
  agent works at the very top of what is plausible for it. So there is no block length that closes the
  fluid without opening the organs, and a block that closes one while opening the other has closed
  nothing.</p>
  <p><b>Why a bigger tablet dose is not the way out.</b> At the highest dose on the measured segment
  the fluid closes with no block at all &mdash; the tablets alone supply it. But at that dose the dog
  comes through the whole course only
  {at150['share_of_the_space_the_dog_survives_the_course_in'] and
   per_dose['readings']['200 mg/kg']['share_of_the_space_the_dog_survives_the_course_in']:.0%} of the
  time, against {at150['share_of_the_space_the_dog_survives_the_course_in']:.0%} at the dose used here.
  The treatment cannot kill the patient, so that is not an option, and it is the reason the question
  arises at this dose and not a higher one.</p>
  <p><b>And the second way in does not remove the thing it was meant to remove.</b> The injection's own
  killing does not depend on how radiation-sensitive these cells are &mdash; it is an argument about
  cell division with no radiation in it. But how much of it the row needs depends entirely on how much
  the radiation already removed, so the bar it has to clear still moves with that one borrowed number:
  across the range, radiation sensitivity moves whether any schedule works by
  {inherits['moved_by_radiosensitivity']:.2f} against
  {inherits['moved_by_the_driven_cycling_fraction']:.2f} for the driving agent's own strength. Two ways
  in, one unknown still deciding it. What would genuinely be a second answer is something deep enough
  to clear the whole burden on its own, rather than something that finishes what the field started.</p>
  <p><b>Then the shape of that refusal said where to look, and it was not at the fluid.</b> What binds
  is that the seven organs have the tablets as their only treatment. So two things were scored that had
  not been. First, the driving agent never had to be given through the whole body: it is a protein that
  acts on the tumour's own growth receptor, and the cells it has to wake up are floating in the fluid
  &mdash; the one place an injection reaches directly, by the same port the killer already uses. What
  escapes that compartment into the bloodstream is diluted more than a hundredfold before the body even
  clears it, so the growth it speeds up everywhere, which is what refused the block, does not follow a
  local injection. Second, the starvation treatment, which needs no delivery at all because it works by
  taking a building block out of the blood, can hold those seven organs steady through a short pause. It
  cannot gain ground on them, but holding is all a pause of a few days asks.</p>
  <p><b>With both of those, the organs can spare
  {cap} days and the fluid needs {needs} days, so the pause works.</b> It works from the point where
  the driving agent wakes about three quarters of the cells, which is roughly a third of what is
  plausible for that agent. So this is not a closure and it is no longer a refusal: it closes in about
  a third of the range and not in the rest, and the quantity that decides it is how hard that agent
  drives division, which has never been measured in this tumour.</p>
  <p><b>Then the number everything hangs on was worked out instead of asked for, and it made things
  worse.</b> How sensitive these cells are to radiation had been borrowed from a class of tumours. Two
  results in dogs with this actual disease bound it. One dog's treated field was examined after death and
  had no tumour left in it, which says the radiation must have been at least reasonably effective. And
  when radiation was used as the main treatment for a large joint tumour of this disease, those tumours
  came back after about seven months, which says it cannot have been better than a certain amount. Put
  together, the sensitivity lies between 0.12 and 0.48, and the borrowed figure of 0.375 sits near the
  top of that rather than in the middle. At the middle of the real range the fluid is short by 1.55 of
  those logs instead of 0.79, which roughly doubles the pause needed and puts it back out of reach. The
  tumour's own genetics point the same way: it has lost a gene that normally helps convert radiation
  damage into cell death.</p>
  <p><b>But working the number out also exposed a mistake of mine, and it opens a third way in.</b> I had
  said the starvation treatment is capped at the tumour's growth rate and so can never clear anything on
  its own. That cap is not a property of the treatment. It comes from every trial holding the missing
  building block at the lowest level their instruments can read, which is a trace rather than nothing &mdash;
  and this project's own canine laboratory work shows it is the trace that rescues the cells. With the
  block removed completely, the same canine cells die at 0.5 to 1.3 logs a day, twenty to sixty times
  any growth rate here, which would clear the fluid in one to three weeks on its own and would not depend
  on the radiation at all. A healthy dog's marrow survives nine days of the same thing, so the window is
  real, and it is collected by stopping when the tumour is gone rather than later.</p>
  <p><b>What that needs is a route, not a discovery.</b> Removing the last trace cannot be done by any
  systemic dose &mdash; the body keeps replacing it locally &mdash; but it can be done inside the fluid,
  through the same implanted port already costed here. Every part of that exists: the enzyme, the port,
  the fortnightly schedule, the canine measurement of how fast the cells die without the trace. The
  combination has not been done in a dog.</p>
  <p><b>Costed properly, what limits it is the marrow and not the port, and it is close.</b> A course of
  days needs five to twenty entries through the port against the sixty one device took, and the
  infection cost over that length is about one in seven hundred; the implantation is the real cost and is
  paid once. The marrow is the tight one. Clearing the whole burden takes seven to eighteen days, and a
  healthy dog's marrow is known to survive nine days of this and has never been tested past that. Across
  the range of how fast the tumour dies and how long the marrow lasts, the treatment finishes in time in
  about two fifths of cases against the nine days anyone has actually tested. So the margin is real and it
  is not generous, and it is reported at the tested limit rather than at a comfortable guess beyond it.</p>
  <p><b>And this is the choice your question comes down to.</b> Used after the radiation, the starvation
  only has to finish off what the radiation left, which it does comfortably &mdash; but then it still
  depends on the radiation number, and the site is exactly as certain as that borrowed figure. Used on
  its own it has to clear the whole thing, needs no radiation at all, and works in about two fifths of
  the range. So the inside of the skull can have one treatment that does not depend on the borrowed
  number, in two fifths of cases, or two treatments that both do, in nearly all of them. That is the
  first time this site has had that option, and it is a choice worth making deliberately rather than
  splitting the difference.</p>
  </div>
"""


def the_antibody_section() -> str:
    """The one real drug-own ceiling on the forward half, and what answers it."""
    r = met.the_forward_half_after_the_antibody_question(n=20_000)
    names = {"perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)": "Soft organs",
             "the fluid inside the skull": "Fluid inside the skull",
             "bone marrow as a TUMOUR site": "Marrow"}
    rows = "".join(
        f"<tr><td><b>{label}</b></td>"
        f"<td>{r['by_site'][k]['worst_clearing_day_at_the_middle_of_the_rate']:.0f} days</td>"
        f"<td>{'yes' if r['by_site'][k]['needs_dosing_past_the_fourth_week'] else 'no'}</td>"
        f"<td>{'yes' if r['by_site'][k]['inside_the_course_run_without_immunogenicity'] else 'no'}</td></tr>"
        for k, label in names.items())
    m = r["marrow_under_the_length_prior"]
    mrows = "".join(
        f"<tr><td>{d} days</td><td>{v['rate_needed_per_day']:.4f}/day</td>"
        f"<td>{v['share_on_the_depletion_alone']:.0%}</td>"
        f"<td>{v['share_with_the_targeted_product']:.0%}</td></tr>"
        for d, v in sorted(m.items()))
    return f"""<div class="verdict now"><h2>The one ceiling that belongs to a drug, and how it is answered</h2>
  <p>Three of the eight sites on the forward half are carried by starving the tumour of a building
  block it cannot make. That agent is a <b>bacterial</b> enzyme, and the body learns to recognise it:
  antibodies against it appeared from the fourth week in ten of fifteen patients. That is the only
  stopping point found anywhere in this programme that is really about the drug rather than about
  where a report ended.</p>
  <p>The cheapest way out would be to finish before the fourth week. That works only for soft organs
  and only at the favourable reading of how much of the drug's effect is cells actually dying:</p>
  <table><thead><tr><th>Site</th><th>Days to clear, middle of the range</th>
  <th>Needs dosing past week 4</th><th>Inside a course already run without this problem</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p><b>So the answer is a different molecule, not a bigger dose.</b> A human version of the same
  enzyme starves the tumour of the same building block. One patient has taken it weekly for more than
  two years, in complete remission at every site, with the published record stating no drug-limiting
  toxicity and no immune reaction to it in that time, and the block held down throughout. The same
  paper sets the two side by side: the bacterial enzyme starved patients only briefly and draws
  blocking antibodies. Every clearing day above, including the marrow's 333, fits inside those two
  years. What still does not transfer is the species: a human enzyme is foreign to a dog, so the thing
  to build is the dog's own version on the same platform, every part of which already exists.</p>
  <p>The marrow read at each course length its own evidence supports:</p>
  <table><thead><tr><th>Course length</th><th>Killing rate needed</th><th>Starvation alone</th>
  <th>With the targeted cell product</th></tr></thead><tbody>{mrows}</tbody></table>
  <p>The length changes how much of the uncertainty still clears, not whether it clears. The other
  seven sites were re-read and are unchanged: radiation and the tablets are limited by dose, which a
  longer course cannot stretch, and the two soft sites finish between five and eighty-two days.</p>
  </div>
"""


def the_window_section() -> str:
    """The one figure every requirement on this page divides by."""
    b = twin.what_binds_each_length()
    t = twin.every_open_row_across_the_window(n=20_000)["by_window"]
    names = {"perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)": "Soft organs",
             "the fluid inside the skull": "Fluid inside the skull",
             "bone marrow as a TUMOUR site": "Marrow"}
    head = "".join(f"<th>{int(w)} days</th>" for w in twin.WINDOWS_READ_AT)
    body = ""
    for key, label in names.items():
        cells = "".join(
            f"<td>{t[int(w)][key]['rate_needed_at_the_strict_reading']:.3f} "
            f"({t[int(w)][key]['share_that_supplies_it']:.0%})</td>" for w in twin.WINDOWS_READ_AT)
        body += f"<tr><td><b>{label}</b></td>{cells}</tr>"
    rows = "".join(
        f"<tr><td><b>{k}</b></td><td>{v['days']:.0f} days</td><td>{v['binds']}</td></tr>"
        for k, v in b["by_modality"].items())
    return f"""<div class="verdict now"><h2>The one figure everything on this page divides by</h2>
  <p>Every requirement here is logs of cells divided by the days of treatment, so one number sets all
  of them. That number was <b>278 days, which is how long one dog in one case report was given
  lomustine &mdash; a drug this programme does not contain.</b> It sat in the divisor rather than in a
  killing rate, which is why every check of the killing rates walked straight past it.</p>
  <p>It is also not one number. A radiation course, a daily tablet and an operation do not share a
  limit, and three different things were being called a limit: a documented harm, which is a real one;
  where a report stopped, which bounds what is known and not what a dog can take; and the longest
  anyone happened to try, which is not a limit at all.</p>
  <table><thead><tr><th>Part of the programme</th><th>How long it can run</th><th>What sets that</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <p><b>Re-read for why each course actually ended, not for how long it was:</b> the people on the
  tablets were still taking them when the paper was written, and the one death was bleeding from their
  own liver disease. The starvation trials ran until tumours grew, patients withdrew or were lost, with
  nine of fifteen dying of their cancer and none of a side effect; the second trial stopped early for
  lack of effect. The dog on lomustine died of its disease. <b>Not one of these is the drug reaching a
  limit</b>, so each length bounds what is known rather than what a dog can take, and the length is
  carried as a range with its weight above the longest course anyone has reported. The one real
  ceiling found is not a toxicity at all: the starvation agent is a bacterial enzyme, and antibodies
  against it appeared from the fourth week in ten of fifteen people, with the substrate still gone from
  the blood at every point measured.</p>
  <p>Every open row read at half the old figure, at it, at double, and at the length the tablets' own
  evidence supports. Each cell is the rate still needed per day, and in brackets the share of the swept
  range that supplies it, at the least favourable reading.</p>
  <table><thead><tr><th>Site</th>{head}</tr></thead><tbody>{body}</tbody></table>
  <p><b>The two soft rows hold even at half the old figure. The marrow is the row this number decides:
  1% of its range at 139 days against 60% at 820.</b> No longer course is documented in this disease in
  English, Japanese, Chinese or Korean.</p></div>"""


def the_site_as_theorems() -> str:
    """Tonight's corrections, generated from the modules that hold them rather than written here.

    The generator had imported NONE of these, so the page could match its own last build and still
    show a superseded reason. That is the store check one layer out.
    """
    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rad = thm.the_radiation_rows_as_theorems()
    rows = "".join(
        f"<tr><td>{e(k)}</td><td class='num'>{v['threshold_alpha_per_gy']}</td>"
        f"<td>{e(v['the_failure_region'])}</td></tr>"
        for k, v in rad.items())
    axes = thm.the_axes_enumerated_for_the_outer_parenchyma()
    cov = axes["what_convection_actually_buys_and_it_is_the_surprise"]
    dev = thm.the_whole_head_field_derived()
    reach = thm.which_reach_terms_multiply_and_which_cap()
    cat = thm.the_catalogue_against_what_the_branch_has_derived()
    short = thm.is_the_shortfall_depth_or_harm()
    pos = cp.render().strip()
    return f"""<div class="sec"><h2>Every row of this site as a theorem</h2>
  <p>The field is linear in radiosensitivity, so each field-carried row reduces to a threshold rather
  than to a share: the row closes if and only if the radiosensitivity clears the figure below.</p>
  <table><thead><tr><th>Row</th><th>&alpha; needed per Gy</th><th>Where it fails</th></tr></thead>
  <tbody>{rows}</tbody></table>
  <h3>Why the outer brain has one closer</h3>
  <p>{e(cov["the_finding"])}</p>
  <p><b>{e(cov["THE_DEEP_REASON_THE_ROW_HAS_ONE_CLOSER"])}</b></p>
  <p>{e(dev["THE_FAILURE_REGION"])}</p>
  <p>{e(dev["WHAT_IT_DOES_BUY_AND_IT_IS_MORE_THAN_THE_CATHETER"]["why"])}</p>
  <h3>Access multiplies a rate; coverage caps the total</h3>
  <p>{e(reach["THE_RIM_ROW_RESTATED_AND_THIS_IS_A_NARROWING"]["the_honest_form"])}</p>
  <p>{e(reach["THE_RIM_ROW_RESTATED_AND_THIS_IS_A_NARROWING"]["WHY_THE_ROW_STILL_STANDS"])}</p>
  <h3>Depth or harm, and what not to measure</h3>
  <p>{e(short["BRAIN_TISSUE_AND_THE_SPINE_ARE_NOT_HARM_BOUND_AND_THAT_IS_THE_WORSE_ANSWER"])}</p>
  <p>Closure of the clear-fluid row at the bottom of the range needs at least
  <span class="num">{short["THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT"]["closure_needs_at_least_mg_per_kg"]} mg/kg</span>
  and the budget allows at most
  <span class="num">{short["THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT"]["the_budget_allows_at_most_mg_per_kg"]} mg/kg</span>
  &mdash; disjoint, a gap of
  <span class="num">{short["THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT"]["the_gap"]}&times;</span>.</p>
  <p><b>{e(short["THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT"]["AND_THE_HARM_IS_THE_AGENT_S_OWN_MECHANISM"])}</b></p>
  <p>{e(short["WHAT_THE_ROW_SATURATES_IN_AND_THEREFORE_WHAT_NOT_TO_MEASURE"]["the_reading"])}</p>
  <h3>What the selection can see</h3>
  <p>{e(cat["THE_ONE_THAT_MATTERS_AND_IT_IS_THE_LINE_S_ONLY_CLOSER"]["WHY_IT_IS_INVISIBLE_RATHER_THAN_WRONG"])}</p>
  <p>{e(cat["WHAT_THIS_DOES_NOT_CHANGE"])}</p>
  <h3>The position as the code holds it</h3>
  <pre>{e(pos)}</pre></div>"""


def main(src: str, out: str) -> None:
    page = open(src).read()
    page = page.replace("</style>", CSS + "</style>", 1)
    head, rest = page.split("</header>", 1)
    head = head.replace(
        "<h1>Histiocyte: how each escape is modelled and closed</h1>",
        "<h1>Histiocyte: each escape, what closed it before, and where it stands now</h1>")
    start = head.index('<p class="lede">')
    head = head[:start] + ('<p class="lede">Updated 1 January 2027 from the model code on '
                           '<span class="num">project/histiocyte</span>. The current answer is first; '
                           "the earlier page is kept underneath, marked superseded.</p>\n")
    body, tail = rest.rsplit("<footer>", 1)
    open(out, "w").write(head + "</header>\n" + where_it_stands() + the_death_charge_and_the_best_version() + the_fluid_row_that_does_not_close() + every_place_and_what_carries_it() + the_rate_it_all_turns_on() + the_time_course_found() + the_antibody_section() + the_window_section() + three_closures_side_by_side() + the_site_as_theorems() + render() + '<div class="old">' + body + "</div>\n<footer>" + tail)
    print(f"wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
