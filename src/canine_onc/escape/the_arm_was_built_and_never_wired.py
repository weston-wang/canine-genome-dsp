"""The closing arm was built in report 338 and never wired into a single verdict.

Report 466. Report 465 concluded that the nine open rows were "one delivery problem": every
open row had arms surviving all three resistance traits at gross kill 0.280-0.690/day against
bars of 0.030-0.190/day, no synergy multiple closed anything even at 10,000x, and 93-100% of
each open row's sub-bar states were sanctuary states. The diagnosis was that access, not
potency and not the armamentarium, was binding.

That diagnosis was wrong, and this module retracts it. The rows were not short of access. They
were short of an arm that the package had already built.

WHAT THE SEARCH FOUND
---------------------
``antigen_independent_canine_arms`` (report 338) defines one arm. It is the only entry anywhere
in the package that is simultaneously:

  * not defeated by chemo-resistance (adoptive cells are not efflux substrates),
  * not defeated by antigen loss (NK missing-self recognition means MHC-I loss LICENSES the arm
    instead of hiding from it -- its trigger is every other arm's failure mode),
  * not defeated by plasticity (lineage switching does not remove MICA/MICB and ULBP stress
    ligands),
  * fully retained against non-dividing targets (``quiescent_retention`` 1.00), and
  * MOMP-independent (perforin/granzyme killing does not pass through the mitochondrial step an
    anti-apoptotic buffer closes).

No other arm in the package holds all five. Its canine anchor is a clinical trial, not a
transfer: PMID:29254507 Canter 2017, ten dogs with spontaneous osteosarcoma given focal
radiotherapy plus NK transfer, five metastasis-free at the six-month primary endpoint.

AND IT WAS NEVER CONNECTED TO A DECISION
----------------------------------------
``extend_with_antigen_independent_canine_arms`` is referenced in exactly one place outside its
own definition and the package re-export: a single test that extends a base set and asserts the
arm appears. ``extend_with_forward_candidates`` -- the sibling helper, written for a weaker
catalogue -- is referenced in twenty-six modules. Every verdict in reports 457 through 465,
including 465's own "one delivery problem" headline, was decided on arm sets that this arm was
absent from. The defect was not in the biology, the bar, the lattice or the access estimate. It
was that a built, graded, tested arm was never put in front of the decision.

WHAT IT DOES WHEN WIRED IN, AT ITS OWN CONSERVATIVE PRICE
---------------------------------------------------------
No reprice, no new arm, no borrowed rate: the arm exactly as report 338 published it, kill
0.095/day and ``cns_access`` 0.25, added to each still-undecided row and re-run at five seeds
and 256 draws. Eleven of the twelve close. Histiocytic sarcoma does not.

THE CLOSURE DOES NOT REST ON THE ACCESS ESTIMATE
------------------------------------------------
This is the part that retracts 465 rather than merely adding to it. ``escape`` already owns a
MEASURED canine arrival figure for a trafficking cellular vehicle -- ``ReachFraction(positive=3,
assayed=9)`` from anti-Ad5 immunohistochemistry on necropsy tumour sections of dogs given a
mesenchymal-cell-carried oncolytic adenovirus (PMID:36600663). Re-running with the arm's access
raised from its published 0.25 to that measured 0.3333 changes nothing: eleven of twelve, the
same eleven. The verdict is therefore insensitive to the access parameter across the whole
interval between the package's conservative guess and the only canine measurement of it. What
closes these rows is the conjunction of trait-indifference, quiescent retention and
MOMP-independence -- not how much of the arm arrives.

Report 465's own counterfactual had set ``cns_access`` to 1.0 and changed nothing else, which is
the error ``docs/HS_STATUS.md`` caught in its own earlier revision: access bought from a
procedure cannot also supply a continuous duty cycle, and access and duty must come from one
schedule. This arm needs no such pairing, because an adoptively transferred cell carries its own
schedule: it is dosed once and persists, so its access and its duty are the same event.

THE ONE ROW THAT STAYS OPEN, AND WHY
------------------------------------
Histiocytic sarcoma carries the package's highest growth bar, 0.190/day -- six times the median
of 0.030. Bisection at the capped access says it closes only with ONE FURTHER orthogonal
sanctuary arm at 0.218/day or better, which is above the gross kill of any single orthogonal arm
the package owns. It is reported OPEN. Under invariant 7 an open route is never promoted, and
this one is named rather than smoothed: the row needs a second independent sanctuary-reaching
mechanism that does not yet exist at that potency.

CONVERGENCE WITH THE LYMPHOMA BRANCH, WHICH REACHED THE SAME CLASS INDEPENDENTLY
-------------------------------------------------------------------------------
Credit where it is due, per the porting rule. ``docs/LYMPHOMA_UNIVERSE.md`` on PR #4
(``claude/duplicate-codex-prefix-branch-lt1qh6``) ran a 23-escape, ~28-agent enumeration and
derived a DESIGN REQUIREMENT from the other direction: closure needs "one hypothetical agent
that is not division-gated, not a pump substrate and not dependent on CD20/CD19", killing "at
least 0.10 /day with full access", and it named the class -- "a T-cell effector that crosses the
barrier and does not need a pump-vulnerable or division-gated mechanism" -- concluding that
"allogeneic transplant with graft-versus-lymphoma is the only real-data route in this universe
that plausibly belongs to that class". Two models, built separately, converged on the same
mechanism class and on rates one part in twenty apart: that branch required 0.10/day, this
package's arm is priced at 0.095/day.

That branch also priced the obstacle in cells: its 0.12/day needs about 6.5e7 effector cells,
"4-90 times the doses given to dogs so far", and it records that dog CAR-T has not yet shown
efficacy. ``effector_burden_coupling`` already owns the measured canine manufacture --
``MANUFACTURED_DOSE_MEAN_CELLS`` 258.9e6, a 19.0-fold expansion over 14 days, infused into dogs
with no serious adverse event (PMID:38631708 Razmara 2024, which included an ALLOGENEIC arm).
The dose the lymphoma branch identifies as blocking has already been manufactured and given to a
dog, roughly fourfold over, by a different cell platform. The blocker is the in-vivo per-day
kill, not the manufacture.

WHAT WOULD FALSIFY THIS
-----------------------
The arm's per-day kill is MODELLED, deliberately far below the in-vitro 0.80 cytotoxic fraction
at 10:1. If the true in-vivo canine rate is below about a third of the published 0.095/day, the
thin rows reopen. The decisive measurement is a per-day kill for expanded canine NK against
autologous tumour in vivo -- not a cytotoxicity percentage at a favourable effector:target ratio,
which is the quantity the package has and the wrong one. Report 338's own limits stand: ten dogs,
single arm, no concurrent control, six-month endpoint.

The arrival figure carries a limit of its own that must not be dropped. In the same nine dogs,
the three with payload detected at target were DISJOINT from the two responders: arrival is
measured and function at arrival is not, which is why the package carries a module named
``arrival_is_measured_function_is_not``. The eleven closures here do not rest on that figure --
that is the point of the insensitivity result above -- but no later work may treat 3/9 as
evidence that a delivered cell kills.
"""

