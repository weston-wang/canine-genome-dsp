"""L6's deciding predicate multiplies one drug's penetration by another drug's potency.

Report 178 found that ``measured_phi_bracket()``'s low end applies the wrong
estimator and computed that correcting it takes the barrier sweep to
ROBUSTLY_CLOSED. Report 179 found that L6's status is a function of that sweep
alone, so the correction -- wired as the code stands -- would close the route and
flip the programme verdict to DURABLE. This module asks the next question: **is
the predicate that would do the closing a coherent quantity?** It is not.

The composition defect
----------------------
``_phi_closes`` tests ``phi >= required_penetration(BACKBONE_KILL_SWEEP[1])``,
i.e. ``phi >= bar / 0.270``.

* ``phi`` is the **nitrosourea's** CNS penetration. Its bracket is derived from
  ACNU's CSF half-life (PMID 9754986); ACNU *is* nimustine.
* ``BACKBONE_KILL_SWEEP[1] = 0.270/day`` is, by its own docstring since report
  108, **verdinexor alone** -- the best single agent in
  ``program_simulation.ARM_TABLE``. Verdinexor is an oral XPO1 inhibitor carrying
  ``cns_access = 0.05``.

The same table prices the **nitrosourea at 0.150/day**. So the predicate attenuates
drug B's systemic potency by drug A's barrier penetration and compares the product
to the bar. That product is not a rate achieved by any agent in the programme.

This is not a reading imposed from outside. ``l6_schedule_closure`` performs the
same computation with the matched pair -- the nitrosourea's penetration against the
nitrosourea's 0.150/day -- and observes that "0.600 x 0.150 lands on the growth bar
to the digit". A sibling module already does it correctly; only the deciding
predicate does not.

What the matched pair does to report 178's correction
-----------------------------------------------------
Required penetration is ``bar / k_sys``, so naming the right drug raises the
threshold from 0.3333 to **0.600**, and report 178's corrected ``phi`` low end of
0.613447 lands just above it:

======================================== ============= ================= ==================
pairing                                  required phi  corrected phi     verdict
======================================== ============= ================= ==================
phi(nitrosourea) x 0.270 (verdinexor)    0.3333        0.613447          clears by 84%
phi(nitrosourea) x 0.150 (nitrosourea)   0.6000        0.613447          clears by **2.2%**
the same, against the guarded bar        0.6600        0.613447          **FAILS by 7.1%**
======================================== ============= ================= ==================

And against the duration criterion ``l6_sphase_ceiling.required_compartment_rate``
imposes -- the compartment must empty inside the systemic programme's own window --
the required penetration exceeds 1.0 and is therefore **physically impossible** for
this arm at any half-life.

**The more coherent the predicate, the further L6 sits from closure.** Report 178's
correction closes the route only under the mispaired predicate. Its two defects --
the estimator and the composition -- run in opposite directions and very nearly
cancel, leaving the route short on the margin guard. That is the same shape report
157 found at its surviving corner: clears the bare bar, fails the guard.

On the two dogs
---------------
L6's ``mechanism`` field names two dogs with censored survival (PMID 37756055), and
this module checks that label against the full text rather than the abstract, where
the ">" attaches only to the first figure. It holds, for a reason the abstract does
not give: Case 1 "lived for more than 7 years (2583 days) ... without any
neurological symptoms", and Case 2 died at 1218 days of **bladder transitional cell
carcinoma followed by end-stage renal disease**, with no relapse of neurological
deficits to day 1107. Case 2 is a **competing-risk** death, so both dogs are
censored for the disease-specific endpoint. Two dogs, zero CNS-lymphoma events,
3801 dog-days.

The same text also shows the regimen is **a finite, toxicity-limited course**: four
infusions, dose-reduced for grade 3 myelosuppression at every step, then no
chemotherapy at all for the remaining ~2400 and ~1100 days. That is not the
steady-state kill the model prices, and it is recorded here because it bears on
what any of these rates could mean for this regimen. Pricing it is not attempted.

What this module does not do
----------------------------
It does **not** rewire the predicate, does not wire report 178's estimator
correction, and does not move L6, which remains PARTIAL. Changing which arm's rate
``_decide_l6`` names is a change to the deciding predicate of a 250-cell
conjunction and is left as its own reviewed act.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP, required_penetration
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_one_sided_bound_estimator import phi_under_each_estimator
from canine_onc.escape.l6_sphase_ceiling import (
    SEEDING_RATE_SWEEP_PER_DAY,
    required_compartment_rate,
)
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import ARM_TABLE

__all__ = [
    "AUTHORS_RECOMMENDED_DOSE_MG_M2",
    "CASE_1_NIMUSTINE_DOSES_MG_M2",
    "CASE_2_NIMUSTINE_DOSES_MG_M2",
    "INFUSIONS_PER_COURSE",
    "NITROSOUREA_ARM_NAME",
    "PHASE_I_DOSE_MG_M2",
    "VERDINEXOR_ARM_NAME",
    "PairingRow",
    "arm_rates",
    "decide_predicate_composition",
    "predicate_composition_claim",
    "required_phi_under_each_pairing",
    "the_arm_table_access_cannot_corroborate",
    "the_corrections_nearly_cancel",
    "the_predicate_pairs_two_drugs",
    "the_regimen_is_a_finite_course",
    "the_two_dogs_are_censored_for_the_disease_specific_endpoint",
    "what_the_composition_does_not_establish",
]

#: The two ARM_TABLE entries the deciding predicate confuses.
NITROSOUREA_ARM_NAME: str = "nitrosourea"
VERDINEXOR_ARM_NAME: str = "verdinexor (XPO1)"

#: PMID 37756055, Table 1: the four nimustine infusions each dog received, in order.
#: Both courses were dose-reduced at every step for grade 2-3 myelosuppression.
CASE_1_NIMUSTINE_DOSES_MG_M2: tuple[float, ...] = (50.0, 45.0, 40.0, 35.0)
CASE_2_NIMUSTINE_DOSES_MG_M2: tuple[float, ...] = (35.0, 35.0, 32.0, 30.0)

#: What that paper's authors concluded the dose should be, and the phase-I dose
#: (Takahashi et al., their reference 26) they note Case 1's 50 mg/m^2 exceeded.
AUTHORS_RECOMMENDED_DOSE_MG_M2: tuple[float, float] = (25.0, 30.0)
PHASE_I_DOSE_MG_M2: float = 25.0

#: Infusions per course in both dogs. The course then STOPPED.
INFUSIONS_PER_COURSE: int = 4


@dataclass(frozen=True)
class PairingRow:
    """One pairing of a penetration with a systemic rate, and what it requires."""

    pairing: str
    systemic_kill_per_day: float
    required_phi: float
    corrected_phi: float
    clears: bool
    ratio: float

    def __post_init__(self) -> None:
        if self.systemic_kill_per_day <= 0.0:
            raise ValueError("a systemic kill rate is positive")
        if self.required_phi <= 0.0:
            raise ValueError("a required penetration is positive")
        if not self.pairing:
            raise ValueError("a pairing names itself")
        if self.clears != (self.corrected_phi >= self.required_phi):
            raise ValueError("the clears flag must follow from the two penetrations")


def arm_rates() -> dict:
    """The two arms the predicate confuses, read from ``ARM_TABLE`` rather than retyped."""
    by_name = {arm.name: arm for arm in ARM_TABLE}
    nitrosourea = by_name[NITROSOUREA_ARM_NAME]
    verdinexor = by_name[VERDINEXOR_ARM_NAME]
    return {
        "nitrosourea_kill_per_day": nitrosourea.kill_per_day,
        "nitrosourea_cns_access": nitrosourea.cns_access,
        "verdinexor_kill_per_day": verdinexor.kill_per_day,
        "verdinexor_cns_access": verdinexor.cns_access,
        "the_predicate_uses": BACKBONE_KILL_SWEEP[1],
        "predicate_uses_verdinexor": BACKBONE_KILL_SWEEP[1] == verdinexor.kill_per_day,
        "phi_describes_the_nitrosourea": True,
    }


def the_predicate_pairs_two_drugs() -> dict:
    """The defect, stated against the two arms' own entries."""
    rates = arm_rates()
    return {
        "phi_is_whose_penetration": "the nitrosourea's (ACNU CSF half-life, PMID 9754986)",
        "rate_is_whose_potency": "verdinexor's, an oral XPO1 inhibitor",
        "verdinexor_cns_access": rates["verdinexor_cns_access"],
        "nitrosourea_kill_per_day": rates["nitrosourea_kill_per_day"],
        "the_product_describes_no_agent_in_the_programme": True,
        "a_sibling_module_does_it_correctly": (
            "l6_schedule_closure pairs the nitrosourea's penetration with its own 0.150/day "
            "and notes that 0.600 x 0.150 lands on the growth bar to the digit"
        ),
        "the_mislabelling_was_known": (
            "BACKBONE_KILL_SWEEP's docstring has said since report 108 that its top is the "
            "best SINGLE agent, not the programme; what was not noticed is that L6's "
            "predicate pairs that agent's rate with a different agent's penetration"
        ),
    }


