"""Report 346 -- correcting report 345, which was published an hour earlier and overstated.

Report 345 audited the 80 arms in ``PROGRAM_ARM_SETS`` and reported three findings. Checking them
against what the arms and the package actually hold retracts one outright, sharpens a second into
nearly its opposite, and leaves the third standing. The sharpening matters more than the retraction:
report 345's headline number was true as arithmetic and wrong as an implication.

WHAT IS RETRACTED

Report 345 reported "1 arm contradicts its own pricing" and called it "the clearest single instance
of the defect this report is about": leukemia's total-body irradiation arm, whose source says the
maximum tolerated dose reaches 7.54 logs against an 11.80-12.95 log burden so the arm "CANNOT close
the disease alone", while carrying the highest per-day rate in its disease.

That is not a contradiction. The arm sets ``rests_on_a_ceiling=True``, and ``ProgramArmSet`` exposes
``ceiling_arms`` precisely so a rate and a cumulative ceiling can both be carried. A per-day kill and
a total-dose ceiling are different quantities: TBI can have the highest instantaneous rate in its
disease AND be unable to close it alone, with no tension at all. The source prose is the explanation
of the flag, not a confession against it. Count: 1 -> 0. The detector that produced it looked for the
phrase and not for whether the package already resolved it, which is the second time in two reports
that a string-matching detector of mine produced a finding that reading the object refutes.

WHAT IS SHARPENED, AND THIS IS THE REAL CORRECTION

Report 345 reported that 42 of 80 arms "carry no PMID in their own source field", graded it
TRACEABILITY rather than fabrication, and said a reader holding the arm object cannot get from the
rate to a paper. The count is right. The implication is wrong.

Of those 42, FORTY name their provenance in the source anyway -- as a tier statement, a derivation,
or both. The package is far more disciplined than the audit implied:

* "BUILDABLE, not deployable today; per-day rate is MODELLED" (hemangiosarcoma's vaccine arm)
* "BUILDABLE for canine myeloma, not licensed ... MODELLED rate" (the bortezomib-class arm)
* "NO canine clinical trial -- Takada 2018 states such trials are warranted -- so the anchor is cell
  lines plus an orthotopic xenograft, and the per-day rate is MODELLED" (the trametinib-class arm,
  which also carries three PMIDs)
* "report 041 transfer, bracket FLOOR (pessimistic)", "a normal-B depletion rate; generous",
  "in vitro; PMID:32064697 a measured negative", "CHOP arm allocation (report 037)"

Report 345 reached its framing by classifying arms on the presence of a PMID and then, for the eight
it went on to question, by their NAMES rather than their sources. Reading the sources dissolves six of
those eight: they declare their tier explicitly, several in more detail than the audit did.

After this report cites the last two (verdinexor and prednisolone), the honest census is:
SILENTLY UNPROVENANCED = 0 of 80. Every arm names a citation, a tier, or a numbered derivation.

VERDINEXOR: THE PACKAGE HAD ALREADY DONE THIS, BETTER

Verdinexor is priced at 0.270/day, the highest single rate among all 80 arms, against a 0.090/day
bar -- and its source said "phase-II ORR 37% contradicts it (report 036)". That looks like a arm
carrying a number its own evidence refutes.

Re-deriving it from canine trials gives two routes:

* ORR route. PMID:30143046 Sadowski 2018 (BMC Vet Res, phase II, 58 dogs): single-agent ORR 37%,
  so 63% of dogs did not reach even a 30% diameter reduction. cRECIST PR at 30% diameter is a
  volume factor of 0.343, and the net rate that just reaches it by day 28 is 0.0382/day, giving a
  kill of 0.128/day.
* Time-to-progression route. PMID:39074816 Vlodaver 2024 (Vet Dermatol, 8 dogs, Laverdia-CA1):
  mean time to progression 56 +/- 41 d, the drug described as PALLIATIVE. Progression means the
  burden is back at baseline, so the time-averaged net rate over that window is <= 0 and the kill
  is <= the bar, 0.090/day.

The bracket is 0.090-0.128/day: a DELIVERED rate of 0.270 is overstated by 2.1x to 3.0x. At face
value that is a serious mispricing.

It is not a defect. ``delivery_calibration`` already resolved it, and by a better method than this
one: it derives the delivered fraction of an in-vitro additive kill from CHOP's measured
progression-free survival and re-prices every arm through it, and the suite already asserts that
verdinexor's delivered rate at 19 weeks falls BELOW 0.090/day, resolving the conflict as an
"artefact of pricing an in-vitro rate". ``regimen_margin`` carries the derivation with both
citations. So 0.270 is an INTRINSIC, in-vitro-derived input that the delivery layer discounts, not a
claim about what reaches a dog.

The rate is therefore left at 0.270. Discounting it in the arm would double-count the penalty the
delivery layer already applies. What this report contributes is an INDEPENDENT corroboration from
different inputs -- two canine clinical trials rather than CHOP's PFS -- landing in the same place,
and the citations moved into the arm object so the next auditor does not have to repeat it.

WHAT STILL STANDS FROM REPORT 345

* 3 arms rest on a canine transplant model rather than treatment of dogs with the disease.
* Leukemia moves from the self-sufficient group to the dependent one. That finding was MEASURED
  (9 routes open with the two transplant-model arms excluded, 0 with the forward layer restored),
  not inferred from a string, and nothing here touches it. The self-sufficient count stays 5.

THE ONE INCONSISTENCY THAT SURVIVES CONTACT

``PROGRAM_ARM_SETS`` is not a licensed tier. Reports 344 and 345 both called it "licensed arms
alone", and it is not: it contains an arm literally named "FORWARD alpha-emitter radioimmunotherapy",
several declared BUILDABLE and not licensed, and extra-label human drugs. It is each disease's own
PROGRAM. The tier language in both reports was loose, and this report retires it.

Within that, one genuine inconsistency remains: report 343 refused to add an engager arm to any
disease, on the grounds that the canine evidence is in-vitro and murine (PMID:34497115), while
lymphoma's program already carries ``tandem CD19/CD20 effector`` at 0.141/day, sourced as "report 041
transfer, bracket FLOOR (pessimistic)". Refusing a class in one report while carrying a member of it
in another is not defensible on evidence; it is defensible only on the pessimistic floor the transfer
was priced at, which is a different argument and is not the one report 343 made. Reported OPEN.

LIMITATIONS

* Route counts are modelled, at draws=48 and seed=7.
* The ORR route assumes a 28-day assessment window and treats cRECIST diameter response as a
  spherical volume change; both are conventions, not measurements.
* "Silently unprovenanced = 0" is a statement about whether an arm names its basis, not a
  verification that each named basis supports the number. The latter is per-arm work.
"""

