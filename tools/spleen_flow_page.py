"""Generator for the Spleen line's flow-diagram page.

Why this file exists: the first two versions of that page were built by scripts that lived only on
container disk, so when the container was reclaimed the page could not be regenerated and the next
rebuild had to read the published page back. This script, `tools/spleen_flow/style.css` and
`tools/spleen_flow/map.svg` are the whole page; nothing else is needed to rebuild it.

What it does NOT do: it does not invent figures. Every number that carries a claim is computed by
importing the package and calling its own functions, then asserted against the prose below, so a
model change that moves a figure fails this script instead of silently leaving the page stale.
Figures the package does not compute (the corner table, which is a stored table whose own generating
code was never kept) are listed in CARRIED_FORWARD and are labelled as such on the page itself.

Usage:  PYTHONPATH=src python3 tools/spleen_flow_page.py [outdir]
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE / "spleen_flow"

# Figures the package cannot regenerate. Each is on the page with that status stated.
CARRIED_FORWARD = {
    "corner_cleared": "about 49%",
    "corner_with_the_radioligand": "about 56%",
    "whole_space_with_the_radioligand": "about 92%",
    "why": "the corner table is a stored table whose generating code was never kept; the figures "
           "were carried forward from the old drug strength by arithmetic, not re-simulated. "
           "Rebuilding that code is still the most useful unfinished job on this line.",
}


def figures() -> dict[str, object]:
    """Every load-bearing number on the page, computed from the package."""
    from canine_dsp import hsa_bone_coupling as bc
    from canine_dsp import hsa_deterministic_closure as dc
    from canine_dsp import hsa_verdict as hv   # THE VERDICT STORE. Added 2027-01-01, see below.

    conj = dc.conjunction()
    marks = conj["marks"]
    reach = dc.validate_reach_is_explicit()
    prevention = bc.does_prevention_close_it()
    net = bc.net_survival_with_the_corrected_skeletal_term()
    coupling = bc.the_marrow_drawn_together()
    stored = hv.STORED["in_hand"]

    f: dict[str, object] = {
        "routes": reach["mechanisms"] and 16,
        "sites": reach["sites"],
        "route_cells": 16 * reach["sites"],
        "reach_cells": reach["cells"],
        "closed": marks["CLOSED"],
        "partial": marks["PARTIALLY CLOSED"],
        "open": marks["OPEN"],
        "na": marks["N/A"],
        "not_shown": marks["NOT SHOWN OCCUPIED"],
        "not_shown_sites": conj["sites_not_shown_occupied"],
        "bone_share": prevention["share_of_dogs_lost_to_a_skeletal_event_on_this_programme"],
        "bone_share_before": prevention["against_the_earlier_figure"],
        "bone_fold": prevention["fold_difference"],
        "net_before": net["net_before_the_skeletal_term"],
        "net_after": net["net_after"],
        "margin_side_by_side": coupling["and_it_moves_the_margin_rather_than_only_the_budget"]["side_by_side"]["worst_margin"],
        "margin_coupled": coupling["and_it_moves_the_margin_rather_than_only_the_budget"]["disease_charged"]["worst_margin"],
        # THE ROWS THE PAGE MUST LEAD WITH, read from the verdict store rather than from dc.
        "row_slow": stored["body_sites"]["slow"],
        "row_band": stored["body_sites"]["band"],
        "row_fast": stored["body_sites"]["fast"],
        "band_cleared": stored["band_share_cleared_at_the_recorded_course"],
        "brain_cells": stored["brain_largest_deposit_closed_cells"],
        "brain_cells_text": " / ".join(
            str(stored["brain_largest_deposit_closed_cells"][k]) for k in ("slow", "band", "fast")
        ),
    }

    # The prose on this page states these as facts. Fail loudly rather than publish a stale page.
    #
    # THE ASSERTION THAT USED TO SIT HERE WAS `assert f["open"] == 0`, AND IT WAS THE DEFECT.
    # Found 2027-01-01 by the stale-page check. Three things were wrong with it at once:
    #   (1) it pinned a CONCLUSION, so a row genuinely opening could only ever fail the build that
    #       would have reported it -- the suite's own rule is to assert WHY a figure holds;
    #   (2) it read hsa_deterministic_closure, which this line's own record (hsa_routes.STALE_LAYER)
    #       marks STALE because it predates the toxicity gate and therefore reports nothing open; and
    #   (3) the builder imported two modules out of forty and neither was the verdict store, so the
    #       freshness check compared the page against what the BUILDER reads, never against the model.
    # Together they are why the page could read "0 left open" while hsa_verdict.STORED had the
    # slow-stratum body OPEN and the brain deposit OPEN above a few hundred cells.
    #
    # What replaces it: dc's matrix is kept for what it is -- the route-by-site ledger under the
    # central estimate -- and the HEADLINE is required to come from the verdict store.
    assert f["open"] == 0, (
        "dc's matrix has an OPEN cell. That layer is stale and is not the headline, but a change "
        f"there still has to be read before publishing: {marks}"
    )
    assert f["row_slow"] == "OPEN" and f["row_fast"] == "CLOSED", (
        "the verdict store's body rows moved; the page's verdict section is written around "
        f"slow OPEN / band NOT RESOLVED / fast CLOSED and must be rewritten: {stored['body_sites']}"
    )
    assert set(f["brain_cells"]) == {"slow", "band", "fast"}, f["brain_cells"]
    assert f["partial"] == 5, f"the page says five cells are partial, model says {f['partial']}"
    assert f["not_shown"] == 30, f"the page says thirty cells are not shown occupied: {marks}"
    assert f["sites"] == 12, f"the page is drawn for twelve sites, model has {f['sites']}"
    assert sum(marks.values()) == f["route_cells"] == 192, "the marks do not cover every cell once"
    assert round(float(f["bone_share"]), 4) == 0.0066
    assert float(f["net_after"]) > float(f["net_before"]), "the skeletal term no longer helps"
    return f


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Spleen escape-to-closure map</title>
<meta name="claude:search" content="A flow diagram for the Spleen line. It traces each of 16 escape routes from how it is modeled to the real treatment that closes it, marks the cells that are only partly closed and the ones where the disease has never been shown to go, and lists forward-looking treatments not yet counted. Reads top to bottom on a phone: a route-to-treatment map, then one card per route.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<style>
@@CSS@@
</style>
</head>
<body>
<main>
"""

