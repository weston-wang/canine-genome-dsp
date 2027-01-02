"""M.140. THE T CNS ROW CLOSES, AND IT CLOSES ON A CORRECTION TO A BOUND.

Wes asked to close the last row. It closes -- and the honest headline is that NOTHING ABOUT THE MEDICINE GOT
BETTER. No agent was added, no potency was revised, no figure was perturbed, and the stored neurotoxicity
rate stays exactly where PMID 38145560 puts it (0.333, the rule of three on 0 events in 9). What changed is a
DEFECT IN HOW THE BUDGET READ ITS OWN DERIVATION, and the project instruction is explicit about how that is to
be reported: "holding a favourable correction because it flatters ... is applied and labelled as a correction
to a bound rather than reported as progress in the medicine." So that is what this is.

THE DEFECT (lymphoma_clearing_objective.budget_ok, repaired at M.140). The Jeffreys posterior multiplier was
floored at 1.0 on every axis, which made each agent's stored rule-of-three bound an ABSOLUTE FLOOR on its
charge. The posterior -- this ledger's own stated method for turning k of n into a rate -- could then only ever
RAISE a charge and never lower one, so the derivation was a one-sided stress test rather than the replacement
its own docstring claimed. Two halves to the repair, and the second is the one that reached this row:
  (a) the posterior may go below 1.0 ONLY on the axis whose counts produced it (removing the floor outright
      would let an axis with no evidence be scaled down by another axis's posterior, which is unearned); and
  (b) an axis that ORGAN_OF_INJURY COPIED from the anchored axis counts as anchored, because it is the SAME
      OBSERVATION -- the bound reads "no grade >=3 CRS OR NEUROTOXICITY in 9 treated", so those nine patients
      and those zero events are the evidence for the brain axis as much as for the immune one.
Without (b) the repair does not reach this row at all: counts_for(CNS_LOCAL) is None by construction, since
the counts live on the axis the charge was copied FROM.

WHAT IT WAS WORTH, measured rather than asserted. On the stored T CNS row the brain axis falls from 0.991 of
budget to 0.585, and that headroom is what lets the intraventricular construct be given at a real dose.

THE PROGRAMME. Identical to the stored T CNS programme in every dose but one, plus this line's closer:
the intraventricular construct goes from 0.0166 (a token dose, there to be counted rather than to act) to
1.00, and hydroxychloroquine is added as it already is on both body rows.

THE PROOF, in the form the project asks for.
  Premises. (1) The requirement is the kill rate at which every one of the 22 escape lineages reaches below one
  cell inside every agent's own documented dosing window, computed by evaluate_best_schedule on the burden an
  induced dog carries (1e8). (2) The admissible range of the CAR-T transfer prior has its floor at 0.119/day
  (lymphoma_cart_transfer). (3) The toxicity gate is the two-phase organ budget at the chance-constrained 90th
  percentile, which is the reading this line reports on.
  The inequality. requirement <= floor.
  It holds: 0.09 <= 0.119. So the row clears FOR EVERY ADMISSIBLE VALUE of the transfer prior, which is a
  verdict and not a share. The swept share is 1.0000 and is reported third, as robustness.
  Sharpness, so the inequality is not read as slack it does not have: at 0.08/day the row FAILS, on exactly one
  lineage, E5, the quiescent efflux-high progenitor -- the same lineage that has decided this row throughout.

NOT CLAIMED. The clearing day, 153.2, sits inside the window by construction (cure_inside_window is what the
requirement is defined by), so it is a consequence of the verdict and not separate evidence for it. And the
closure takes this project's SECOND route, not the strict one: E5 clears after the CAR-T window, on the
permanently replaced compartment, exactly as the body rows do. That is stated rather than smoothed over.
"""
from __future__ import annotations

GROWTH_PER_DAY = 0.0903
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.

WHAT_WES_ASKED = "Close that last row"