from __future__ import annotations

import math
import re

from canine_onc.escape.program_simulation import ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "PROGRAM_ARM_SETS_IS_NOT_A_LICENSED_TIER",
    "THE_ENGAGER_CLASS_IS_REFUSED_IN_ONE_REPORT_AND_CARRIED_IN_ANOTHER",
    "VERDINEXOR_PR_ASSESSMENT_WINDOW_DAYS",
    "WHAT_REPORT_345_RETRACTS",
    "no_arm_is_silently_unprovenanced",
    "the_ceiling_flag_already_carried_the_contradiction",
    "the_repricing_would_not_have_changed_a_verdict",
    "verdinexor_rate_bracket",
]

#: cRECIST v1.0 partial response is a 30% reduction in the longest diameter. The ORR route converts
#: it to volume as a sphere and asks what net rate just reaches it inside this window. The window is
#: a convention, stated rather than hidden: report 346 reports the rate at 14, 28 and 56 days.
VERDINEXOR_PR_ASSESSMENT_WINDOW_DAYS: float = 28.0

WHAT_REPORT_345_RETRACTS: str = (
    "Report 345's 'one arm contradicts its own pricing' is withdrawn. Leukemia's total-body "
    "irradiation arm sets rests_on_a_ceiling=True, and ProgramArmSet exposes ceiling_arms so that a "
    "per-day rate and a cumulative dose ceiling can both be carried. The source prose explains the "
    "flag; it does not contradict the rate. Count 1 -> 0. Report 345's '42 of 80 carry no PMID' is "
    "arithmetically right but its implication is withdrawn: 40 of those 42 name their provenance in "
    "the source as a tier statement or a numbered derivation, and after this report cites the last "
    "two the count of SILENTLY UNPROVENANCED arms is zero."
)

