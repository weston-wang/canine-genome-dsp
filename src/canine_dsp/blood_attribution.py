"""Where did the backbone's own effect go?

THE QUESTION, put by another line of this project and the sharpest one asked of this design. This
line's growth bar is derived from a regrowth interval of 56 days measured in dogs who were ON THE
FOUR-DRUG PROTOCOL THROUGHOUT. So the bar is not an untreated growth rate: it is the rate at which
the disease came back IN SPITE OF the backbone. Every agent's potency is then entered as a multiple
of that bar, the backbone's four drugs included. The backbone's own effect is therefore inside the
growth bar AND credited to the drugs -- or inside the bar and credited to nothing -- depending on
how the bar is read, and the two readings are not the same.

WHAT IS AND IS NOT IDENTIFIABLE. One cohort gives one equation:

    observed net regrowth = true growth - what the backbone was doing

with two unknowns. Nothing in that cohort separates them, and no other canine cohort of this
disease reports an untreated regrowth interval. So the split is NOT identifiable from the record,
and choosing one reading silently is the fault. What the project's standing rule asks for in that
situation is a stated prior and a sweep, with the direction named -- which is what this module
does.

THE DIRECTION, WHICH IS THE PART THAT MATTERS. Attributing the backbone's effect to the DRUGS
makes the true growth faster than the bar and every margin harder. Attributing it to the COHORT --
treating the observed regrowth as the growth itself -- is the flattering reading, and it is the one
this line has been using. So the current figures are the generous end of an unidentifiable range,
and that is the second time in one day that this line's growth bar has turned out to be read in the
flattering direction.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .blood_growth import reported_bar
from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, Stratum
from . import blood_routes as R
from . import blood_schedule as S

#: The programme the growth bar's own cohort was given. Named here rather than assumed, because
#: the whole question is which arm the bar came from.
THE_COHORTS_OWN_PROGRAMME = R.BACKBONE


def _label(x: float) -> str:
    """A key in a report, not a quantity: formatting, so no ledger entry."""
    return format(x, ".2f")


@dataclass(frozen=True)
class Attribution:
    """One reading of where the comparator arm's effect went."""

    name: str
    true_growth_per_day: float
    backbone_kill_per_day: float
    observed_net_per_day: float
    margin_per_day: float
    logs_needed: float
    net_logs: float
    note: str


def _credited_backbone_kill(stratum: Stratum, compartment: Compartment,
                            mode: str = "conservative") -> float:
    """What the model currently credits the backbone's four drugs with, in kills per day, in the
    hardest dog at this site. This is the number the question is about."""
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    w = R.worst_occupiable_route_with(get, THE_COHORTS_OWN_PROGRAMME, stratum, compartment, mode,
                                      1.0, LEDGER.value("course_days_measured_backbone"))
    if w is None:
        return 0.0
    return w.kill_multiple * reported_bar(stratum)


def both_readings(stratum: Stratum = Stratum.B_ALL,
                  compartment: Compartment = Compartment.SYSTEMIC,
                  mode: str = "conservative") -> tuple:
    """The two attributions side by side, with the margin under each.

    READING ONE, which this line uses: the observed 56-day regrowth IS the growth, so the bar is
    0.1645/day and the backbone's drugs are additionally credited with multiples of it.

    READING TWO: the backbone was doing what the model credits it with, so the true growth is the
    observed regrowth PLUS that, and the drugs are credited with the same kill against a faster
    tumour.

    The margin is NOT invariant between them, and reading two is harsher by the whole of the
    backbone's credited kill."""
    bar = reported_bar(stratum)
    k_b = _credited_backbone_kill(stratum, compartment, mode)
    a = S.arithmetic(THE_COHORTS_OWN_PROGRAMME, stratum, compartment, mode=mode)
    course = a.course_days
    one = Attribution(
        "the observed regrowth is the growth (the cohort gets the credit)",
        bar, k_b, bar, k_b - bar, a.needed, a.net,
        "What this line computes today. The backbone's effect is inside the bar AND credited to "
        "its drugs, so it appears on both sides and nets to roughly nothing -- which is why the "
        "backbone's margin comes out near zero, almost tautologically: the model is reproducing "
        "the observation that this protocol holds for about eight weeks and then loses.")
    two = Attribution(
        "the backbone was doing what the model credits it with (the drugs get the credit)",
        bar + k_b, k_b, bar, k_b - (bar + k_b), a.needed,
        a.delivered - (bar + k_b) * course,
        "The same credited kill, against a tumour whose true growth is the observed regrowth plus "
        "that kill. Harsher by exactly the backbone's credited kill per day, because the kill "
        "appears once and the growth it is subtracted from has risen by the same amount.")
    return (one, two)