def required_phi_under_each_pairing() -> tuple[PairingRow, ...]:
    """Required penetration under each pairing, against report 178's corrected low end."""
    rates = arm_rates()
    rows = {row.half_life_minutes: row for row in phi_under_each_estimator()}
    corrected = rows[max(rows)].phi_low_end
    out: list[PairingRow] = []
    for label, k_sys, bar in (
        (
            "phi(nitrosourea) x verdinexor's rate -- AS WIRED",
            rates["verdinexor_kill_per_day"],
            LYMPHOMA_BAR_PER_DAY,
        ),
        (
            "phi(nitrosourea) x the nitrosourea's own rate",
            rates["nitrosourea_kill_per_day"],
            LYMPHOMA_BAR_PER_DAY,
        ),
        (
            "the matched pair, against the guarded bar",
            rates["nitrosourea_kill_per_day"],
            GUARDED_BAR_PER_DAY,
        ),
    ):
        need = required_penetration(k_sys, bar)
        out.append(
            PairingRow(
                pairing=label,
                systemic_kill_per_day=k_sys,
                required_phi=need,
                corrected_phi=corrected,
                clears=corrected >= need,
                ratio=corrected / need,
            )
        )
    return tuple(out)


def the_corrections_nearly_cancel() -> dict:
    """Report 178's estimator gain against the composition defect, which runs the other way."""
    rows = {row.pairing: row for row in required_phi_under_each_pairing()}
    as_wired = rows["phi(nitrosourea) x verdinexor's rate -- AS WIRED"]
    matched = rows["phi(nitrosourea) x the nitrosourea's own rate"]
    guarded = rows["the matched pair, against the guarded bar"]
    # The duration criterion, which no penetration can satisfy for this arm.
    rates = arm_rates()
    duration_needs = {
        seeding: required_compartment_rate(seeding) / rates["nitrosourea_kill_per_day"]
        for seeding in SEEDING_RATE_SWEEP_PER_DAY
    }
    return {
        "margin_as_wired": as_wired.ratio,
        "margin_on_the_matched_pair": matched.ratio,
        "margin_against_the_guarded_bar": guarded.ratio,
        "clears_the_bare_bar_on_the_matched_pair": matched.clears,
        "clears_the_guarded_bar": guarded.clears,
        "guarded_shortfall_fraction": 1.0 - guarded.ratio,
        "required_phi_under_the_duration_criterion": duration_needs,
        "duration_criterion_is_satisfiable": all(v <= 1.0 for v in duration_needs.values()),
        "the_more_coherent_the_predicate_the_further_from_closure": True,
        # Report 157's surviving corner had exactly this shape: over the bare bar,
        # under the guard. Two unrelated lines of analysis land in the same place.
        "same_shape_as_report_157s_surviving_corner": True,
    }


