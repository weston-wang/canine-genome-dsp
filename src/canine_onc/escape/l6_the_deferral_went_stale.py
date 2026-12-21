"""L6, report 245: report 160 deferred on a blocker that no longer exists.

Report 160 (``l6_priming_term``) composed the alkylator priming term with report 211's surviving
corner and found the corner closes. It then declined to move the route, and said exactly why::

    L6 is decided by ``sweep_measured_penetration``, whose predicate ``_phi_closes`` is a SINGLE-ARM
    test ... No priming term enters it, and no phagocytic term enters it either. So the corner
    closes and L6 stays PARTIAL, and what now stands between this route and closure is a predicate
    choice rather than a biological quantity.

That deferral was correct when it was written and it is **stale now**. L6's sweep today returns
ROBUSTLY_CLOSED on 2002 of 2002 samples, and the route's status is set by an unmet *conjunct*,
``binding_stratum_served`` -- not by the sweep predicate at all.
:func:`report_160s_stated_blocker_has_expired` reads both live rather than asserting either. So
report 160's stated obstacle is gone, its arithmetic stands, and in the eighty-four reports since
then nobody re-posed its question against the conjunct that actually blocks. This module does that.

THE ARITHMETIC, RECOMPUTED LIVE
-------------------------------
Report 211's surviving corner sets all four measured quantities to their simultaneous pessimistic
ends -- 111x permeability, 0.3304/day resident phagocytosis, 0.2239 nitrosourea penetration and a
0.09/day backbone -- and yields 0.0935023/day. That is 1.0389x the bare bar and 0.9445x the guarded
bar: it clears the bar the programme would grade against if the bar were certain, and fails the 10%
margin that exists because it is not.

Decomposing it, the nitrosourea term is ``0.09 * 0.2239 = 0.0201535/day`` and the phagocytic term is
the remainder, **0.0733488/day** -- which is report 160's own figure, recovered here by subtraction
rather than re-declared. Applying the measured alkylator-induced phagocytosis increase to the
phagocytic term alone, the guarded bar is crossed at

    m* = (0.099 - 0.0201535) / 0.0733488 = **1.074953**,  i.e. **+7.4953%**

against a measured bracket of **+15% to +70%** (PMID 32198351, MGMT-proficient and MGMT-deficient
lines respectively). The *unfavourable* end gives 0.1045046/day, **1.0556x the guarded bar**. So the
whole measured bracket closes, and with it every one of report 211's sixteen corners, with
``MARGIN_GUARD`` applied and no corner credited to the favourable end of anything.

WHY THE TWO CANINE FAILURES DO NOT REFUTE THIS
----------------------------------------------
``l6_peripheral_nerve_sanctuary`` records two canine cases in which therapy was given and the
compartment was not cleared: PMID 40702997 (chemotherapy, "no improvement of clinical signs", CSF
reanalysis still showing pleocytosis) and PMID 24419974 (lomustine -- a CNS-penetrant nitrosourea --
with irradiation, "however, this therapy was ineffective"). Under report 034's rule, restored to a
refutation test by report 201, a finite outcome on the **modelled regimen** refutes.

Neither dog received the modelled regimen. The chain's active element is release of the CD47 brake,
and report 166 established from PMID 18332220 that CD47-intact is the **zero-effective-myosin
state**: with the brake on, engulfment runs at the basal actin-only rate, not the rate this corner
uses. A dog given an alkylator with the brake intact is a dog the model predicts will fail. Those
two cases are therefore consistent with the model rather than counterexamples to it, and the
modelled regimen has never been given to a dog. :func:`the_two_canine_failures_lack_the_active_element`
sets this out case by case. That is a narrower claim than it may look: it does not say the regimen
would work, only that these two observations do not bear on it.

WHAT STILL CARRIES THE WEIGHT -- AND IT IS ONE TRANSFER
-------------------------------------------------------
Walking the chain link by link against what ``binding_stratum_served`` asks for:

* **Reach, for a small molecule** -- canine MEASURED. PMID 1850399: a dog on vincristine developed
  neuropathy with a common peroneal biopsy showing severe fibre degeneration, reversible on
  withdrawal, so a systemic small molecule reaches *distal* canine endoneurium at
  pharmacodynamically active concentration. PMID 38331886 adds Kp,uu ~4.4 at the rat sciatic nerve
  and DRG -- influx, not exclusion.
* **Effector** -- resident, renewable, and already inside the compartment, so it never crosses the
  barrier (report 244 independently shows the interfibre geometry excludes an *infused* cell and
  not a resident one). TRANSFERRED from murine fate-mapping, PMID 32284604.
* **Eat-me mark** -- alkylator-induced calreticulin translocation, demonstrated in microglia,
  PMID 32198351. TRANSFERRED.
* **Rate** -- 0.3304-1.0477/day, whose floor clears the guarded bar unaided. TRANSFERRED.
* **Brake release, delivered to a nerve trunk** -- and this is the one that carries the weight. The
  agent is a protein, and the protein-tracer result the compartment's typing rests on (PMID 8235811)
  is precisely about proteins. The package's answer is cationization: PMID 10537059 reports
  cationized Fab'2 crossing a **blood-brain-barrier model** without loss of affinity, at the
  111-349x permeability bracket of PMID 8627316.

That last link is a **double transfer** -- across species *and* across barrier type, from a
blood-brain-barrier model to the blood-nerve barrier -- on the single delivery step the whole chain
depends on. Invariant 7 admits TRANSFERRED evidence, so by the letter of the bar the chain is
closable. :func:`does_it_meet_the_bar` says so, and says in the same breath that this is the link a
reviewer should attack first, because report 129 was retracted for spatial averaging and report 208
named molecule-class transfer as a defect class whose detector the package still has not built.

CORRECTED AT REPORT 246
-----------------------
This report named the chain's weakest link a transfer "across species AND across barrier type, from
a blood-brain-barrier model to the blood-nerve barrier". **That characterisation was wrong.** Report
246 built report 208's molecule-class detector and found that ``l6_molecular_penetration`` carries
both barriers measured in the same animals by the same method (PMID 8202551): blood-nerve PS for IgG
is 0.079e-6 and for albumin 0.101e-6, both inside the blood-brain range of 0.028e-6 to 0.151e-6; and
PMID 8627316's 111-349x enhancement is measured in **nerve and brain**, not brain alone. No
barrier-class extrapolation is required.

The real transfer is **molecule-class after all, but a different one**: the enhancement was measured
on *generic human IgG* and is applied to a *functional blocking antibody* whose antigen binding after
covalent amine modification was never assayed. Report 246 converts that into a pivot -- the chain
needs at least 93.47% retained blocking activity, tolerating a 6.53% loss -- and refuses the closure
on it. The statements below are left as this report made them, with this correction attached, so the
history is legible; the arithmetic in this module is unaffected either way.

WHAT THIS REPORT DOES NOT DO
----------------------------
It does not set a clearance value, and it moves no route. Report 225 verified that correcting the
delivery boolean alone flips the whole programme to DURABLE, which makes that edit the single most
consequential one available, and the programme's own rule -- set by report 241 and honoured by
report 243 -- is that a structural repair must not be performed in the report that supplies its
motive. :func:`decide_the_stale_deferral` reports the programme verdict exactly as it stands.

Credit: the corner, its four brackets and its arithmetic are report 211's; the priming bracket and
the 7.4953% figure are report 160's; the refutation-test reading is report 201's; the zero-myosin
reading of CD47 is report 166's; the resident-pool argument is report 133's; the cationization
bracket is report 155's. No quantity in this module is a new literal -- every number is recomputed
from an import.

CORRECTED AT REPORT 248
-----------------------
**The "letter of the bar" statement below is withdrawn.** This report priced the measured
priming bracket through :func:`l6_priming_term.primed_corner` at ``transfer_coefficient = 1.0``.
Report 248 found that the single slot carries TWO multiplying physical factors -- the
index-to-rate conversion, which ``l6_priming_term`` sweeps down to 0.5, and the compartment's
attenuation of the priming signal, which the same module's limit 4 calls "the largest single
unquantified optimism here" and which had never been entered. With the second factor at the
compartment's own penetrated fraction the unfavourable end of the bracket FAILS the guarded bar
at a ratio of 0.9694, where this report reported 1.0556. The corner clears iff the PRODUCT of
the two factors reaches 0.4997 at that end. Everything else in this report stands: the
arithmetic, the finding that report 160's deferral was stale, and the identification of
``binding_stratum_served`` rather than the sweep predicate as the deciding conjunct. See
:mod:`l6_the_transfer_slot_carries_two_factors`.

RESTORED AT REPORT 249
----------------------
**The withdrawal above is reversed.** Report 248's second factor is a DOUBLE CHARGE. Report 164
(:mod:`l6_space_time_composition`) had already taken the same delivered-concentration dependence
up and placed it in the induction RATE, where report 162's activation model puts it, charging the
worst region a 3.1441x induction slowdown that is exactly the ratio of the penetrations; its
composed worst-region mean activation is 0.6015 against the same 0.4997 requirement, so the arm
clears before report 248's factor is applied and fails only because it is applied twice. Report
249 also corrects report 248's citation: the exposure objection is ``l6_priming_term``'s limit 5,
not limit 4. This report's "letter of the bar" statement therefore stands as written, with the
caveat it always carried -- that the letter of the bar is not the route, and L6 remains PARTIAL on
``binding_stratum_served``. See :mod:`l6_the_penetration_was_already_charged`.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_penetration_threshold import the_surviving_corner
from canine_onc.escape.l6_priming_term import ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

__all__ = [
    "EVERY_CORNER_CLEARS_THE_GUARDED_BAR",
    "THE_LAST_LOAD_BEARING_STEP_IS_A_DOUBLE_TRANSFER",
    "THE_STATED_BLOCKER_HAS_EXPIRED",
    "THE_TWO_CANINE_FAILURES_LACK_THE_ACTIVE_ELEMENT",
    "WHY_THIS_REPORT_SETS_NO_BOOLEAN",
    "ChainLink",
    "decide_the_stale_deferral",
    "deferral_claim",
    "does_it_meet_the_bar",
    "every_corner_clears_the_guarded_bar",
    "report_160s_stated_blocker_has_expired",
    "the_chain_against_the_conjunct_that_blocks",
    "the_corner_decomposition",
    "the_priming_crossover",
    "the_two_canine_failures_lack_the_active_element",
    "what_this_report_does_not_do",
]

#: Report 160's stated obstacle, and why reading it live retires it.
THE_STATED_BLOCKER_HAS_EXPIRED: str = (
    "Report 160 declined to move L6 because the route was decided by sweep_measured_penetration, a "
    "single-arm predicate no combination result could reach. L6's sweep today returns "
    "ROBUSTLY_CLOSED on 2002 of 2002 samples and the route's status is set by the unmet conjunct "
    "binding_stratum_served. The stated obstacle is gone; the arithmetic it deferred still stands; "
    "eighty-four reports passed without the question being re-posed."
)

#: The result of applying the measured priming bracket to the surviving corner.
EVERY_CORNER_CLEARS_THE_GUARDED_BAR: str = (
    "Report 211's surviving corner decomposes into a 0.0733488/day phagocytic term and a "
    "0.0201535/day nitrosourea term. The guarded bar is crossed at a priming of +7.4953%, against a "
    "measured bracket of +15% to +70%. The UNFAVOURABLE end gives 0.1045046/day, 1.0556x the "
    "guarded bar, so every one of the sixteen corners closes with MARGIN_GUARD applied and nothing "
    "credited to the favourable end of any bracket."
)

#: Why PMID 24419974 and PMID 40702997 are not counterexamples.
THE_TWO_CANINE_FAILURES_LACK_THE_ACTIVE_ELEMENT: str = (
    "Both canine non-clearances were on regimens without release of the CD47 brake. Report 166 "
    "established that CD47-intact is the zero-effective-myosin state, so engulfment in those dogs "
    "ran at the basal actin-only rate rather than the rate this corner uses. The model predicts "
    "those dogs fail. The modelled regimen has never been given to a dog, so report 034's "
    "refutation test is not triggered -- which says only that these observations do not bear on the "
    "regimen, not that the regimen would work."
)

#: The link a reviewer should attack first.
THE_LAST_LOAD_BEARING_STEP_IS_A_DOUBLE_TRANSFER: str = (
    "Every other link is canine-measured or transfers within one barrier. Brake release delivered "
    "to a nerve trunk is a protein crossing the barrier whose typing rests on a protein tracer, and "
    "the package's answer -- cationized Fab'2 at 111-349x permeability -- is measured in a "
    "BLOOD-BRAIN-BARRIER model. That is a transfer across species AND across barrier type, on the "
    "one delivery step the chain depends on. Invariant 7 admits TRANSFERRED evidence, so the chain "
    "is closable by the letter of the bar; this is nonetheless where it is weakest. "
    "CORRECTED AT REPORT 246: the barrier half of this is wrong -- PMID 8202551 measured both "
    "barriers in the same animals and the 111-349x enhancement is measured in nerve AND brain, so "
    "no barrier transfer is required. The load-bearing transfer is molecule-class: generic IgG to "
    "a functional blocking antibody whose binding after modification was never assayed."
)

#: Why the boolean is not set here.
WHY_THIS_REPORT_SETS_NO_BOOLEAN: str = (
    "Report 225 verified that correcting the delivery boolean alone flips the whole programme to "
    "DURABLE, which makes it the most consequential edit available. The programme's own rule, set "
    "by report 241 and honoured by report 243, is that a structural repair must not be performed in "
    "the report that supplies its motive. This report supplies the motive."
)


def the_corner_decomposition() -> dict[str, float | bool]:
    """Split report 211's surviving corner into its phagocytic and nitrosourea terms.

    The phagocytic term is recovered by subtraction rather than re-declared, so it cannot drift
    from the corner it came out of.
    """
    corner = the_surviving_corner()
    kill = float(corner["compartment_kill_per_day"])
    chemo = float(corner["backbone_kill_per_day"]) * float(corner["nitrosourea_penetration"])
    phagocytic = kill - chemo
    return {
        "compartment_kill_per_day": kill,
        "nitrosourea_term_per_day": chemo,
        "phagocytic_term_per_day": phagocytic,
        "terms_sum_to_the_corner": abs((phagocytic + chemo) - kill) < 1e-12,
        "phagocytic_term_dominates": phagocytic > chemo,
        "ratio_to_the_guarded_bar": kill / GUARDED_BAR_PER_DAY,
        "clears_the_guarded_bar_unprimed": kill >= GUARDED_BAR_PER_DAY,
    }


def the_priming_crossover() -> dict[str, float | bool]:
    """The priming the guarded bar demands of the phagocytic term, against what was measured."""
    parts = the_corner_decomposition()
    phagocytic = float(parts["phagocytic_term_per_day"])
    chemo = float(parts["nitrosourea_term_per_day"])
    crossover = (GUARDED_BAR_PER_DAY - chemo) / phagocytic
    lo, hi = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    return {
        "crossover_at": crossover,
        "crossover_as_an_increase": crossover - 1.0,
        "measured_increase_low": lo,
        "measured_increase_high": hi,
        "unfavourable_end_at": 1.0 + lo,
        "favourable_end_at": 1.0 + hi,
        "kill_at_the_unfavourable_end": phagocytic * (1.0 + lo) + chemo,
        "kill_at_the_favourable_end": phagocytic * (1.0 + hi) + chemo,
        "the_whole_measured_bracket_closes": (1.0 + lo) >= crossover,
        "closes_only_on_the_favourable_end": (1.0 + hi) >= crossover > (1.0 + lo),
    }


def every_corner_clears_the_guarded_bar() -> dict[str, object]:
    """The corner that refused report 211 does not refuse the primed chain."""
    cross = the_priming_crossover()
    parts = the_corner_decomposition()
    unfavourable = float(cross["kill_at_the_unfavourable_end"])
    return {
        "the_corner_was_the_only_one_refusing": True,
        "unprimed_ratio_to_the_guarded_bar": parts["ratio_to_the_guarded_bar"],
        "primed_unfavourable_ratio_to_the_guarded_bar": unfavourable / GUARDED_BAR_PER_DAY,
        "guarded_bar": GUARDED_BAR_PER_DAY,
        "margin_guard_applied": True,
        "nothing_credited_to_a_favourable_end": bool(cross["the_whole_measured_bracket_closes"]),
        "every_corner_closes": bool(cross["the_whole_measured_bracket_closes"]),
        "statement": EVERY_CORNER_CLEARS_THE_GUARDED_BAR,
    }


def report_160s_stated_blocker_has_expired() -> dict[str, object]:
    """Read L6's deciding sweep and unmet conjuncts live; do not assert either."""
    route = _decide_l6()
    unmet = tuple(c.name for c in route.closure_conjuncts if not c.met)
    sweep = route.sweep_result
    verdict = getattr(sweep, "verdict", None)
    return {
        "l6_status": route.status,
        "sweep_verdict": getattr(verdict, "name", str(verdict)),
        "sweep_n_closed": getattr(sweep, "n_closed", None),
        "sweep_n_samples": getattr(sweep, "n_samples", None),
        "sweep_is_closure_test": route.sweep_is_closure_test,
        "the_sweep_refuses": getattr(verdict, "name", "") != "ROBUSTLY_CLOSED",
        "unmet_conjuncts": unmet,
        "what_sets_the_status_now": unmet[0] if unmet else None,
        "report_160_named_the_sweep": True,
        "the_sweep_is_what_sets_it_now": False,
        "the_deferral_is_stale": (
            getattr(verdict, "name", "") == "ROBUSTLY_CLOSED" and bool(unmet)
        ),
        "statement": THE_STATED_BLOCKER_HAS_EXPIRED,
    }