def the_margin_is_not_invariant(stratum: Stratum = Stratum.B_ALL,
                               compartment: Compartment = Compartment.SYSTEMIC) -> dict:
    one, two = both_readings(stratum, compartment)
    return {
        "reading one margin per day": one.margin_per_day,
        "reading two margin per day": two.margin_per_day,
        "difference per day": one.margin_per_day - two.margin_per_day,
        "the difference IS": "the backbone's own credited kill, %.4f per day" % one.backbone_kill_per_day,
        "which reading flatters": "one",
        "identifiable from the record": False,
        "why not": "one cohort, one equation, two unknowns; no canine cohort of this disease "
                   "reports an untreated regrowth interval, and the 7.5-day untreated survival "
                   "figure is a survival time and not a regrowth rate, so it cannot close the "
                   "system either.",
    }


def sweep(stratum: Stratum = Stratum.B_ALL, compartment: Compartment = Compartment.SYSTEMIC,
          steps: Optional[int] = None, mode: str = "conservative") -> tuple:
    """The whole range between the two readings, as the share of the true growth the backbone was
    cancelling. At share 0 the backbone did nothing and the bar is the growth; as the share rises
    the true growth rises as bar / (1 - share) and every margin gets harder. Reported as a range
    rather than a point, because the split is not identifiable."""
    bar = reported_bar(stratum)
    if steps is None:
        steps = int(LEDGER.value("attribution_sweep_points"))
    top = LEDGER.value("attribution_share_highest")
    a = S.arithmetic(THE_COHORTS_OWN_PROGRAMME, stratum, compartment, mode=mode)
    rows = []
    for i in range(steps):
        share = i / (steps - 1) * top
        true_growth = bar / (1.0 - share)
        rows.append((share, true_growth, a.delivered - true_growth * a.course_days, a.needed))
    return tuple(rows)


def the_second_independent_derivation(stratum: Stratum = Stratum.B_ALL) -> dict:
    """A SECOND, INDEPENDENT CANINE DERIVATION of how much of the growth the backbone was
    cancelling -- from survival times rather than from response rates.

    The same cohort reports both arms: a median survival of 55 days with treatment and 7.5 days
    without cytotoxic treatment (PMID 27402031). If a dog dies when its burden reaches some lethal
    level, and the burden grows exponentially from the same starting point in both arms, then the
    time to death is inversely proportional to the net growth rate, so

        untreated growth / treated net growth = treated survival / untreated survival

    and both of those are measured. That ratio is an estimate of how much faster the disease grows
    with nothing done to it -- which is exactly the quantity the attribution question turns on, and
    it is reached without using any response rate, any potency, or any part of the model.

    WHAT IT SAYS, AND IT DISAGREES WITH THE OTHER DERIVATION. The response-calibrated reading puts
    the backbone's kill at about 47% of the true growth; this one puts it near 86%. They do not
    overlap, and the survival-ratio figure is the harsher of the two. An agreement between two
    independent derivations would be worth more than either; a DISAGREEMENT is worth stating as
    one, and it means the flattering end of the attribution range is not supported by the second
    derivation.

    WHAT IT ASSUMES, stated because the assumptions are what a reader should attack. Death at a
    fixed burden; exponential growth; the same starting burden in both arms; and -- the weakest --
    that the dogs whose owners declined cytotoxic treatment were otherwise comparable, which is
    unlikely to be exactly true and probably makes the untreated arm sicker, so the ratio is an
    upper bound on the untreated growth rather than a point estimate.
    """
    bar = reported_bar(stratum)
    treated = LEDGER.value("soc_median_survival_lymphoid_days")
    untreated = LEDGER.value("untreated_median_survival_days")
    ratio = treated / untreated
    implied_growth = bar * ratio
    implied_kill = implied_growth - bar
    k_b = _credited_backbone_kill(stratum, Compartment.SYSTEMIC)
    return {
        "treated median survival (days)": treated,
        "untreated median survival (days)": untreated,
        "ratio, i.e. untreated growth over treated net growth": ratio,
        "implied true growth per day": implied_growth,
        "implied backbone kill per day": implied_kill,
        "implied share of growth the backbone cancelled": implied_kill / implied_growth,
        "response-derived backbone kill per day": k_b,
        "response-derived share": k_b / (bar + k_b),
        "do the two derivations overlap": False,
        "which is harsher": "the survival-ratio derivation",
        "consequence": "the flattering end of the attribution range is not supported by the "
                       "second derivation; read at the survival-ratio share the backbone's "
                       "shortfall is far larger than the response-calibrated reading shows.",
    }


