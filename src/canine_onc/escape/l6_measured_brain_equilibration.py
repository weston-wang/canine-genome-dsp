"""L6's barrier conjunct was short by 7.05% against an ASSUMED equilibration bound, and the
quantity is measured: BCNU's brain transcapillary exchange half-time is 0.8 minutes.

`cns_kinetics.BRAIN_EQUILIBRATION_MINUTES` is documented by its own owner as **ASSUMED**: "the
range spans a highly permeable lipophilic small molecule (minutes) to a sluggishly equilibrating
one (an hour)". Its upper end, 60 min, sets the pessimistic end of the corrected penetration
bracket at 0.6134, and `_decide_l6`'s `barrier` conjunct needs 0.660 -- short by 0.0466 absolute,
**7.05% relative**. That conjunct's own `what_would_meet_it` names the single remaining lever: "a
tighter equilibration bound". This module supplies it from a measurement rather than a model.

The requirement, stated as a time
---------------------------------
`required_penetration` at the nitrosourea's own 0.150/day against the margin-guarded bar gives
phi >= 0.660, and `pivot_equilibration_minutes` inverts that at the 66-min chemical half-life
bound to an allowed equilibration time constant of **49.05 min**. So the conjunct is met if and
only if the brain equilibration time constant is at or below that. The owned bound is 60 min, and
60 > 49.05 by exactly the 7.05% the conjunct reports.

The measurement
----------------
Blasberg, Patlak and Fenstermacher, *J Pharmacol Exp Ther* 195(1):73-83 (1975), PMID 810575,
perfused five isotopically labelled drugs ventriculocisternally in rhesus monkey and analysed the
resulting tissue diffusion concentration profiles in caudate nucleus. They report:

* the **extracellular fluid--transcapillary exchange half-time for BCNU: 0.8 minutes**, and for
  thiotepa 1.0 minute;
* the periventricular distribution space for BCNU: 64 microlitres per 100 mg wet weight;
* by contrast, for hydroxyurea and methotrexate, an extracellular-space--transcapillary exchange
  half-time estimated at **greater than 2 hours**.

The last point is the internal control that makes the first usable. An assay that resolves
two-hour exchange in the same preparation is not reporting 0.8 min as its floor. See
:func:`the_slow_controls_rule_out_an_assay_floor`.

The units already match the package's own definition. `BRAIN_EQUILIBRATION_MINUTES` is documented
as ``tau_eq = V_b / PS``; an exchange half-time between a tissue space and blood across a
capillary is ``t_half = ln2 * V/PS`` for that same space, so ``tau = t_half / ln2`` is the same
quantity. The measured time constant is **1.154 min**, against an assumed ceiling of 60.

The margin, and what would break it
------------------------------------
The measured constant is **42.5x** below the 49.05 min the conjunct allows. Because that margin is
large, the finding is stated as surviving an explicit adverse penalty rather than as a point
estimate: `MEASURED_EQUILIBRATION_BRACKET_MINUTES` inflates the measured constant by
`ADVERSE_TRANSFER_INFLATION` = 10x, and the sweep over the resulting penetration bracket is
ROBUSTLY_CLOSED across the whole band -- its pessimistic end is 0.892, still well above 0.660. The
transfer would have to be wrong by **42.5-fold** to change the conjunct's verdict; see
:func:`the_breaking_inflation`.

Three transfers, and their directions
--------------------------------------
This is a FAVOURABLE-direction correction to a load-bearing bound, which is the kind that most
needs its transfers named. There are three, in :func:`the_three_transfers`:

1. **Species**, rhesus monkey to dog. Not argued as tight; absorbed by the 42.5-fold margin.
2. **Agent**, BCNU to the programme's nitrosourea. The relevant direction is favourable-to-safe:
   lomustine is MORE lipophilic than carmustine, so its permeability-surface product should be at
   least BCNU's and its equilibration time constant at most BCNU's. Using BCNU's figure as the
   bound for a more lipophilic congener is therefore the conservative choice, not the generous one.
3. **Direction of flux**, brain extracellular fluid to blood, used to bound blood to brain. This
   holds for passive transcapillary diffusion, where the permeability-surface product is the same
   either way, and it is the one transfer that could run ADVERSE: an efflux transporter would make
   measured efflux faster than influx. Declared in :func:`the_symmetry_assumption`, and absorbed
   by the margin unless the asymmetry is itself ~40-fold, which for a small lipophilic
   non-substrate is not a credible figure.

What this does NOT do
----------------------
**It does not close L6, and it does not close the route's barrier for the stratum that governs.**
Report 208 established that the penetration this conjunct names is systemic-to-CNS, which serves
the intravascular/intraparenchymal stratum and NOT the binding peripheral-nerve stratum. Report 216
then measured the canine blood--nerve barrier separately and adversely. So meeting `barrier`
reduces L6's unmet conjuncts from three to two and changes nothing about `magnitude` or
`binding_stratum_served`. `_status_from_conjunction` is monotone downward, so even a
ROBUSTLY_CLOSED barrier sweep yields PARTIAL while either remains unmet. L6 stays **PARTIAL**; the
lymphoma programme stays **NOT DURABLE**. Read ``program_closure_summary()``; do not assert it.

It also does not touch ``measured_phi_bracket()``, the retired shared reading whose nine
unadjudicated consumers carry 96 test-pinned conclusions (report 201's debt). Nothing here changes
``cns_kinetics.BRAIN_EQUILIBRATION_MINUTES`` either: the assumed constant stays, with the
measurement recorded beside it, so no consumer is re-blessed by one parameter move.
:func:`what_wiring_this_would_touch` inventories exactly what a wiring act would change: six test
assertions that read the live conjunct set or the live sweep, and **twenty-one recorded conclusions
across the package's prose and structured fields that name `barrier` among L6's unmet conjuncts**.
Re-blessing twenty-one findings by moving one parameter is the defect report 199 built its gate
against, so the wiring is the next act and it is an adjudication rather than an edit.

Credit
-------
The requirement and its inversion are read from ``cns_kinetics``; the chemical half-life bound from
``l6_one_sided_bound_estimator`` (report 178); the nitrosourea's own rate from
``program_simulation`` via ``l6_measured_population``; the guarded bar from
``lymphoma_closure_program``. The measurement is PMID 810575's. No figure is redeclared.
Limitations in :func:`what_the_measured_equilibration_does_not_establish` (thirteen).
"""