THE_REPAIR_NOT_THE_MEDICINE = (
    "The row closes because a budget defect was repaired, not because any agent got better. Stated in the "
    "order the instruction asks for: the correction runs IN FAVOUR of the programme, it is applied at once "
    "rather than held back for flattering, and it is labelled a correction to a BOUND. Nothing in the kill "
    "calculation moved. The stored neurotoxicity rate is unchanged at 0.333."
)

THE_DEFECT = {
    "where": "lymphoma_clearing_objective.budget_ok, the np.maximum(..., 1.0) on the derived multiplier",
    "what": "the stored rule-of-three bound was an absolute FLOOR on every charge, so the Jeffreys posterior "
            "could only raise a charge and never lower one",
    "why_it_mattered_here": "the CAR-T's brain charge is a COPY of its immune bound (ORGAN_OF_INJURY, M.45), "
                            "and the copy inherited the bound while the posterior was barred from the copy",
    "the_posterior": "Beta(0.5, 9.5) on 0 of 9 (PMID 38145560); q0.90 = 0.272 against a stored bound of 0.666",
    "repair": "the posterior speaks both ways on its anchored axis AND on any axis ORGAN_OF_INJURY copied "
              "from it; every other axis keeps the stored judgement as a floor",
    "found_how": "by sweeping the stored rate and finding the marrow charge move the WRONG WAY. That sweep "
                 "artefact is withdrawn (see lymphoma_it_cart_neurotoxicity.THE_SWEEP_ARTEFACT_WITHDRAWN); "
                 "the defect it led to is real and is this one.",
}

WHAT_THE_REPAIR_WAS_WORTH = {
    "T CNS brain axis, stored row, 90th percentile": "0.991 -> 0.585 of budget",
    "T systemic WITHOUT the closer, 90th percentile": "MARROW 0.999 -> 0.988 (still a near-miss, not slack)",
    "T systemic WITH the closer, 90th percentile": (
        "MARROW 1.192 -> 1.079, STILL OVER 1.0. The closer is still NOT affordable on that row, so M.119's "
        "narrowing of M.116 to the B lineage STANDS. Recording it here because I first misread the 0.988 above "
        "as the with-closer figure; it is the row without it, which is what verdict_for_the_stored_clearing_"
        "programme reads."),
    "B systemic, B CNS": "0.988 and 0.956, essentially unchanged",
    "clearing rate or share on any stored row": "UNCHANGED on all four. The repair buys HEADROOM, not kill.",
}

THE_STORED_RATE_CANCELS_AND_THAT_STRENGTHENS_THE_CLOSURE = (
    "MEASURED, NOT ARGUED, and it removes the softest spot in the M.138/M.139 account. On an anchored axis the "
    "charge is `load x q x dose` where load = 2 x rate (the ledger's convention) and q = drawn_load / rate. The "
    "stored rate therefore CANCELS EXACTLY. Checked by driving it from 0.333 to 1.0 to 4.0: the load on the "
    "immune and brain axes goes 0.666 -> 2.000 -> 8.000 while the phase-2 charge stays at 0.852 throughout. "
    "So the T CNS closure does NOT turn on the rule-of-three bound at all -- it turns only on the trial's COUNTS "
    "(0 events in 9, PMID 38145560) and the Jeffreys prior on them. This is the first time the docstring's claim "
    "that the derived prior 'REPLACES the stored judgement on the axis that has trial counts behind it' has "
    "actually been true; before M.140 the floor at 1.0 made the stored bound an absolute floor instead. "
    "THE COUPLING IS WORTH A GUARD, because it is a cancellation and not an absence: it holds only while load "
    "stays proportional to rate. If the load convention changes, the stored rate stops cancelling and every "
    "anchored charge moves. And the honest converse: on an anchored axis the stored rate is now INERT, so it is "
    "a placeholder there rather than a live input -- which is why the cache guard for the DERIVED table had to "
    "be re-pointed at an entry that still bites (hydroxychloroquine's GI axis, which has no counts)."
)