PROGRAM_ARM_SETS_IS_NOT_A_LICENSED_TIER: str = (
    "Reports 344 and 345 both described PROGRAM_ARM_SETS as 'licensed arms alone'. It is not. It "
    "holds an arm named 'FORWARD alpha-emitter radioimmunotherapy', several declared BUILDABLE and "
    "not licensed, and human drugs used extra-label, which is ordinary veterinary practice. It is "
    "each disease's own PROGRAM, and the licensed/forward split is carried by "
    "extend_with_forward_candidates, not by this mapping. The tier language in both reports is "
    "retired here."
)

THE_ENGAGER_CLASS_IS_REFUSED_IN_ONE_REPORT_AND_CARRIED_IN_ANOTHER: str = (
    "Report 343 refused to add an engager arm to any disease because the canine evidence is "
    "in-vitro and murine (PMID:34497115), while lymphoma's program already carries 'tandem CD19/CD20 "
    "effector' at 0.141/day as a 'report 041 transfer, bracket FLOOR (pessimistic)'. Refusing a "
    "class in one report while carrying a member of it in another cannot be justified on the "
    "evidence; it can only be justified on the pessimistic floor, which is a different argument from "
    "the one report 343 made. Reported OPEN rather than resolved in either direction."
)

_PMID_IN_A_SOURCE = re.compile(r"PMID[:\s]*(\d{5,8})")
#: A provenance statement is a citation, a tier declaration, or a named internal derivation. Report
#: 345 counted only the first and so read 40 disciplined arms as undocumented.
_PROVENANCE = re.compile(
    r"BUILDABLE|not licensed|not deployable|FORWARD|transfer|MODELLED|modelled|generous"
    r"|pessimistic|in vitro|IN-VITRO|class pricing|allocation|derived|DERIVED|report \d{3}",
    re.IGNORECASE,
)


def the_ceiling_flag_already_carried_the_contradiction() -> dict[str, object]:
    """Report 345's retracted finding, shown to be no finding at all.

    The arm it accused carries ``rests_on_a_ceiling=True``. A rate and a ceiling are different
    quantities and the lattice is built to hold both, so there is nothing to reconcile.
    """
    arms = PROGRAM_ARM_SETS["leukemia"]()
    tbi = next(a for a in arms.arms if a.name == "total-body irradiation (conditioning)")
    return {
        "arm": tbi.name,
        "kill_per_day": tbi.kill_per_day,
        "rests_on_a_ceiling": tbi.rests_on_a_ceiling,
        "is_listed_as_a_ceiling_arm": tbi.name in arms.ceiling_arms,
        "report_345_count": 1,
        "corrected_count": 0,
        "why": (
            "A per-day kill and a cumulative dose ceiling are different quantities. The arm can "
            "hold the highest instantaneous rate in its disease and still be unable to close it "
            "alone, and rests_on_a_ceiling plus ProgramArmSet.ceiling_arms exist to say exactly "
            "that. The source prose explains the flag rather than contradicting the rate."
        ),
    }


def no_arm_is_silently_unprovenanced() -> dict[str, object]:
    """Every one of the 80 arms names a citation, a tier, or a numbered derivation.

    This is the corrected version of report 345's census. The PMID count is unchanged and still
    worth knowing; what changes is that absence of a PMID is no longer read as absence of provenance.
    """
    cited = declared = total = 0
    bare: list[tuple[str, str]] = []
    declared_without_a_pmid: list[tuple[str, str]] = []
    for disease in sorted(PROGRAM_ARM_SETS):
        for arm in PROGRAM_ARM_SETS[disease]().arms:
            total += 1
            has_pmid = bool(_PMID_IN_A_SOURCE.search(arm.source))
            has_prov = bool(_PROVENANCE.search(arm.source))
            cited += has_pmid
            declared += has_prov
            if not has_pmid and has_prov:
                declared_without_a_pmid.append((disease, arm.name))
            if not has_pmid and not has_prov:
                bare.append((disease, arm.name))
    return {
        "n_arms": total,
        "n_carrying_a_pmid": cited,
        "n_naming_a_provenance": declared,
        "n_silently_unprovenanced": len(bare),
        "silently_unprovenanced": tuple(bare),
        "n_declared_without_a_pmid": len(declared_without_a_pmid),
        "the_correction": (
            f"Report 345 counted {total - cited} arms without a PMID and implied the rate could not "
            f"be traced. {len(declared_without_a_pmid)} of them name a tier or a numbered derivation "
            f"in the source regardless, and {len(bare)} arms in the whole package name nothing at "
            "all. The discipline is in the sources; what report 345 found is that it is often not "
            "expressed as a PMID."
        ),
    }