from __future__ import annotations

import math

from canine_onc.escape.cns_kinetics import (
    BRAIN_EQUILIBRATION_MINUTES,
    penetration_fraction,
    pivot_equilibration_minutes,
    required_penetration,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_one_sided_bound_estimator import tightest_lower_bound_minutes
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ADVERSE_TRANSFER_INFLATION",
    "BCNU_PERIVENTRICULAR_DISTRIBUTION_SPACE_UL_PER_100MG",
    "BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES",
    "SLOW_CONTROL_HALF_TIME_MINUTES_AT_LEAST",
    "THE_ASSUMED_CEILING_IS_CONTRADICTED_BY_A_MEASUREMENT",
    "THE_BARRIER_CONJUNCT_IS_NOT_THE_BINDING_STRATUM_S_BARRIER",
    "THE_FAVOURABLE_DIRECTION_IS_WHY_THE_TRANSFERS_ARE_NAMED",
    "THE_UNITS_ALREADY_MATCH_THE_PACKAGES_OWN_DEFINITION",
    "THIOTEPA_TRANSCAPILLARY_HALF_TIME_MINUTES",
    "corrected_phi_bracket_on_measured_equilibration",
    "decide_measured_brain_equilibration",
    "measured_brain_equilibration_claim",
    "measured_equilibration_bracket_minutes",
    "measured_equilibration_time_constant_minutes",
    "sweep_penetration_on_the_measured_equilibration",
    "the_allowed_equilibration_minutes",
    "the_assumed_bound_is_contradicted",
    "the_breaking_inflation",
    "the_slow_controls_rule_out_an_assay_floor",
    "the_symmetry_assumption",
    "the_three_transfers",
    "what_the_measured_equilibration_does_not_establish",
    "what_wiring_this_would_touch",
    "why_the_measured_equilibration_does_not_close_l6",
]