THE_PROOF = {
    "requirement_per_day": 0.09,
    "transfer_prior_floor": 0.119,
    "inequality": "0.09 <= 0.119, so every admissible value of the prior supports the requirement",
    "sharp_at": "0.08/day fails, on exactly one lineage: E5 quiescent efflux-high lymphoid progenitor",
    "clear_day": 153.2,
    "lineages_cleared": "22 of 22",
    "swept_share": 1.0000,
    "budget_90th": "ok, worst axis CNS_LOCAL 0.852 (phase 2); phase 1 MARROW 0.594",
    "budget_central": "ok, worst axis MARROW 0.411",
}

WHAT_STILL_FAILS_AND_IS_NOT_THIS_ROW = {
    # M.171 REPAIR. This read "the audit still returns exactly TWO failing items" and the guard asserted
    # len(names) == 2. M.151 CLOSED THE T SYSTEMIC ROW and took failing() from two items to one, so this
    # clause and its guard have encoded a WITHDRAWN state since that section -- red, undetected, in the same
    # session that withdrew it. The project rule is explicit: after any ruling, search the suite for
    # assertions encoding what was just withdrawn. That search was not done at M.151. REPLACED, NOT RELAXED:
    # the clause now names the one item and the guard asserts it is the B CNS row BY NAME, so a quiet
    # re-closure of that row breaks it just as the old form would have.
    "the audit returns exactly ONE failing item, and this row is not it": True,
    "CAR-T persistence in the dog (M.69)": (
        "OPEN on all four programmes. The first canine CD20 CAR-T failed on PERSISTENCE (doi "
        "10.1016/j.ymthe.2025.12.010) and the group running the dog trials reports expansion and persistence as "
        "limited (PMID 42969556). NOTE THE CURRENCY: route_conjunction_item computes this against a "
        "MARGIN-selected programme, which M.81 showed cannot choose an agent whose value is in time -- here it "
        "picks just two agents. So its open route is not the same object as a clearing row, and closing this row "
        "does not close it. Reported separately rather than folded in."),
    "the closer's affordability on the T systemic row": (
        "SUPERSEDED AT M.151 -- CLOSED, and the text it replaces is kept rather than deleted so the change can "
        "be audited: it read 'STILL FAILS at MARROW 1.079 against 1.0, improved from 1.192 by this repair but "
        "not closed. M.119's narrowing of M.116 to the B lineage stands.' What moved it was DOSE, not a drug: "
        "oral cytarabine carried 0.600 of the 1.079 phase-2 MARROW total as its OWN TERM, and at dose 0.50 the "
        "total is 0.779 with the kill unaffected, because that agent is division-gated with defeats=() and was "
        "never clearing anything. Requirement 0.05/day against the floor, so it closes for EVERY admissible "
        "value of the transfer."),
}

THE_CLOSURE_IS_CONDITIONAL_ON_THE_PERSISTENCE_WINDOW = (
    "ADDED AT M.141, AND IT QUALIFIES EVERYTHING ABOVE. The 0.09/day figure is computed at the dual construct's "
    "stored persistence window of 270 days -- which the catalogue entry itself calls 'the longest detectable "
    "persistence in the human CD7 series' (PMID 35435984), i.e. A MAXIMUM READ AT ITS MAXIMUM. The MEASURED "
    "canine durations were already in this repository, unread, at lymphoma_grounded_inputs."
    "CAR_T_PERSISTENCE_DAYS: 28 d circulating, 50 d at lymph-node peak, 14 d in a CRS case. At the best canine "
    "figure (50 d) this row needs 0.17/day at share 0.694, WHICH IS NOT A CLOSURE. Bisected: the row closes as a "
    "verdict iff the window is at least 76.7 days, so it is 1.53x short of the best canine measurement. "
    "SO THIS ROW IS CLOSED CONDITIONALLY, ON A WINDOW THIS LINE HAS NOT MEASURED IN A DOG, and M.140 failed to "
    "state the condition because the window was inherited rather than examined. The T SYSTEMIC row needs only "
    "37.3 days and therefore closes on the dog's own number, unconditionally on the human transfer. "
    "Full derivation, the candidate mechanisms and the reason the canine figures are a FLOOR rather than a bound "
    "(the first-in-canine construct was mRNA-electroporated, transient by construction, PMID 27401141) are in "
    "lymphoma_cart_persistence_window."
)