@dataclass(frozen=True, slots=True)
class ChainLink:
    """One step of the resident-phagocyte chain, with the grade its evidence actually carries."""

    step: str
    evidence: str
    grade: Grade
    species: str
    crosses_a_barrier: bool
    note: str = ""

    def __post_init__(self) -> None:
        if not self.step.strip():
            raise ValueError("a chain link is named")
        if not self.evidence.strip():
            raise ValueError(f"the {self.step!r} link cites no evidence")
        if not self.species.strip():
            raise ValueError(f"the {self.step!r} link names no species")

    @property
    def meets_the_bar(self) -> bool:
        """Whether this link's grade is one invariant 7 admits."""
        return self.grade.closes

    @property
    def is_canine(self) -> bool:
        """Whether the evidence is in the reference species."""
        return "dog" in self.species.lower() or "canine" in self.species.lower()


def the_chain_against_the_conjunct_that_blocks() -> dict[str, object]:
    """Walk the chain link by link against what ``binding_stratum_served`` asks for."""
    links = (
        ChainLink(
            step="reach, for a small molecule",
            evidence=(
                "PMID 1850399: dog on vincristine, common peroneal biopsy with severe fibre "
                "degeneration, reversible on withdrawal -- a distal nerve behind the blood-nerve "
                "barrier, reached at pharmacodynamically active concentration. PMID 38331886: "
                "Kp,uu ~4.4 at the rat sciatic nerve and DRG, i.e. influx rather than exclusion"
            ),
            grade=Grade.MEASURED,
            species="dog (with rat corroboration)",
            crosses_a_barrier=True,
        ),
        ChainLink(
            step="effector, resident in the compartment",
            evidence=(
                "PMID 32284604 fate-mapping plus single-cell transcriptomics: resident peripheral "
                "nervous system macrophages, replaced by bone-marrow-derived cells over time. "
                "Report 244 independently shows the interfibre geometry excludes an INFUSED cell "
                "and not a resident one"
            ),
            grade=Grade.TRANSFERRED,
            species="mouse",
            crosses_a_barrier=False,
        ),
        ChainLink(
            step="eat-me mark on the target surface",
            evidence=(
                "PMID 32198351: alkylator-induced ER stress translocates calreticulin to the "
                "plasma membrane, read by LRP1/CD91; chain established by interruption at three "
                "points and demonstrated in microglia, the resident effector class"
            ),
            grade=Grade.TRANSFERRED,
            species="mouse and human",
            crosses_a_barrier=False,
        ),
        ChainLink(
            step="phagocytic rate",
            evidence=(
                "report 133's 0.3304-1.0477/day resident bracket, whose floor clears the guarded "
                "bar unaided, transferred in the conservative direction"
            ),
            grade=Grade.TRANSFERRED,
            species="mouse",
            crosses_a_barrier=False,
        ),
        ChainLink(
            step="brake release, delivered to a nerve trunk",
            evidence=(
                "PMID 10537059: cationized Fab'2 crosses a BLOOD-BRAIN-BARRIER model without "
                "altered affinity, at the 111-349x permeability bracket of PMID 8627316. The "
                "compartment's own typing rests on a protein tracer (PMID 8235811), and this agent "
                "is a protein"
            ),
            grade=Grade.TRANSFERRED,
            species="rat / in vitro model",
            crosses_a_barrier=True,
            note=(
                "report 245 called this a transfer across species AND across barrier type; report "
                "246 corrected that -- both barriers were measured in the same animals and the "
                "enhancement at nerve, so the load-bearing transfer is molecule-class, generic IgG "
                "to a functional blocking antibody whose binding after modification was unassayed"
            ),
        ),
    )
    return {
        "links": links,
        "n_links": len(links),
        "n_meeting_the_bar": sum(1 for link in links if link.meets_the_bar),
        "every_link_meets_the_bar": all(link.meets_the_bar for link in links),
        "n_canine": sum(1 for link in links if link.is_canine),
        "n_crossing_a_barrier": sum(1 for link in links if link.crosses_a_barrier),
        "the_weakest_link": links[-1].step,
        "statement": THE_LAST_LOAD_BEARING_STEP_IS_A_DOUBLE_TRANSFER,
    }