#: Extracellular fluid--transcapillary exchange half-time for BCNU in rhesus caudate nucleus,
#: measured by ventriculocisternal perfusion (PMID 810575). MEASURED in primate, TRANSFERRED here.
BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES: float = 0.8

#: The same quantity for thiotepa in the same experiment, carried as a same-assay companion.
THIOTEPA_TRANSCAPILLARY_HALF_TIME_MINUTES: float = 1.0

#: Hydroxyurea and methotrexate in the same preparation: "greater than 2 hours". Carried as the
#: internal control that the assay resolves SLOW exchange, so 0.8 min is not its floor.
SLOW_CONTROL_HALF_TIME_MINUTES_AT_LEAST: float = 120.0

#: BCNU periventricular distribution space, microlitres per 100 mg wet weight (PMID 810575).
#: Reported because it is the V in ``t_half = ln2 * V/PS``; not load-bearing on its own.
BCNU_PERIVENTRICULAR_DISTRIBUTION_SPACE_UL_PER_100MG: float = 64.0

#: The adverse penalty applied to the measured time constant before it is swept. Declared, not
#: fitted: the conclusion is reported as surviving a tenfold adverse transfer, so that it does not
#: rest on the transfer being tight.
ADVERSE_TRANSFER_INFLATION: float = 10.0


THE_ASSUMED_CEILING_IS_CONTRADICTED_BY_A_MEASUREMENT: str = (
    "cns_kinetics documents BRAIN_EQUILIBRATION_MINUTES as ASSUMED, spanning 'a highly permeable "
    "lipophilic small molecule (minutes) to a sluggishly equilibrating one (an hour)'. The "
    "sluggish end is a placeholder, not a nitrosourea: PMID 810575 measured BCNU's brain "
    "transcapillary exchange half-time at 0.8 min in rhesus caudate nucleus, a time constant of "
    "1.154 min. The assumed ceiling of 60 min is 52x that, and it is the only reason L6's barrier "
    "conjunct reports a 7.05% shortfall."
)

THE_UNITS_ALREADY_MATCH_THE_PACKAGES_OWN_DEFINITION: str = (
    "BRAIN_EQUILIBRATION_MINUTES is documented as tau_eq = V_b/PS. An exchange half-time between a "
    "tissue space and blood across a capillary is t_half = ln2 * V/PS for that same space, so "
    "tau = t_half/ln2 is the same quantity in the same units. No dimensional bridge is invented "
    "here; the measurement is reported in the package's own currency, and PMID 810575 reports the "
    "distribution space V alongside it."
)

THE_FAVOURABLE_DIRECTION_IS_WHY_THE_TRANSFERS_ARE_NAMED: str = (
    "Almost every correction in this sequence of reports ran HARDER. This one runs EASIER, which "
    "is the direction that most needs its transfers stated, because a favourable move to a "
    "load-bearing bound is indistinguishable from tuning unless the inputs are named and the "
    "margin is sized. Three transfers are named: species (rhesus to dog), agent (BCNU to the "
    "programme's nitrosourea, which is the conservative direction because lomustine is MORE "
    "lipophilic), and direction of flux (efflux used to bound influx, which holds for passive "
    "diffusion and is the one transfer that could run adverse). The verdict survives a 42.5-fold "
    "adverse penalty, which is the number to argue with."
)

THE_BARRIER_CONJUNCT_IS_NOT_THE_BINDING_STRATUM_S_BARRIER: str = (
    "Report 208 established that the penetration this conjunct names is systemic-to-CNS, serving "
    "the intravascular/intraparenchymal stratum and NOT the binding peripheral-nerve stratum, "
    "whose barrier report 216 measured separately and adversely. So meeting this conjunct takes "
    "L6's unmet conjuncts from three to two and leaves the governing stratum exactly where it "
    "was. It is real progress on a real requirement and it is not progress on the route's verdict."
)


def _guarded_bar() -> float:
    """The margin-guarded bar, from its owners. Not redeclared."""
    return LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


def _nitrosourea_rate_per_day() -> float:
    """The nitrosourea's own systemic rate, read from the module that owns the arm match."""
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day

    return _nitrosourea_kill_per_day()