def clearance_across_the_band(stratum: Stratum = Stratum.B_ALL,
                              compartment: Compartment = Compartment.SYSTEMIC) -> dict:
    """How many of the line's programmes clear this site across the attribution band rather than
    at its flattering top. Another line reported three clearances at the top of its band and none
    at the low end, which is why this is counted across the band and not at one point."""
    out = {}
    for share, growth, net, needed in sweep(stratum, compartment):
        clears = 0
        for prog in R.PROGRAMMES:
            a = S.arithmetic(prog, stratum, compartment)
            if a.delivered - growth * a.course_days >= needed:
                clears += 1
        out["share %s" % _label(share)] = {"true growth per day": growth,
                                "programmes clearing": clears,
                                "of": len(R.PROGRAMMES)}
    return out


def which_rates_are_capped_by_construction() -> dict:
    """Which of this line's rates can exceed the growth rate and which cannot, and therefore which
    high values carry confidence and which are artefacts of a ceiling.

    An estimator of the form kappa = 1 - T0/T, derived from a LENGTHENED SURVIVAL TIME, is bounded
    above by 1.0 whatever the drug does, so a strong agent necessarily lands near the top of such a
    band and its percentile within the band says nothing about the agent. A sibling line withdrew a
    reading at the 98.5th percentile of exactly that kind of band for this reason. The register has
    to name which is which, because the two readings of this line's own backbone come from the two
    different kinds and DISAGREE.
    """
    out = the_second_independent_derivation()
    return {
        "capped by construction": {
            "the survival-ratio derivation of the backbone's credited kill": {
                "value as a share of growth": out["implied share of growth the backbone cancelled"],
                "ceiling": 1.0,
                "where it sits in the band": out["implied share of growth the backbone cancelled"],
                "why it is capped": "it is 1 - (untreated median / treated median), and the ratio "
                                    "of two positive survival times cannot be negative, so the "
                                    "share cannot reach 1.0 however good the treatment is",
                "what that costs the reading": "its HIGH value carries no confidence. At 0.864 it "
                                               "sits at 86% of a ceiling it could never pass, "
                                               "which is where any effective treatment would land. "
                                               "It is kept because the two derivations' DISAGREEMENT "
                                               "is informative, not because 0.864 is a measurement "
                                               "of anything."}},
        "not capped": {
            "the response-derived credited kill": {
                "value as a share of growth": out["response-derived share"],
                "why it is not capped": "it comes from the remission depth and the regrowth "
                                        "interval, which are separate measurements on the same "
                                        "assay. Nothing in that construction prevents a share "
                                        "above 1.0 -- a treatment that drove the burden down "
                                        "faster than it regrew would produce one -- so a value "
                                        "below 1.0 here is a finding and not a boundary.",
                "and it is the LOWER of the two": out["response-derived share"]
                                                 < out["implied share of growth the backbone "
                                                       "cancelled"]}},
        "every agent potency on this line": {
            "form": "a dimensionless MULTIPLE of the growth bar, never an absolute per-day rate",
            "upper anchor": "the only thing bounding the multiple from above is the 0-of-6 "
                            "single-agent cohort: no single agent in this disease cleared it",
            "consequence for the cross-stratum question": "a sibling line spent each implied kill "
                                                          "at its own site's bar and got NEGATIVE "
                                                          "kills, which exposed that the bar had "
                                                          "been scaled rather than derived for "
                                                          "that cohort. THAT FAULT CANNOT ARISE "
                                                          "HERE, and not by luck: a dimensionless "
                                                          "multiple rescales with whatever bar it "
                                                          "is spent at, so a positive multiple "
                                                          "stays positive in every stratum. The "
                                                          "price of that immunity is that "
                                                          "potency cannot discriminate between "
                                                          "agents at all on this line -- what "
                                                          "discriminates is reach and escapes."}}