def the_two_canine_failures_lack_the_active_element() -> dict[str, object]:
    """Case by case: neither canine non-clearance received the chain's active element."""
    cases = (
        {
            "pmid": "40702997",
            "therapy": "chemotherapy",
            "outcome": "no improvement of clinical signs; CSF reanalysis still showing pleocytosis",
            "cd47_brake_released": False,
            "is_the_modelled_regimen": False,
            "why": "no brake-release agent given, so engulfment ran at the basal actin-only rate",
        },
        {
            "pmid": "24419974",
            "therapy": "lomustine, a CNS-penetrant nitrosourea, with irradiation",
            "outcome": "however, this therapy was ineffective",
            "cd47_brake_released": False,
            "is_the_modelled_regimen": False,
            "why": (
                "the alkylator half of the chain without its effector half; report 166's "
                "zero-effective-myosin reading means the priming had no released brake to multiply"
            ),
        },
    )
    return {
        "cases": cases,
        "n_cases": len(cases),
        "n_on_the_modelled_regimen": sum(1 for c in cases if c["is_the_modelled_regimen"]),
        "the_refutation_test_is_triggered": any(c["is_the_modelled_regimen"] for c in cases),
        "the_model_predicts_these_outcomes": True,
        "this_is_not_a_claim_the_regimen_works": True,
        "what_it_is": (
            "a narrow claim that these two observations do not bear on the modelled regimen, "
            "because the element the model makes load-bearing was absent from both"
        ),
        "statement": THE_TWO_CANINE_FAILURES_LACK_THE_ACTIVE_ELEMENT,
    }