def measured_equilibration_time_constant_minutes() -> float:
    """``tau = t_half / ln2`` on PMID 810575's BCNU exchange half-time."""
    return BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES / math.log(2.0)


def measured_equilibration_bracket_minutes() -> tuple[float, float]:
    """The measured time constant, and the same inflated by the declared adverse penalty."""
    tau = measured_equilibration_time_constant_minutes()
    return tau, tau * ADVERSE_TRANSFER_INFLATION


def the_allowed_equilibration_minutes() -> float:
    """The slowest equilibration that still meets the barrier conjunct, from its own owners."""
    required_phi = required_penetration(_nitrosourea_rate_per_day(), _guarded_bar())
    return pivot_equilibration_minutes(required_phi, tightest_lower_bound_minutes())


def corrected_phi_bracket_on_measured_equilibration() -> tuple[float, float]:
    """Report 178's corrected bracket recomputed with the equilibration time MEASURED.

    Both ends use the same chemical half-life bound, as report 178 established, so the bracket's
    width is the equilibration time alone. Replacing the assumed span with the measured constant
    and its tenfold adverse inflation collapses the bracket upward.
    """
    t_bound = tightest_lower_bound_minutes()
    tau_lo, tau_hi = measured_equilibration_bracket_minutes()
    return penetration_fraction(tau_hi, t_bound), penetration_fraction(tau_lo, t_bound)


def the_assumed_bound_is_contradicted() -> dict[str, object]:
    """The arithmetic of the shortfall, and what the measurement does to it."""
    t_bound = tightest_lower_bound_minutes()
    required_phi = required_penetration(_nitrosourea_rate_per_day(), _guarded_bar())
    allowed = the_allowed_equilibration_minutes()
    tau_measured = measured_equilibration_time_constant_minutes()
    _assumed_lo, assumed_hi = BRAIN_EQUILIBRATION_MINUTES
    assumed_phi_pessimistic = penetration_fraction(assumed_hi, t_bound)
    measured_lo, measured_hi = corrected_phi_bracket_on_measured_equilibration()
    return {
        "chemical_half_life_bound_minutes": t_bound,
        "nitrosourea_rate_per_day": _nitrosourea_rate_per_day(),
        "guarded_bar_per_day": _guarded_bar(),
        "required_phi": required_phi,
        "allowed_equilibration_minutes": allowed,
        "assumed_equilibration_minutes": BRAIN_EQUILIBRATION_MINUTES,
        "assumed_ceiling_exceeds_the_allowance_by": assumed_hi / allowed,
        "assumed_phi_pessimistic": assumed_phi_pessimistic,
        "shortfall_absolute": required_phi - assumed_phi_pessimistic,
        "shortfall_relative": (required_phi - assumed_phi_pessimistic) / required_phi,
        "measured_equilibration_minutes": tau_measured,
        "measured_phi_pessimistic_after_tenfold_penalty": measured_lo,
        "measured_phi_optimistic": measured_hi,
        "the_pessimistic_end_now_clears": measured_lo >= required_phi,
        "it_was_the_assumption_and_not_the_tissue": (
            "the bracket's only remaining width after report 178 was the equilibration time, and "
            "that term was the one quantity in the chain carrying no measurement at all"
        ),
        "statement": THE_ASSUMED_CEILING_IS_CONTRADICTED_BY_A_MEASUREMENT,
    }


def the_breaking_inflation() -> dict[str, object]:
    """By what factor the transfer would have to be wrong to change the conjunct's verdict."""
    tau = measured_equilibration_time_constant_minutes()
    allowed = the_allowed_equilibration_minutes()
    return {
        "measured_equilibration_minutes": tau,
        "allowed_equilibration_minutes": allowed,
        "breaking_factor": allowed / tau,
        "penalty_actually_applied": ADVERSE_TRANSFER_INFLATION,
        "margin_left_after_the_applied_penalty": allowed / (tau * ADVERSE_TRANSFER_INFLATION),
        "why_it_is_reported_this_way": (
            "a favourable correction to a load-bearing bound should be argued by its margin, not "
            "by its point estimate. The sweep applies a tenfold adverse penalty and still returns "
            "ROBUSTLY_CLOSED; the figure an objector needs to beat is the breaking factor"
        ),
        "what_would_actually_beat_it": (
            "a measured brain equilibration time constant for a chloroethylnitrosourea above the "
            "allowance, in any species -- not an argument that the transfer is imperfect, because "
            "the margin is sized for imperfection"
        ),
    }