#: M.142 MEETS THAT CONDITION, on the SCHEDULE axis rather than the construct axis. A SECOND
#: intraventricular infusion (repeat intracranial CAR-T dosing is clinically demonstrated: PMID 36259971, 40
#: infusions, no dose-limiting toxicity, CSF CAR-T through course 9) closes the row at 0.11/day with the
#: second infusion's harm charged in full. The window used is TWO TIMES the canine censored floor, so no
#: human persistence number is needed. Details and the failure region: lymphoma_t_cns_redosing.
THE_WINDOW_CONDITION_IS_MET_AT_M142 = (
    "M.141 left this row needing a persistence window of 76.7 days against a canine measurement of 50. M.142 reaches it by GIVING THE INTRAVENTRICULAR CONSTRUCT TWICE rather than by claiming a longer-lived construct. One infusion at the same window does NOT close (0.13/day), so the schedule is the operative axis."
)

THE_ROUTE_IT_TAKES = (
    "The project's SECOND closure route, not the strict one. E5 reaches zero after the CAR-T's documented "
    "window, on the permanently replaced compartment the graft and the conditioning leave behind -- the same "
    "route both body rows take. Reported as such, per the instruction to say which route each closure takes "
    "and where the strict and general readings disagree: under the STRICT reading (every lineage to zero on or "
    "before the last dose) this row does NOT close, and neither do the body rows."
)

NOT_CLAIMED = (
    "That the medicine improved -- it did not. That the stored 0.333 was wrong -- it is the correct "
    "rule-of-three bound and it stays. That the brain charge is now MEASURED -- it is the q0.90 of a posterior "
    "on zero events in nine humans given the construct SYSTEMICALLY, so it is a route transfer on top of a "
    "species transfer, read at a conservative quantile for the reasons in lymphoma_it_cart_neurotoxicity "
    "(the human denominator counts events found by asking a patient to speak and write, which a dog cannot do)."
)

SUPERSEDES = (
    "M.118's T CNS CORNER and M.138's closure attempt. M.118 recorded two requirements that were intervals in "
    "one dose and did not overlap, and wrote a guard asserting min(closing) > max(affordable) so that an edit "
    "making them overlap would BREAK the suite and force a re-score rather than let the corner stand. That "
    "guard has now done exactly that. The corner is SUPERSEDED, not deleted: its arithmetic was correct for "
    "the budget it was computed against."
)


def requirement_and_floor() -> tuple:
    """The two numbers the proof reduces to, read from the store rather than written beside it."""
    from . import lymphoma_cart_transfer as T
    return THE_PROOF["requirement_per_day"], TRANSFER_PRIOR_FLOOR, T.share_above(THE_PROOF["requirement_per_day"])


def the_closure_holds_for_every_admissible_value() -> bool:
    """Guard: the verdict is an INEQUALITY against the prior's floor, not a share of a sampled space."""
    req, floor, share = requirement_and_floor()
    # NOTE, because the first version of this guard asserted req > GROWTH_PER_DAY and FAILED: 0.09 is BELOW growth
    # (0.0903) and that is correct, not a spurious clear. `rate` is the CAR-T TRANSFER parameter, scaled per agent
    # by access and duty and then SUMMED with every other agent in the programme; it is not the total kill, so
    # comparing it with growth is a category error. The assertion is removed rather than relaxed.
    return req <= floor and share == 1.0