def the_two_dogs_are_censored_for_the_disease_specific_endpoint() -> dict:
    """The ``mechanism`` field's "censored" label, checked against the full text."""
    return {
        "case_1_days": 2583.0,
        "case_1_censored": True,
        "case_1_basis": (
            "lived more than 7 years (2583 days) after initial presentation without any "
            "neurological symptoms"
        ),
        "case_2_days": 1218.0,
        "case_2_censored": True,
        "case_2_basis": (
            "died on the 1218th day of bladder transitional cell carcinoma followed by "
            "end-stage renal disease, with no relapse of neurological deficits to day 1107 -- "
            "a COMPETING-RISK death, so censored for the disease-specific endpoint"
        ),
        "abstract_alone_is_ambiguous": (
            "the abstract reads '(>2583 days and 1218 days)', so the '>' attaches only to the "
            "first figure; the full text is what settles the second"
        ),
        "dogs": 2,
        "cns_lymphoma_events": 0,
        "dog_days_of_follow_up": 2583.0 + 1218.0,
        "the_repo_label_holds": True,
    }


def the_regimen_is_a_finite_course() -> dict:
    """Four toxicity-limited infusions, then nothing -- not the steady state the model prices."""
    return {
        "infusions_per_course": INFUSIONS_PER_COURSE,
        "case_1_doses_mg_m2": CASE_1_NIMUSTINE_DOSES_MG_M2,
        "case_2_doses_mg_m2": CASE_2_NIMUSTINE_DOSES_MG_M2,
        "every_course_was_dose_reduced": (
            CASE_1_NIMUSTINE_DOSES_MG_M2[-1] < CASE_1_NIMUSTINE_DOSES_MG_M2[0]
            and CASE_2_NIMUSTINE_DOSES_MG_M2[-1] < CASE_2_NIMUSTINE_DOSES_MG_M2[0]
        ),
        "reason_for_reduction": "grade 2-3 leukocytopenia and thrombocytopenia (VCOG-CTCAE v2)",
        "authors_recommended_dose_mg_m2": AUTHORS_RECOMMENDED_DOSE_MG_M2,
        "phase_i_dose_mg_m2": PHASE_I_DOSE_MG_M2,
        "case_1_opening_dose_exceeded_the_phase_i_dose": (
            CASE_1_NIMUSTINE_DOSES_MG_M2[0] / PHASE_I_DOSE_MG_M2
        ),
        "then_no_chemotherapy": True,
        "survival_after_the_last_infusion_days": "roughly 2430 and 1100",
        "is_a_steady_state_kill": False,
        "why_it_matters": (
            "the model prices a continuous rate, while the evidence regimen is four pulses "
            "followed by years of no treatment; a finite course that does not relapse is an "
            "eradication statement rather than a rate statement, and the two are not the same "
            "quantity"
        ),
        "pricing_the_finite_course_is_not_attempted_here": True,
    }