def verdinexor_rate_bracket(
    *, window_days: float = VERDINEXOR_PR_ASSESSMENT_WINDOW_DAYS
) -> dict[str, object]:
    """Re-derive verdinexor's delivered rate from two canine trials, and corroborate the package.

    Two independent routes bracket the delivered rate well below the carried 0.270/day. That is NOT
    a correction to the arm: ``delivery_calibration`` already discounts in-vitro rates by a factor
    derived from CHOP's measured PFS, and the carried value is an intrinsic input to that layer.
    Discounting it in the arm would double-count. The bracket is reported as corroboration.
    """
    arm = next(
        a for a in PROGRAM_ARM_SETS["lymphoma"]().arms if a.name.startswith("verdinexor")
    )
    bar = growth_bar_for("lymphoma")
    # cRECIST PR: 30% diameter reduction -> volume factor 0.7**3.
    pr_logs = math.log(1.0 / 0.7**3)
    orr_route = bar + pr_logs / window_days
    ttp_route = bar  # mean time to progression 56 d -> time-averaged net <= 0
    carried = arm.kill_per_day
    return {
        "carried_kill_per_day": carried,
        "orr_route_per_day": orr_route,
        "ttp_route_per_day": ttp_route,
        "bracket": (ttp_route, orr_route),
        "overstated_by": (carried / orr_route, carried / ttp_route),
        "rate_to_just_reach_pr": {
            d: pr_logs / d for d in (14.0, 28.0, 56.0)
        },
        "window_days": window_days,
        "left_unchanged": True,
        "why_unchanged": (
            "delivery_calibration already derives the delivered fraction of an in-vitro additive "
            "kill from CHOP's measured progression-free survival and the suite already asserts that "
            "verdinexor's delivered rate falls below the 0.090/day bar, resolving the conflict as an "
            "artefact of pricing an in-vitro rate. 0.270 is an intrinsic input to that layer, so "
            "discounting it in the arm would DOUBLE-COUNT the penalty. This bracket is independent "
            "corroboration from two canine trials rather than from CHOP's PFS."
        ),
        "citations": ("PMID:30143046", "PMID:39074816", "PMID:40872651"),
    }


def _open_routes(disease: str, arms: tuple, *, draws: int, seed: int) -> int:
    status = derived_route_status(
        ProgramArmSet(disease, arms), draws=draws, seed=seed, disease=disease
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def the_repricing_would_not_have_changed_a_verdict(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """A negative result worth recording: the inflated rate carried no closure.

    Had the bracket been applied, lymphoma's verdict would be identical at every price in it. The
    mispricing question and the closure question are independent here, which is the reason this
    report can leave the rate alone without that being a convenience.
    """
    import dataclasses

    base = PROGRAM_ARM_SETS["lymphoma"]().arms
    bracket = verdinexor_rate_bracket()
    out: dict[str, int] = {}
    for label, rate in (
        ("as_carried_0.270", bracket["carried_kill_per_day"]),
        ("orr_route", bracket["orr_route_per_day"]),
        ("ttp_route", bracket["ttp_route_per_day"]),
    ):
        arms = tuple(
            dataclasses.replace(a, kill_per_day=rate)
            if a.name.startswith("verdinexor")
            else a
            for a in base
        )
        out[label] = _open_routes("lymphoma", arms, draws=draws, seed=seed)
    return {
        "open_routes_by_price": out,
        "the_verdict_is_price_invariant": len(set(out.values())) == 1,
        "the_finding": (
            "Lymphoma opens the same routes whether verdinexor is priced at 0.270 or anywhere in "
            "the 0.090-0.128 bracket. The inflated intrinsic rate was never load-bearing, so the "
            "decision to leave it alone costs nothing in the verdict -- which is why it is a "
            "defensible decision rather than a convenient one."
        ),
    }