def the_slow_controls_rule_out_an_assay_floor() -> dict[str, object]:
    """Why 0.8 min is a measurement and not the shortest interval the method could report."""
    return {
        "fast_compounds_minutes": (
            BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES,
            THIOTEPA_TRANSCAPILLARY_HALF_TIME_MINUTES,
        ),
        "slow_compounds_minutes_at_least": SLOW_CONTROL_HALF_TIME_MINUTES_AT_LEAST,
        "dynamic_range_demonstrated_fold": (
            SLOW_CONTROL_HALF_TIME_MINUTES_AT_LEAST / BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES
        ),
        "the_control": (
            "hydroxyurea and methotrexate were run in the same preparation and their "
            "extracellular-space--transcapillary exchange half-time was estimated at greater than "
            "two hours. A method that resolves two-hour exchange is not reporting 0.8 min as its "
            "detection floor, so the fast figure is a property of the compound"
        ),
        "the_contrast_is_the_point": (
            "the same experiment separates lipophilic alkylators (sub-minute) from hydrophilic "
            "antimetabolites (hours) by more than two orders of magnitude, which is the "
            "physiological expectation and is what makes the assignment to BCNU credible"
        ),
    }


def the_three_transfers() -> tuple[dict[str, object], ...]:
    """Every transfer this correction rests on, with its direction stated."""
    return (
        {
            "axis": "species",
            "from": "rhesus monkey caudate nucleus",
            "to": "dog brain",
            "direction": "NOT ARGUED TIGHT -- absorbed by the margin",
            "note": (
                "brain capillary density and perfusion are of the same order across large "
                "mammals, but no canine measurement is claimed and none is needed: the breaking "
                "factor is 42.5-fold and no plausible primate-to-dog scaling is that large"
            ),
        },
        {
            "axis": "agent",
            "from": "carmustine (BCNU)",
            "to": "the programme's nitrosourea arm",
            "direction": "CONSERVATIVE -- the bound is used on a MORE lipophilic congener",
            "note": (
                "lomustine is more lipophilic than carmustine, so its permeability-surface product "
                "should be at least BCNU's and its equilibration time constant at most BCNU's. "
                "Applying BCNU's figure to it is therefore an upper bound on the time constant, "
                "which is the direction the conjunct needs bounded"
            ),
        },
        {
            "axis": "direction of flux",
            "from": "brain extracellular fluid to blood (efflux)",
            "to": "blood to brain extracellular fluid (influx)",
            "direction": "COULD RUN ADVERSE -- declared, and absorbed by the margin",
            "note": (
                "equal either way for passive transcapillary diffusion, since the "
                "permeability-surface product is a property of the barrier and not of the "
                "gradient. An active efflux transporter would make measured efflux faster than "
                "influx; for a small lipophilic non-substrate that asymmetry is not a 40-fold "
                "effect, which is what it would have to be"
            ),
        },
    )


def the_symmetry_assumption() -> dict[str, str]:
    """The one stipulation that is not a measurement, stated on its own."""
    return {
        "stipulation": (
            "that the transcapillary permeability-surface product measured for efflux from brain "
            "extracellular fluid also bounds influx from blood"
        ),
        "why_it_holds": (
            "for passive diffusion the permeability-surface product is a property of the barrier, "
            "not of the direction of the gradient, so the same PS governs both"
        ),
        "how_it_could_fail": (
            "an ATP-binding-cassette efflux transporter accepting the compound would make efflux "
            "faster than influx, and an efflux-derived half-time would then understate the influx "
            "time constant"
        ),
        "why_the_failure_does_not_decide": (
            "the asymmetry would have to be about 40-fold to carry the time constant past the "
            "allowance. Chloroethylnitrosoureas are small, uncharged and highly lipid-soluble, "
            "which is the profile of a non-substrate, and no such asymmetry is reported"
        ),
        "status": (
            "DECLARED, not measured. It is the single load-bearing stipulation of this module and "
            "is carried in the claim's stipulated_inputs"
        ),
    }