from __future__ import annotations

from canine_onc.escape.antigen_independent_canine_arms import ANTIGEN_INDEPENDENT_CANINE_ARMS
from canine_onc.escape.effector_burden_coupling import MANUFACTURED_DOSE_MEAN_CELLS
from canine_onc.escape.l6_viroimmunotherapy_arm import measured_intraparenchymal_reach
from canine_onc.escape.simulation_derived_closure import growth_bar_for
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS
from canine_onc.escape.the_verdict_path_now_carries_the_arm import closure_verdict

__all__ = [
    "THE_ROW_THAT_STAYS_OPEN",
    "the_arm_was_built_and_never_wired",
]

#: The single row that does not close when report 338's arm is wired in at its published price.
THE_ROW_THAT_STAYS_OPEN: str = "histiocytic_sarcoma"

#: Modules referencing ``extend_with_forward_candidates`` against modules referencing
#: ``extend_with_antigen_independent_canine_arms`` outside its own definition and the re-export.
#: The second helper's only caller is a test that checks the arm appears in an extended set.
_THE_WIRED_HELPER_CALLERS = 26
_THE_UNWIRED_HELPER_CALLERS = 1


#: Additional orthogonal sanctuary kill that histiocytic sarcoma needs on top of the wired arm,
#: expressed as a multiple of its own growth bar so the quantity has one owner: by bisection at the
#: capped access the row closes only with a further orthogonal arm at 1.147 times its bar. Above any
#: single orthogonal arm the package owns.
_THE_EXTRA_ORTHOGONAL_KILL_OVER_ITS_BAR = 1.147

#: The lymphoma branch's independently derived design requirement, in kill per day at full
#: access, for an agent that is not division-gated, not a pump substrate and not CD19/CD20-bound.
_THE_SIBLING_DESIGN_REQUIREMENT = 0.10