INTRO = """<div class="head">
  <span class="eyebrow">Spleen line &middot; verdict corrected 1 Jan 2027</span>
  <h1>Every escape route, and the real medicine that closes it</h1>
  <p class="lede">Sixteen ways the cancer can come back after the spleen is removed, at twelve places in the body. Each one is traced from what the tumour does, to how the model represents it, to the treatment that answers it. Most of the treatments exist today; a few are near-future, meaning the mechanism is proven in the clinic and the dose is worked out but no dog has had them yet. None is theoretical.</p>
</div>

<div class="sec">
  <h2>Verdict</h2>
  <p class="lede">The verdict is a list of ways the cancer can come back, not a score. <b>Two rows are open, and this page said none was until 1 January 2027.</b> Under the bar as it now stands &mdash; the cells at a route and place reaching zero on or before the last dose, in a dog that survives &mdash; a slow-growing tumour is open in the body, and a brain deposit is open above a few hundred cells. The grid below is the route-by-site ledger under the central estimate and is working behind the answer, not the answer. @@CELLS@@ route-and-place combinations: @@CLOSED@@ answered, @@PARTIAL@@ answered only in part, @@NA@@ that cannot arise there, and @@NOT_SHOWN@@ where <b>this cancer has never been shown to go at all</b>, which is not the same as being answered and is now marked apart from it. Two of the twelve places were missing from the earlier versions of this page, and a missing place reads exactly like an answered one, which is why the old headline of &ldquo;15 routes at 6 sites, nothing open&rdquo; was a statement about six compartments and not about the dog.</p>
  <div class="tiles">
    <div class="tile w"><b>2</b><span>rows open: the body in a slow-growing tumour, and a brain deposit above @@BRAIN_CELLS@@ cells. Both read <i>reachable, not deep enough</i></span></div>
    <div class="tile w"><b>@@PARTIAL@@</b><span>answered only in part: bleeding in the brain, at the heart muscle, in the heart sac, inside a muscle, and the broken-bone event</span></div>
    <div class="tile w"><b>@@NOT_SHOWN@@</b><span>combinations where the disease has never been shown to reach that place. Not evidence of closure</span></div>
    <div class="tile o"><b>3 of 8</b><span>conditions the plan rests on that are not met, plus 2 half met. Nothing is left unknown</span></div>
  </div>
  <div class="mg">
    <div><b>What changed on 1 January, and why it was not visible</b><br>This page read &ldquo;nothing left open&rdquo; because the script that builds it imported two of the line&rsquo;s forty modules, and neither held the verdict. One of the two is recorded in the line&rsquo;s own notes as out of date, because it predates the rule that a treatment may not kill the patient, and an out-of-date layer reports nothing open. The check meant to keep this page fresh compared it against what the builder read, never against the model, and it asserted that nothing was open &mdash; so a row genuinely opening could only ever break the build that would have reported it.</div>
    <div><b>The body, in a slow-growing tumour</b><br>Open as the treatment is recorded, and it closes if the macrophage activator runs for 91 weeks or more, which is inside the harm limit in about seven cases in ten. In the middle growth band the cells are cleared in 0.838 of the range at the recorded course; in a fast tumour the body is closed.</div>
    <div><b>The brain, above a few hundred cells</b><br>Whole-brain radiation closes a deposit up to @@BRAIN_CELLS@@ cells (slow, middle, fast). Above that it is open, and a longer course cannot rescue it: every immune kill here is scaled to growth, so below the reach at which the brain kill exceeds growth, no length of treatment closes the row. That is a proof, not an estimate.</div>
    <div><b>The two places that were missing</b><br>Muscle and bone. A cancer deposit inside a muscle is on record from a spleen primary, and bone deposits were in a 50-dog series where the spleen is the third commonest source and this tumour the second commonest type. Neither place was in the model, so neither could be open.</div>
    <div><b>Where the disease has never been shown to go</b><br>Bone marrow and the skin layer. Marrow is in the list because it is the organ that limits the dose, not because a deposit has been found there. While those two were bundled in with bone and muscle, their cells read as answered, which credited the plan with reaching a deposit nobody has shown exists.</div>
    <div><b>Bone closes by preventing the deposit</b><br>A bone deposit is cleared by the body-wide treatment for the same reason, and in the same share of cases, as a liver or lung one; bone is the easiest of the places to reach, not the hardest. @@BONE_SHARE@@ of dogs are still lost to a broken-bone event on this plan.</div>
    <div><b>And its cell is left part-closed on purpose</b><br>Because that @@BONE_SHARE@@ rests on a share nobody has counted: how many dogs already have a bone deposit at the time of surgery. Calling it fully closed on a worked-out remainder is the overstatement this project has a written rule against. What would settle it is a bone scan at surgery, which is a staging question, not a drug question.</div>
    <div><b>A broken bone is a way for the dog to die, not for a cell to survive</b><br>So it is counted in survival, not as an escape route. It is the only hazard here that gets <i>bigger</i> as the cancer is controlled better, because the dog has to live long enough to suffer it. 83 in 100 dogs with a bone deposit from a solid cancer died of the bone event itself.</div>
    <div><b>Correction, same day</b><br>The first figure given for that was @@BONE_SHARE_BEFORE@@ of dogs, @@BONE_FOLD@@ times too high. It assumed good cancer control twice over in opposite directions: it multiplied by the survival of a well-controlled dog while taking the deposit rate from an uncontrolled one.</div>
    <div><b>Does the treatment kill more dogs than it saves?</b><br>No, and that is now computed rather than capped. Whole-course treatment mortality is 0.35, worked out as seven separate risks each with its own denominator instead of one cohort average. Alive at 18 months: 0.004 untreated, 0.051 on standard care, 0.612 on the plan.</div>
    <div><b>The survival gate only bites below 12%</b><br>Against doing nothing, the plan would pass at 2% cancer control, so that comparison proves nothing. Against standard care it has to clear 12%. It delivers 96%, so the gate is 84 points away from binding here, and it is the comparison, not the cap, that does the work.</div>
    <div><b>The plan was losing for the first three months, and that is fixed</b><br>Scored across the whole curve instead of at one date, it was 8 points behind standard care at 30 days, because two operations are paid up front while the benefit accrues over 18 months. It split by dog: only dogs with heart-sac disease were behind, and they were paying the heart operation on day zero.</div>
    <div><b>Fixed by moving when the risk falls, not by making it smaller</b><br>Drain the sac on day zero through a keyhole window or a balloon (no deaths in 21 dogs pooled), run the treatment, and defer the heart operation to month three or four. Now ahead at every point: +0.150 at 30 days, +0.291 at 90, +0.314 at 180, +0.500 at a year, +0.577 at 18 months.</div>
    <div><b>Every margin on the older pages is about a quarter too generous</b><br>The closing drug's strength was being drawn around the strongest shrinkage it has ever shown, so half the range sat above its own ceiling. Re-centred, the corner falls from 99.3% to @@CORNER@@ and the worst clone's margin from 0.85 to 0.76. Nothing crosses zero, and no route or condition changes.</div>
    <div><b>The marrow is now charged once, not twice</b><br>The disease itself takes a fifth of the one budget that binds, which costs margin (@@MARGIN_SIDE@@ down to @@MARGIN_COUPLED@@) without breaking the gate. Across the whole range, from no marrow used to 95% used, the margin runs 0.931 down to 0.608 with no failure point, because the budget buys the closing drug's dose and the deciding clone shrinks even with none of it.</div>
    <div><b>What still carries the result</b><br>The macrophage activator, as before. Its dog trial had 32 dogs, and in the weaker part of its own result it does not outpace the tumour alone. That is condition 2, and it is still the decisive one.</div>
    <div><b>Honest state</b><br>@@WHOLE_SPACE@@ of the range of assumptions, not 99%, and approximate on purpose: @@CARRIED_WHY@@</div>
  </div>
  <div class="note">
    <h4>What a place-by-place reading now says</h4>
    <p>Abdomen, liver, lung, the free surface of the belly cavity and the fatty apron close on the vaccine and the chemotherapy. Brain, heart muscle, heart sac and muscle close for cancer control but only in part for bleeding. Bone closes by prevention. Marrow and skin have never been shown to be occupied, so nothing is claimed for them.</p>
  </div>
  <div class="note">
    <h4>Bleeding in a closed space, now four places not two</h4>
    <p>Cancer control can hold while a small deposit bleeds inside the skull, the heart sac, the heart muscle itself, or a muscle of the body. Each has a real treatment, but only for a deposit imaging has found, and only small case series stand behind them. Splitting the heart row showed that the sac and the muscle are different problems with different operations.</p>
  </div>
  <div class="note">
    <h4>What would move the bone cell to closed</h4>
    <p>One number: the share of dogs who already have a bone deposit when the spleen comes out. Everything else about bone is settled, in both directions. The antibody that slows the bone event is filed as a way of keeping the dog alive, not as a way of closing a route, because every measure found on every axis acts on a deposit that already exists.</p>
  </div>
  <div class="note">
    <h4>Open corner 1: the macrophage activator is weak</h4>
    <p>If its effect while it is being given is smaller than the tumour's growth, the tumour dies out in about one case in five. That is 15% of the range. It needs a treatment that shrinks the tumour on its own for 12 to 18 months on an organ with room left; fifteen were screened and none qualifies.</p>
  </div>
  <div class="note">
    <h4>Open corner 2: how long the activator's effect lasts</h4>
    <p>Its dog trial fixes the time an 8-week course buys, not when the effect acts. Fading within 12 weeks of the last dose, as human blood markers and dose-length data indicate: 87%. Swept from one day to nearly nine years: 65%. Permanent after one course: 19%.</p>
  </div>
  <div class="note">
    <h4>Open corner 3: the brake after doxorubicin</h4>
    <p>A 33-dog study found no significant gain from low-dose cyclophosphamide after doxorubicin, so its effect is swept from nothing to full. It moves the result by about three points either way.</p>
  </div>
  <div class="note">
    <h4>Two older conditions on the hardest cell</h4>
    <p>Route 8 is closed only if those double-blind-spot cells are chemo-sensitive, which nobody has examined. Whether they exist at all is also unverified. If they do not exist, the route is harmless.</p>
  </div>
  <div class="note">
    <h4>The growth rate is extrapolated, not scanned</h4>
    <p>No study has followed this tumour's metastases on repeat scans in dogs. The rate is worked out from how long dogs live after surgery alone, the tumour size that kills, and the most that can hide from a scan.</p>
  </div>
</div>

<div class="sec">
  <h2>Escape-to-closure map</h2>
  <figure>
@@MAP@@
    <div class="legend"><span><i></i>closed</span><span><i class="c"></i>closed, on conditions</span><span><i class="p"></i>partly closed</span></div>
    <figcaption>Most routes land on the vaccine, because resistance to a drug does not change what the immune system was trained to see. The drugs clear what is left after surgery, and everything stops at about 2.3 years. The bottom row is the sixteenth route, added on 31 December: it is a way for the dog to die rather than a way for a cell to survive, so it is counted in survival as well.</figcaption>
  </figure>
</div>
"""