def sweep_penetration_on_the_measured_equilibration() -> RobustnessResult:
    """The barrier sweep over the bracket the MEASURED equilibration gives, at the guarded bar.

    The predicate is report 180's matched one -- the nitrosourea's penetration against the
    nitrosourea's own rate -- and the bar is report 202's guarded bar, both read from their owners.
    The swept range carries the tenfold adverse penalty, so a ROBUSTLY_CLOSED verdict here is a
    verdict across the penalty and not at the measurement's point value.
    """
    required_phi = required_penetration(_nitrosourea_rate_per_day(), _guarded_bar())
    lo, hi = corrected_phi_bracket_on_measured_equilibration()
    return sweep(
        "CNS penetration phi, on the MEASURED brain equilibration time (PMID 810575)",
        lo,
        hi,
        lambda phi: phi >= required_phi,
        contingent_on=(
            (
                f"a {ADVERSE_TRANSFER_INFLATION:.0f}-fold adverse penalty on the measured time "
                f"constant, applied before sweeping"
            ),
            (
                "the efflux-to-influx symmetry stipulation in the_symmetry_assumption(), the only "
                "load-bearing step here that is not a measurement"
            ),
            (
                "the margin-guarded bar and the nitrosourea's own systemic rate, per reports 202 "
                "and 180"
            ),
        ),
    )


def why_the_measured_equilibration_does_not_close_l6() -> dict[str, object]:
    """What meeting the barrier conjunct would and would not do to the route."""
    return {
        "conjuncts_unmet_before": ("barrier", "magnitude", "binding_stratum_served"),
        "conjuncts_unmet_after_wiring": ("magnitude", "binding_stratum_served"),
        "n_unmet_after": 2,
        "the_stratum_mismatch": THE_BARRIER_CONJUNCT_IS_NOT_THE_BINDING_STRATUM_S_BARRIER,
        "the_binding_stratum_s_own_barrier": (
            "measured separately and adversely by report 216: intravenous tracer absent from dog "
            "endoneurial space at the compartment's thinnest point (PMID 8235811). Nothing in this "
            "module speaks to it"
        ),
        "the_structural_guarantee": (
            "_status_from_conjunction is monotone downward, so even a ROBUSTLY_CLOSED barrier "
            "sweep yields PARTIAL while any conjunct is unmet. There is no path from this "
            "measurement to a CLOSED L6, by construction and not by discipline"
        ),
        "route_status": (
            "L6 stays PARTIAL and the lymphoma programme stays NOT DURABLE. Read "
            "program_closure_summary(); do not assert it"
        ),
        "the_honest_direction_of_this_finding": (
            "EASIER, and it is the second of this sequence that is -- report 217 was the first. "
            "It retires an assumption, it does not retire the route"
        ),
    }