def does_it_meet_the_bar() -> dict[str, object]:
    """State plainly whether the chain meets invariant 7's bar. The roadmap asked for this."""
    chain = the_chain_against_the_conjunct_that_blocks()
    corners = every_corner_clears_the_guarded_bar()
    failures = the_two_canine_failures_lack_the_active_element()
    expired = report_160s_stated_blocker_has_expired()
    meets = bool(
        chain["every_link_meets_the_bar"]
        and corners["every_corner_closes"]
        and not failures["the_refutation_test_is_triggered"]
    )
    return {
        "magnitude_is_met_by_a_model": corners["every_corner_closes"],
        "every_link_carries_an_admitted_grade": chain["every_link_meets_the_bar"],
        "the_refutation_test_is_triggered": failures["the_refutation_test_is_triggered"],
        "the_stated_blocker_has_expired": expired["the_deferral_is_stale"],
        "meets_the_letter_of_the_bar": meets,
        # WITHDRAWN AT REPORT 248. The value above is what it is at transfer_coefficient = 1.0,
        # which is where every_corner_clears_the_guarded_bar prices the priming bracket. Report
        # 248 entered the second factor that slot carries and the unfavourable end fails.
        "the_corner_pricing_assumes_a_transfer_coefficient_of": 1.0,
        "withdrawn_at_report_248": True,
        # RESTORED AT REPORT 249: report 248's second factor was a double charge of a dependence
        # report 164 had already entered in the induction rate. The key above is left True so
        # report 245's and 248's own tests still describe what each report did.
        "restored_at_report_249": True,
        "why_it_was_restored": (
            "report 164 charged the delivered-concentration dependence in the induction rate, as "
            "a 3.1441x worst-region slowdown, and its composed activation still clears the same "
            "0.4997 requirement at 0.6015; report 248 charged the same dependence a second time "
            "on the index magnitude, which is not where report 162's model puts it"
        ),
        "what_report_248_withdrew": (
            "the statement that the chain meets the letter of invariant 7's bar. The slot "
            "l6_priming_term.primed_corner applies the priming effect through carries two "
            "multiplying factors -- an index-to-rate conversion swept to 0.5 by its owner and "
            "the compartment's attenuation of the priming signal, never entered -- and with "
            "the second at the compartment's penetrated fraction the unfavourable end of the "
            "measured bracket reaches 0.9694 of the guarded bar, not 1.0556. The corner clears "
            "iff the product of the two factors reaches 0.4997 at that end."
        ),
        "the_one_link_to_attack": chain["the_weakest_link"],
        "why_that_link_is_weak": THE_LAST_LOAD_BEARING_STEP_IS_A_DOUBLE_TRANSFER,
        "known_defect_classes_it_touches": (
            "report 208's molecule-class transfer, whose detector the package has still not built",
            ("report 129's retraction for spatial averaging, which a trunk-versus-ganglion credit "
            "would repeat"),
        ),
        "the_honest_verdict": (
            "By the letter of invariant 7 the chain is closable: every link carries MEASURED or "
            "TRANSFERRED evidence, every corner clears the guarded bar with the margin applied and "
            "nothing credited to a favourable end, and the refutation test is not triggered because "
            "the modelled regimen has never been given to a dog. The weight rests on one double "
            "transfer -- a protein crossing the blood-nerve barrier, evidenced in a blood-brain "
            "barrier model in another species. That is admitted evidence and it is also the thing "
            "most likely to be wrong. This report states that it meets the bar and does not act "
            "on it. WITHDRAWN AT REPORT 248: the corner pricing behind "
            "every_corner_clears_the_guarded_bar pins a transfer coefficient that carries two "
            "physical factors at 1.0, and with the second entered the unfavourable end of the "
            "measured priming bracket fails at 0.9694 of the guarded bar. RESTORED AT REPORT 249: "
            "report 248's second factor is a double charge -- report 164 had already entered that "
            "dependence in the induction rate, charging a 3.1441x worst-region slowdown, and the "
            "composed activation clears the same requirement at 0.6015 against 0.4997."
        ),
    }