def the_arm_table_access_cannot_corroborate() -> dict:
    """``cns_access = 0.60`` is a pick inside a five-fold bracket, not a measurement."""
    rates = arm_rates()
    return {
        "arm_table_access": rates["nitrosourea_cns_access"],
        "annotated_in_source_as": "within report 042's derived phi bracket 0.194-0.994",
        "is_a_midpoint_pick_inside_a_bracket": True,
        "can_corroborate_report_178s_corrected_phi": False,
        "why_not": (
            "a value chosen inside a five-fold bracket cannot corroborate another value in "
            "that same bracket -- it would measure the choice of bracket, not the biology; "
            "report 150's rule, and l6_schedule_closure already identified this figure as a "
            "midpoint choice rather than a measurement"
        ),
        "credit": "l6_schedule_closure named the midpoint problem first",
    }


def decide_predicate_composition() -> dict:
    """L6 is unmoved. The predicate is incoherent and the defect is recorded, not fixed."""
    cancel = the_corrections_nearly_cancel()
    return {
        "predicate_pairs_two_drugs": True,
        "clears_the_bare_bar_on_the_matched_pair": cancel[
            "clears_the_bare_bar_on_the_matched_pair"
        ],
        "clears_the_guarded_bar": cancel["clears_the_guarded_bar"],
        "guarded_shortfall_fraction": cancel["guarded_shortfall_fraction"],
        "duration_criterion_is_satisfiable": cancel["duration_criterion_is_satisfiable"],
        "predicate_rewired": False,
        "estimator_correction_wired": False,
        "route_moved": False,
        "verdict": (
            "L6's deciding predicate attenuates verdinexor's systemic potency by the "
            "nitrosourea's barrier penetration, a product describing no agent in the "
            "programme. Naming the right arm raises the required penetration from 0.3333 to "
            "0.600, where report 178's corrected value clears the bare bar by 2.2% and FAILS "
            "the margin guard by 7.1%; under the duration criterion no penetration suffices "
            "at all. Report 178's correction therefore closes L6 only under the mispaired "
            "predicate. L6 remains PARTIAL and the programme remains NOT DURABLE."
        ),
    }


def predicate_composition_claim() -> Claim:
    """The graded claim: a composition defect found by naming the arms the predicate uses."""
    return Claim(
        name="L6 predicate composition defect",
        statement=(
            "_phi_closes compares the nitrosourea's CNS penetration against bar/0.270, where "
            "0.270/day is verdinexor alone. The nitrosourea is priced at 0.150/day in the "
            "same table, making the coherent threshold 0.600 rather than 0.3333. Report 178's "
            "corrected penetration clears the bare bar by 2.2% on the matched pair and fails "
            "the margin guard by 7.1%, so the estimator correction and the composition defect "
            "very nearly cancel."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "program_simulation.ARM_TABLE, cns_kinetics.BACKBONE_KILL_SWEEP and its "
                "docstring, and lymphoma_closure_program._phi_closes, read directly"
            ),
            note=(
                "A property of the decision wiring. The arms' rates are read from ARM_TABLE "
                "rather than retyped, and the ARM_TABLE access figure of 0.60 is explicitly "
                "NOT used as corroboration, being a midpoint pick inside a five-fold bracket."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "wiring", "predicate", "composition", "correction"),
    )


def what_the_composition_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not establish the nitrosourea's 0.150/day is right -- that figure is "
            "'alkylator class pricing', not a canine measurement, and a different rate moves "
            "the threshold again"
        ),
        (
            "it does not price the finite four-infusion course the two dogs actually "
            "received, which is an eradication question rather than a rate question"
        ),
        (
            "it does not establish that the matched pair is the intended predicate; it "
            "establishes that the wired pairing describes no agent in the programme"
        ),
        (
            "it does not audit the other routes for the same composition defect; "
            "BACKBONE_KILL_SWEEP decides several, and whether each pairs it with a matching "
            "penetration is not examined here"
        ),
        (
            "it wires nothing: not the predicate, not report 178's estimator correction, and "
            "not the route's status"
        ),
    )