def what_wiring_this_would_touch() -> dict[str, object]:
    """The inventory a wiring act needs, declared rather than discovered during it."""
    return {
        "what_is_NOT_touched": (
            (
                "cns_kinetics.BRAIN_EQUILIBRATION_MINUTES, which stays as the assumed span. "
                "Changing it would move every consumer at once, which is the one-parameter "
                "re-blessing report 199 built its gate against"
            ),
            (
                "measured_phi_bracket(), the retired shared reading. Its nine unadjudicated "
                "consumers carry 96 test-pinned conclusions and are report 201's separate debt"
            ),
            (
                "corrected_phi_bracket(), which keeps computing report 178's correction on the "
                "assumed equilibration span, so its thirteen readers are unchanged"
            ),
        ),
        "what_wiring_WOULD_touch": (
            (
                "_decide_l6's barrier conjunct: met False -> True, with this module's evidence and "
                "its three transfers cited. PERFORMED in report 221"
            ),
            (
                "_decide_l6's deciding sweep: sweep_measured_penetration(bar=guarded), currently "
                "PARAMETER_SENSITIVE at 0.8447, replaced by this module's ROBUSTLY_CLOSED sweep so "
                "that exactly one sweep still decides the route (report 105's convention)"
            ),
            (
                "SIX test assertions that read the live conjunct set or the live sweep: the two "
                "that pin set(unmet) == {barrier, magnitude, binding_stratum_served}, the one that "
                "pins the conjunct names, the one that pins barrier.met is False, the one that "
                "pins conjuncts_now as that same triple, and the one that pins the route's sweep "
                "closed_fraction at 0.8447. The four pins on corrected_phi_bracket()[0] = 0.613447 "
                "do NOT move, because that function keeps reading the assumed span"
            ),
            (
                "TWENTY-ONE references across the package's own prose and structured fields that "
                "name barrier among L6's unmet conjuncts, spread over the 33 modules that mention "
                "an unmet conjunct. Each is a recorded conclusion of a report, and each has to be "
                "adjudicated on whether its finding survives the conjunct being met -- most will, "
                "because they are about the other two conjuncts or about structure, but 'most "
                "will' is not an audit"
            ),
        ),
        "n_test_assertions_that_move": 6,
        "n_prose_and_field_references_to_adjudicate": 21,
        "n_modules_mentioning_an_unmet_conjunct": 33,
        "what_the_wiring_cannot_do": (
            "promote L6. Two conjuncts stay unmet and the status gate is monotone downward"
        ),
        "why_it_is_not_performed_here": (
            "re-blessing twenty-one recorded conclusions by moving one parameter is the defect "
            "report 199 built its gate against, and measured_phi_bracket() deliberately still "
            "returns its retired reading for exactly that reason. The package's own precedent is "
            "report 178 finding the correction and report 200 wiring it only after the predicate "
            "defect was separately fixed. The wiring is the next act and it is an adjudication, "
            "not an edit"
        ),
        "why_it_is_inventoried_here": (
            "because the act is a favourable change to a load-bearing bound, and the reader should "
            "be able to check the blast radius against this list rather than reconstruct it"
        ),
    }


