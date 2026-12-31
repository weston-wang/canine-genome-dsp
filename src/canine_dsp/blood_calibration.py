"""Pin the potency multiple against this disease's own measured response rates.

WHY THIS MODULE EXISTS. No per-drug kill per day has ever been measured in a dog with this disease,
so potency enters the catalogue as a MULTIPLE OF THE GROWTH BAR from a prior most agents share. Read
at the unflattering end of that prior, every agent kills at exactly the growth rate, and the first
route table said the four-drug backbone fails in EVERY dog. That backbone measured twelve complete
remissions in twenty-one dogs with this disease. A model whose conservative reading predicts none of
them has read conservatism past what the data allows -- which is the warning that arrived from
another line this morning: an input that runs against the programme does not get questioned as hard
as one that flatters it.

WHAT IS CALIBRATED AND HOW. A complete remission means the disease was driven down, so under this
model it requires a POSITIVE MARGIN: the programme's combined kill must exceed the growth bar in
that dog. Dogs differ in which resistance mechanisms their disease carries, so the share of dogs in
which the margin is positive is a function of the potency multiple. Raising the multiple makes the
cheapest mechanism set that still defeats the programme more expensive, hence rarer, hence the share
of dogs achieving a remission rises. Four measured rates in this disease bracket it:

  four drugs with the enzyme, acute lymphoid    12 of 21 complete, 18 of 21 any response
  two drugs, acute lymphoid                      4 of 21 complete
  one drug alone, acute lymphoid                 0 of 6 complete  -- a measured negative
  anthracycline + antimetabolite, acute myeloid  3 of 5 cytopenias resolved, 7 of 11 any response

THE BOUND IS ONE-SIDED AND IT ERRS AGAINST THE PROGRAMME. The search returns the CHEAPEST mechanism
set that defeats a programme, so the share of dogs it reports is a LOWER bound on the share in which
the programme fails: other, costlier sets fail too. Matching that bound to a measured remission rate
therefore sets a multiple at which the model's own failure share is at most the measured one, so the
model as a whole stays at least as pessimistic as the dogs were. Stated here rather than buried,
because the direction of a one-sided calibration is the whole of its meaning.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from scipy.stats import beta

from . import blood_catalogue as C
from . import blood_routes as R
from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, Regimen, Stratum

POTENCY_KEY = "kill_multiple_of_the_bar"
SITE = Compartment.SYSTEMIC          # every calibration cohort was treated for systemic disease


def reader(multiple: float, mode: str = "conservative"):
    """The ledger read as usual, except that the shared potency multiple takes a stated value."""
    base = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value

    def get(key: str) -> float:
        return multiple if key == POTENCY_KEY else base(key)
    return get


def _agents(*keys):
    return tuple(C.BY_KEY[k] for k in keys)


# The programmes the measured rates were measured ON, as given in those papers.
# The programmes the measured rates were measured ON, as given in those papers, each rate labelled
# with WHAT IT COUNTS -- because the model computes whether the disease FALLS, and that is the same
# event as "any response", a wider endpoint than "complete remission".
#
#   ANY_RESPONSE  the model's share must land inside the interval: the same event.
#   COMPLETE      the model's share must be AT LEAST the interval's lower end: a dog in complete
#                 remission certainly had a falling disease, so the complete rate bounds the falling
#                 share from below and says nothing about its top.
#   NONE_AT_ALL   a measured negative: no dog of the cohort reached even a complete remission and
#                 survival ran from one day, as short as the untreated dogs. Read as a CEILING on
#                 the falling share -- a drug that never cleared any dog and left survival at the
#                 untreated level is not credibly driving the disease down in most dogs. That
#                 reading is an argument, not an identity, and it is the only anchor on this line
#                 that puts a ceiling on potency, so it is stated here rather than assumed.
ANY_RESPONSE, COMPLETE, NONE_AT_ALL = "any response", "complete remission", "none at all"

AS_GIVEN_IN_THE_TRIALS = {
    "four drugs with the enzyme": (
        Regimen("as given in the calibration cohort",
                _agents("vincristine", "prednisolone", "cyclophosphamide", "doxorubicin",
                        "asparaginase_peg")),
        (("orr_chop_lymphoid", ANY_RESPONSE), ("cr_rate_chop_lymphoid", COMPLETE)),
        (Stratum.B_ALL, Stratum.T_ALL, Stratum.AUL)),
    "two drugs": (
        Regimen("vincristine and the steroid", _agents("vincristine", "prednisolone")),
        (("orr_vincristine_prednisone", ANY_RESPONSE),
         ("cr_rate_vincristine_prednisone", COMPLETE)),
        (Stratum.B_ALL, Stratum.T_ALL, Stratum.AUL)),
    "one drug alone": (
        Regimen("one drug alone", _agents("vincristine")),
        (("cr_rate_single_agent_lymphoid", NONE_AT_ALL),),
        (Stratum.B_ALL, Stratum.T_ALL, Stratum.AUL)),
    "anthracycline and antimetabolite": (
        Regimen("the myeloid cohort's two drugs",
                _agents("doxorubicin", "cytarabine_infusion")),
        (("response_dox_cytarabine_myeloid", ANY_RESPONSE),
         ("cr_rate_dox_cytarabine_aml", COMPLETE)),
        (Stratum.AML,)),
}


def share_with_a_falling_disease(regimen: Regimen, stratum: Stratum, multiple: float,
                                 mode: str = "conservative") -> float:
    """Upper bound on the share of dogs in which this programme drives the disease down at all.

    One minus the share of dogs carrying the cheapest mechanism set that leaves the margin at or
    below zero. An upper bound because costlier sets fail too and are not counted."""
    get = reader(multiple, mode)
    w = R.worst_occupiable_route_with(get, regimen, stratum, SITE, mode, acquired=False)
    if w is None:
        return 1.0
    return max(0.0, 1.0 - w.share_of_dogs)


@dataclass(frozen=True)
class Anchor:
    """One measured response rate turned into a test the model either passes or fails."""
    label: str
    key: str
    k: int
    n: int
    measured: float
    lo: float                # exact binomial 95% interval on k of n
    hi: float
    modelled: float
    inside: bool


def interval(k: int, n: int, level: Optional[float] = None) -> tuple:
    """Clopper-Pearson interval, so that a count of 21 dogs is read as the 21 dogs it is. A measured
    rate is not a point: 12 of 21 is consistent with anything from a third to four fifths, and a
    model landing at a half is not contradicted by it. This is what stops the calibration chasing a
    point estimate, which with these denominators would be fitting noise."""
    if level is None:
        level = LEDGER.value("calibration_confidence")
    a = (1.0 - level) / 2.0
    lo = 0.0 if k == 0 else beta.ppf(a, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1.0 - a, k + 1, n - k)
    return float(lo), float(hi)


def _kn(key: str) -> tuple:
    e = LEDGER._entries[key]
    return e.k, e.n


def check(multiple: float, mode: str = "conservative") -> tuple:
    """Every measured rate in this disease against the model at one potency multiple."""
    out = []
    for label, (regimen, keys, strata) in AS_GIVEN_IN_THE_TRIALS.items():
        for key, counts in keys:
            k, n = _kn(key)
            lo, hi = interval(k, n)
            # the cohorts mixed lineages, so the modelled share is the worst of the strata the
            # cohort could have held -- never the best, and never an average over them
            share = min(share_with_a_falling_disease(regimen, s, multiple, mode) for s in strata)
            if counts == ANY_RESPONSE:
                inside = lo <= share <= hi
            elif counts == COMPLETE:
                inside = share >= lo
            else:
                inside = share <= hi
            out.append(Anchor(label, key, k, n, k / n, lo, hi, share, inside))
    return tuple(out)


def _rounded(m: float) -> str:
    """A label for a scanned multiple. A key in a report, not a quantity."""
    return f"{m:.4g}"


def consistent_multiples(mode: str = "conservative", lo: Optional[float] = None,
                         hi: Optional[float] = None, steps: Optional[int] = None) -> dict:
    """THE POTENCY MULTIPLE THIS DISEASE'S OWN RESPONSE RATES ALLOW.

    Scanned rather than solved, because the modelled share is a step function of the multiple: it
    only moves when the multiple crosses the point at which one more agent, or one more combination
    of them, clears the growth bar in the dog the search names. The result is the set of multiples
    at which EVERY measured rate is reproduced within its own binomial interval -- a conjunction,
    not a fit."""
    lo = LEDGER.value("calibration_multiple_lowest") if lo is None else lo
    hi = LEDGER.value("calibration_multiple_highest") if hi is None else hi
    steps = int(LEDGER.value("calibration_grid_points")) if steps is None else steps
    grid = [lo * (hi / lo) ** (i / (steps - 1)) for i in range(steps)]
    rows = [(m, check(m, mode)) for m in grid]
    ok = [m for m, anchors in rows if all(a.inside for a in anchors)]
    return {"multiples tested": len(grid),
            "consistent with every rate": tuple(ok),
            "lowest": min(ok) if ok else None,
            "highest": max(ok) if ok else None,
            "failures at each multiple": {
                _rounded(m): tuple(f"{a.label}: {a.k}/{a.n} wants {a.lo:.2f}-{a.hi:.2f}, model "
                                   f"{a.modelled:.2f}" for a in anchors if not a.inside)
                for m, anchors in rows}}