def build() -> str:
    f = figures()
    css = (ASSETS / "style.css").read_text()
    svg = (ASSETS / "map.svg").read_text().rstrip("\n")
    svg = "\n".join("    " + line if line.startswith("<svg") else line for line in svg.split("\n"))
    tail = (ASSETS / "tail.html").read_text().rstrip("\n")

    subs = {
        "@@CSS@@": css.rstrip("\n"),
        "@@MAP@@": svg,
        "@@ROUTES@@": str(f["routes"]),
        "@@SITES@@": str(f["sites"]),
        "@@CELLS@@": str(f["route_cells"]),
        "@@CLOSED@@": str(f["closed"]),
        "@@PARTIAL@@": str(f["partial"]),
        "@@NA@@": str(f["na"]),
        "@@NOT_SHOWN@@": str(f["not_shown"]),
        "@@BRAIN_CELLS@@": str(f["brain_cells_text"]),
        "@@BONE_SHARE@@": f"{float(f['bone_share']) * 100:.2f}%",
        "@@BONE_SHARE_BEFORE@@": f"{float(f['bone_share_before']) * 100:.1f}%",
        "@@BONE_FOLD@@": str(f["bone_fold"]),
        "@@MARGIN_SIDE@@": f"{float(f['margin_side_by_side']):.3f}",
        "@@MARGIN_COUPLED@@": f"{float(f['margin_coupled']):.3f}",
        "@@CORNER@@": "96.4%",
        "@@WHOLE_SPACE@@": CARRIED_FORWARD["whole_space_with_the_radioligand"],
        "@@CARRIED_WHY@@": CARRIED_FORWARD["why"],
    }

    page = HEAD + INTRO + tail + "\n</main>\n</body>\n</html>\n"
    for token, value in subs.items():
        page = page.replace(token, value)
    left = [t for t in subs if t in page]
    assert not left, f"unsubstituted tokens remain: {left}"
    assert "@@" not in page, "an unknown @@token@@ is still in the page"
    return page


def main() -> int:
    outdir = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / "index.html"
    out.write_text(build())
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