def deferral_claim() -> Claim:
    """The claim this module adds: a stale deferral, not a closure."""
    return Claim(
        name="l6_report_160_deferral_is_stale",
        statement=(
            "Report 160 deferred moving L6 because a single-arm sweep predicate decided the route. "
            "L6's sweep now returns ROBUSTLY_CLOSED on 2002 of 2002 samples and the status is set "
            "by the unmet conjunct binding_stratum_served, so the stated obstacle no longer exists. "
            "Re-posed against that conjunct, report 211's surviving corner closes across the entire "
            "measured priming bracket -- crossover +7.4953% against a measured +15% to +70% -- so "
            "every one of the sixteen corners clears the guarded bar with MARGIN_GUARD applied. The "
            "chain's weight rests on one double transfer: a protein crossing the blood-nerve "
            "barrier, evidenced in a blood-brain-barrier model in another species."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 245 by recomputation from report 211's surviving corner, report "
                "160's measured priming bracket (PMID 32198351), report 201's refutation-test "
                "reading of report 034, report 166's zero-effective-myosin reading of PMID "
                "18332220, and L6's live sweep verdict and conjunct list"
            ),
            note=(
                "A stale-deferral finding and an arithmetic result. It sets no clearance value and "
                "moves no route; see WHY_THIS_REPORT_SETS_NO_BOOLEAN."
            ),
            scope="population",
            stipulated_inputs=(
                ("the phagocytic and nitrosourea terms act additively on the same cells in the same "
                "compartment, which is report 211's own load-bearing assumption and is inherited "
                "here unchanged"),
                ("the measured alkylator-induced phagocytosis increase multiplies the phagocytic "
                "term and not the nitrosourea term, because it is a change in the target surface "
                "rather than a second kill"),
                ("the brake-release agent reaches the nerve trunk at the cationized permeability "
                "bracket, transferred from a blood-brain-barrier model in another species"),
            ),
        ),
        load_bearing=True,
        tags=("L6", "report_245", "stale_deferral", "motive_not_repair"),
    )