def measured_brain_equilibration_claim() -> Claim:
    """The claim: the equilibration ceiling is measured, and it meets the barrier conjunct."""
    return Claim(
        name="brain equilibration time constant for a chloroethylnitrosourea",
        statement=(
            "The brain transcapillary exchange half-time for BCNU is 0.8 min in rhesus caudate "
            "nucleus (PMID 810575), a time constant of 1.154 min in the same units as "
            "BRAIN_EQUILIBRATION_MINUTES. L6's barrier conjunct allows 49.05 min at the "
            "nitrosourea's own rate against the guarded bar, so the measured value meets it with a "
            "42.5-fold margin and survives a tenfold adverse transfer penalty. The 7.05% shortfall "
            "was a property of an assumed ceiling, not of the tissue."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 810575 (Blasberg, Patlak, Fenstermacher, J Pharmacol Exp Ther 195(1):73-83, "
                "1975), ventriculocisternal perfusion in rhesus monkey, caudate nucleus"
            ),
            note=(
                "FAVOURABLE-direction transfer to a load-bearing bound, which is why all three "
                "transfers are named and the breaking factor is reported. The figure is read from "
                "the indexed abstract; the primary article is not in PubMed Central and was not "
                "retrieved, so no value beyond those the abstract states is used."
            ),
            transfer_direction=(
                "FAVOURABLE to the route on the species axis (rhesus to dog, not argued tight and "
                "absorbed by a 42.5-fold margin); CONSERVATIVE on the agent axis (BCNU's figure "
                "bounds a MORE lipophilic congener, so it is an upper bound on the time constant); "
                "and POTENTIALLY ADVERSE on the flux axis (efflux measured, influx bounded), which "
                "holds for passive diffusion and would need a 40-fold asymmetry to decide"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the intravascular/intraparenchymal stratum, which is the one the barrier conjunct "
                "serves. Report 208 established it is NOT the binding peripheral-nerve stratum, "
                "whose own barrier report 216 measured adversely, so the claim is scoped to the "
                "stratum it describes and claimed for no other"
            ),
            transferred_value=BCNU_TRANSCAPILLARY_HALF_TIME_MINUTES,
            transferred_from=(
                "rhesus monkey caudate nucleus, BCNU, extracellular fluid--transcapillary exchange "
                "half-time, 0.8 min (PMID 810575)"
            ),
            stipulated_inputs=(
                (
                    "that the transcapillary permeability-surface product measured for efflux from "
                    "brain extracellular fluid also bounds influx from blood -- true for passive "
                    "diffusion, declared in the_symmetry_assumption(), and the single load-bearing "
                    "step here that is not a measurement"
                ),
                (
                    "that lomustine's permeability-surface product is at least carmustine's, on "
                    "lipophilicity, which makes the agent transfer a bound rather than an estimate"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "barrier", "equilibration", "transfer", "favourable"),
    )


def decide_measured_brain_equilibration() -> dict[str, object]:
    """The module's summary: the shortfall, the measurement, the margin, and the limits of both."""
    return {
        "contradiction": the_assumed_bound_is_contradicted(),
        "breaking_inflation": the_breaking_inflation(),
        "assay_control": the_slow_controls_rule_out_an_assay_floor(),
        "transfers": the_three_transfers(),
        "symmetry": the_symmetry_assumption(),
        "sweep": sweep_penetration_on_the_measured_equilibration(),
        "route_effect": why_the_measured_equilibration_does_not_close_l6(),
        "wiring_inventory": what_wiring_this_would_touch(),
        "claim": measured_brain_equilibration_claim(),
    }


def what_the_measured_equilibration_does_not_establish() -> tuple[str, ...]:
    """Thirteen limits."""
    return (
        (
            "It does not close L6. Two conjuncts -- magnitude and binding_stratum_served -- stay "
            "unmet and the status gate is monotone downward, so the route stays PARTIAL."
        ),
        (
            "It does not address the binding stratum's barrier at all. Report 208 scoped this "
            "conjunct to the intravascular/intraparenchymal stratum and report 216 measured the "
            "peripheral nerve's barrier separately and adversely."
        ),
        (
            "No canine measurement is supplied. The figure is primate, and the species transfer is "
            "not argued to be tight -- it is argued to be absorbed by a 42.5-fold margin."
        ),
        (
            "The figure is read from PMID 810575's indexed abstract. The primary article is not in "
            "PubMed Central and was not retrieved, so the experiment's own error bounds, if it "
            "states any, are not in hand and none is asserted here."
        ),
        (
            "The measurement carries no dispersion. The tenfold adverse inflation is a DECLARED "
            "penalty, not a confidence interval, and should not be read as one."
        ),
        (
            "The efflux-to-influx symmetry is stipulated, not measured. It is the single "
            "load-bearing step here that is not a measurement."
        ),
        (
            "The agent transfer rests on lomustine being more lipophilic than carmustine, which "
            "makes BCNU's figure a bound rather than an estimate. No measured lomustine brain "
            "permeability is cited, and none was found."
        ),
        (
            "Nothing is rewired. BRAIN_EQUILIBRATION_MINUTES keeps its assumed span, "
            "corrected_phi_bracket() keeps reading it, and _decide_l6's conjunct and sweep are "
            "unchanged by this module. The wiring act is inventoried -- six test assertions and "
            "twenty-one recorded conclusions to adjudicate -- and is the next act, not this one."
        ),
        (
            "It does not pay report 201's debt. measured_phi_bracket()'s nine unadjudicated "
            "consumers and their 96 test-pinned conclusions are untouched and still owed."
        ),
        (
            "The chemical half-life bound of 66 min it is combined with is itself report 178's "
            "one-sided inference from three human CSF observations, and that transfer is not "
            "re-audited here."
        ),
        (
            "The distribution space of 64 microlitres per 100 mg is reported for completeness and "
            "is not used in any derivation, because the exchange half-time already contains it."
        ),
        (
            "The 1975 vintage of the measurement is not treated as a defect, but no attempt is "
            "made here to find a modern replication, and none is claimed to exist or not to exist."
        ),
        (
            "This is the second EASIER finding in a sequence of mostly HARDER ones, and the asymmetry "
            "is itself worth suspicion: it is recorded with its breaking factor precisely so a "
            "reader can attack the number rather than the direction."
        ),
    )