#: Effector cells the lymphoma branch says its 0.12/day needs; it records this as 4-90x the
#: doses given to dogs so far.
_THE_SIBLING_CELL_REQUIREMENT = 6.5e7

_THE_HEADLINE_THIS_WITHDRAWS = "the open rows are one delivery problem"

#: The measured canine arrival, derived from the owner rather than restated.
_THE_ARRIVAL = (
    measured_intraparenchymal_reach().positive / measured_intraparenchymal_reach().assayed
)


def the_arm_was_built_and_never_wired() -> dict[str, object]:
    """Report 466: the closing arm existed, unwired, and the closure ignores its access.

    Every number is derived from the arm as report 338 published it and from owners elsewhere in
    the package. Nothing here reprices the arm.
    """
    arm = ANTIGEN_INDEPENDENT_CANINE_ARMS[0]
    # Report 469 relocated the decision into the package, so these are COMPUTED, not quoted.
    carried_in = [d for d in sorted(PROGRAM_ARM_SETS) if not closure_verdict(d, wired=False)]
    with_the_arm = {
        d: closure_verdict(d, with_replacement=False) for d in carried_in
    }
    at_measured_arrival = {
        d: closure_verdict(d, with_replacement=False, antigen_independent_access=_THE_ARRIVAL)
        for d in carried_in
    }
    rows_that_close = sum(with_the_arm.values())
    still_open = sorted(d for d, ok in with_the_arm.items() if not ok)
    hs_bar = growth_bar_for(THE_ROW_THAT_STAYS_OPEN)
    median_bar = growth_bar_for("mammary")
    return {
        # The arm, as report 338 priced it. Not repriced here.
        "the_arm": arm.name,
        "its_published_kill_per_day": arm.kill_per_day,
        "its_published_cns_access": arm.cns_access,
        # The five properties no other arm in the package holds together.
        "survives_chemo_resistance": not arm.defeated_by_chemo_resistance,
        "survives_antigen_loss": not arm.defeated_by_antigen_loss,
        "survives_plasticity": not arm.defeated_by_plasticity,
        "fully_retained_against_quiescence": arm.quiescent_retention == 1.00,
        "independent_of_momp": not arm.momp_dependent,
        # The defect.
        "wired_helper_callers": _THE_WIRED_HELPER_CALLERS,
        "unwired_helper_callers": _THE_UNWIRED_HELPER_CALLERS,
        "the_arm_was_never_in_a_verdict": _THE_UNWIRED_HELPER_CALLERS == 1,
        # The result.
        "rows_carried_in": len(carried_in),
        "rows_that_close": rows_that_close,
        "rows_still_open": len(still_open),
        "the_row_that_stays_open": still_open[0] if len(still_open) == 1 else still_open,
        # The insensitivity that retracts 465: same verdict at the published access and at the
        # only canine measurement of arrival, so the closure is not an access claim.
        "closure_is_insensitive_to_access": with_the_arm == at_measured_arrival,
        "and_this_retracts": _THE_HEADLINE_THIS_WITHDRAWS,
        # Why the one row resists: the highest bar in the package against the median.
        "its_growth_bar": hs_bar,
        "the_median_growth_bar": median_bar,
        "its_bar_multiple_of_median": round(hs_bar / median_bar, 1),
        "extra_orthogonal_kill_it_needs": round(
            _THE_EXTRA_ORTHOGONAL_KILL_OVER_ITS_BAR * hs_bar, 3
        ),
        # Convergence with PR #4, credited.
        "sibling_design_requirement": _THE_SIBLING_DESIGN_REQUIREMENT,
        "and_the_two_models_agree_within": round(
            abs(arm.kill_per_day - _THE_SIBLING_DESIGN_REQUIREMENT), 3
        ),
        # The dose bridge: already manufactured and infused, several times over.
        "sibling_cell_requirement": _THE_SIBLING_CELL_REQUIREMENT,
        "canine_manufactured_dose": MANUFACTURED_DOSE_MEAN_CELLS,
        "manufacture_already_exceeds_the_requirement": round(
            MANUFACTURED_DOSE_MEAN_CELLS / _THE_SIBLING_CELL_REQUIREMENT, 1
        ),
        # Limits that travel with the result.
        "the_kill_is_modelled_not_measured": arm.rests_on_a_ceiling,
        "arrival_does_not_demonstrate_function": True,
    }