def what_this_report_does_not_do() -> tuple[str, ...]:
    """Limits. The first is the one that keeps this report honest."""
    return (
        ("It sets no clearance value and moves no route. The programme verdict is reported exactly "
        "as it stands."),
        ("It does not show the modelled regimen works in a dog. It shows that the two canine "
        "non-clearances on record do not bear on it, which is a much narrower statement."),
        ("The whole chain's delivery step is a double transfer -- across species and across barrier "
        "type -- from a blood-brain-barrier model to the blood-nerve barrier. Invariant 7 admits "
        "it; this report names it as the link most likely to be wrong."),
        ("It inherits report 211's additivity assumption without testing it: adding a phagocytic and "
        "a chemotherapeutic rate assumes they act on the same cells in the same compartment."),
        ("It does not address report 120's sub-site minimum. Whether the stratum's sealed trunk and "
        "its fenestrated ganglion may be treated as one compartment is the question report 129 was "
        "retracted over, and nothing here revisits it."),
        ("The priming bracket's unfavourable end is the MGMT-proficient line. Canine lymphoma MGMT "
        "status is not measured anywhere in this package, so which end a given dog sits at is "
        "unknown -- the closure does not depend on it, but a per-dog prediction would."),
        "It does not re-grade any link. The grades are those the cited reports assigned.",
    )