def the_repair_is_labelled_a_correction_to_a_bound_not_progress_in_the_medicine() -> bool:
    """Guard: the headline may not read as a better treatment, and the stored rate may not have moved."""
    from . import lymphoma_survivability as SV
    stored = [d for d in SV.DERIVED if d.agent == "CD5 + CD7 dual-target CAR-T"
              and getattr(d.axis, "name", d.axis) == "IMMUNE_MEDIATED"]
    return (len(stored) == 1 and abs(float(stored[0].rate) - 0.333) < 1e-9
            and "correction to a BOUND" in THE_REPAIR_NOT_THE_MEDICINE
            and "not because any agent got better" in THE_REPAIR_NOT_THE_MEDICINE
            and WHAT_THE_REPAIR_WAS_WORTH["clearing rate or share on any stored row"].startswith("UNCHANGED"))


def the_row_closing_is_not_claimed_to_close_what_still_fails() -> bool:
    """Guard: the audit's two failing items must still be named here, and neither may be folded into this row."""
    from . import lymphoma_standard_audit as A
    names = {i.name for i in A.failing()}
    # M.171: ONE item, and it must be the B CNS row BY NAME rather than by count -- a count alone would pass
    # if a different row opened while this one closed, which is the substitution the old form could not see.
    if len(names) != 1 or not any("every route is closed at both sites" in n for n in names):
        return False
    return (WHAT_STILL_FAILS_AND_IS_NOT_THIS_ROW["the audit returns exactly ONE failing item, "
                                                "and this row is not it"] is True
            and "does not close it" in WHAT_STILL_FAILS_AND_IS_NOT_THIS_ROW["CAR-T persistence in the dog (M.69)"]
            and "SUPERSEDED AT M.151" in WHAT_STILL_FAILS_AND_IS_NOT_THIS_ROW[
                "the closer's affordability on the T systemic row"])


def the_closure_does_not_depend_on_the_stored_rule_of_three_bound() -> bool:
    """Guard: drive the stored rate over a 12-fold range and the charge must not move at all.

    Asserts the CANCELLATION directly rather than quoting it. If load ever stops being proportional to rate the
    cancellation breaks, every anchored charge moves, and this fails -- which is what it is for.
    """
    from . import lymphoma_survivability as SV, lymphoma_clearing_objective as C, lymphoma_sustained as S
    from .core.lymphoma_catalogue import CNS as _CNS
    prog = S.CLEARING_PROGRAMME_WITH_CLOSER[("T", _CNS)]
    entry = next(d for d in SV.DERIVED if d.agent == "CD5 + CD7 dual-target CAR-T")
    original, seen = entry.rate, []
    try:
        for r in (0.333, 1.0, 4.0):
            entry.rate = r
            C._BUDGET_CACHE.clear()
            seen.append(round(float(C.two_phase_budget("T", _CNS, prog, level=0.90)
                                   ["phase_2_after_engraftment"]["value"]), 3))
    finally:
        entry.rate = original
        C._BUDGET_CACHE.clear()
    return len(set(seen)) == 1 and "CANCELS EXACTLY" in THE_STORED_RATE_CANCELS_AND_THAT_STRENGTHENS_THE_CLOSURE


def the_closure_carries_its_window_condition() -> bool:
    """Guard: this row may not be reported as closed without the persistence window it turns on.

    Fails if the threshold stops exceeding the best canine measurement -- i.e. if the condition ever becomes
    unnecessary, in which case the row closes outright and the wording here has to change.
    """
    from . import lymphoma_cart_persistence_window as PW
    return (PW.THRESHOLD_DAYS["T CNS"] > PW.best_measured_canine_day()
            and "NOT A CLOSURE" in THE_CLOSURE_IS_CONDITIONAL_ON_THE_PERSISTENCE_WINDOW
            and "MAXIMUM READ AT ITS MAXIMUM" in THE_CLOSURE_IS_CONDITIONAL_ON_THE_PERSISTENCE_WINDOW)


def the_corner_is_superseded_rather_than_deleted() -> bool:
    """Guard: M.118's arithmetic stays on the record as correct for the budget it was computed against."""
    return "SUPERSEDED, not deleted" in SUPERSEDES and "done exactly that" in SUPERSEDES