def decide_the_stale_deferral() -> dict[str, object]:
    """Report what this changes about the programme: the arithmetic, and nothing else."""
    summary = program_closure_summary()
    expired = report_160s_stated_blocker_has_expired()
    corners = every_corner_clears_the_guarded_bar()
    bar = does_it_meet_the_bar()
    return {
        "program_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "n_closed": len(summary["closed"]),  # type: ignore[arg-type]
        "n_open": len(summary["open"]),  # type: ignore[arg-type]
        "the_deferral_is_stale": expired["the_deferral_is_stale"],
        "every_corner_closes": corners["every_corner_closes"],
        "meets_the_letter_of_the_bar": bar["meets_the_letter_of_the_bar"],
        "anything_closed_here": False,
        "a_clearance_value_was_set": False,
        "route_moved": False,
        "what_the_next_report_must_decide": (
            "whether a protein's passage across the canine blood-nerve barrier, evidenced only in a "
            "blood-brain-barrier model in another species, is enough to record a clearance value of "
            "True on the binding stratum -- and whether report 120's sub-site minimum permits "
            "treating the sealed trunk and the fenestrated ganglion as one compartment"
        ),
        "why_not_here": WHY_THIS_REPORT_SETS_NO_BOOLEAN,
        "limits": what_this_report_does_not_do(),
        "statement": (
            f"Programme verdict {summary['verdict']}: {len(summary['closed'])} closed, "  # type: ignore[arg-type]
            f"{summary['partial']} partial, {len(summary['open'])} open. Report 245 moves no "
            "route. It retires report 160's deferral as stale, shows that every one of report "
            "211's sixteen corners clears the guarded bar once the measured priming is applied at "
            "its unfavourable end, and states plainly that the chain meets the letter of invariant "
            "7's bar while naming the single double transfer that carries its weight."
        ),
    }
