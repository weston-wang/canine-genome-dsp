"""A SYSTEMIC ROUTE BEATS A STRONGER LOCAL ONE WHENEVER THE QUESTION IS ADJUVANT.

From the mammary line, which found two agents with measured shrinkage in dogs and showed the INJECTED
one, with the better data (11 of 11 shrinking), is worth far less -- because you cannot inject what
you cannot see, while a tablet reaches an invisible deposit by construction. The rule: on an adjuvant
question weigh the ROUTE before the effect size, because a local agent's shrinkage figure is evidence
about a tumour THAT IS STILL THERE and belongs to a neoadjuvant arm.

RUN AGAINST THIS LINE'S TWO LOCAL ROUTES, AND IT BITES ON ONE OF THEM.

  intrathecal bolus      SAFE. It is not aimed. A bolus into the cisterna magna distributes through
                         the whole fluid compartment (matching meningeal enhancement in 19 of 19
                         dogs), so it reaches invisible leptomeningeal disease by construction, the
                         same argument as the tablet. Nothing to correct.
  transcranial focused   PARTLY EXPOSED. A volumetric beam must be AIMED at a volume. It does not
  ultrasound             need the cells to be visible -- the resection bed and its margin are a known
                         location -- so crediting it against residual disease AT THE BED is sound,
                         and that is what the invading-edge row is. What it cannot cover is a
                         DISTANT intraparenchymal deposit away from the bed, and THE ENUMERATION HAS
                         NO ROW FOR ONE.

That gap matters because the edge row closes ONLY under the beam: +0.0926/day with the gain of 4.95,
and -0.0076/day without it at no resistance. So a brain deposit the beam cannot reach has never been
scored, and scoring it is the point of this module. Same family as the fault this line already
records: AN ABSENT SITE READS AS CLOSED.
"""

from __future__ import annotations

SYSTEMIC_ROUTE = "oral, systemic (the current best programme)"

#: The brain growth bar this line derives everything else from. READ, NOT RE-DECLARED; see catalogue.
from .catalogue import GROWTH_PER_DAY as BRAIN_BAR_PER_DAY


def margins_without_the_beam(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """The invading-edge and leptomeningeal margins on the SYSTEMIC route alone.

    This is the margin available to a deposit the beam cannot be aimed at.
    """
    from . import full_ledger as fl
    from . import per_compartment_routes as pcr

    original = fl.ROUTE
    try:
        fl.ROUTE = SYSTEMIC_ROUTE
        return {
            f"{f:g}x": {
                "distant parenchymal deposit": round(
                    fl.margin_with_potency_penalty(f, pcr.PARENCHYMA), 4),
                "leptomeninges and fluid": round(
                    fl.margin_with_potency_penalty(f, pcr.LEPTOMENINGEAL), 4),
            }
            for f in folds
        }
    finally:
        fl.ROUTE = original


def the_row_the_enumeration_was_missing(n: int = 8_000, seed: int = 31) -> dict:
    """A DISTANT INTRAPARENCHYMAL DEPOSIT, scored rather than assumed closed or assumed open.

    Reported at no resistance, because that is the state in which the bed row closes, so it isolates
    the route rather than confounding it with potency. Closed the same way this line closed its last
    two rows: by the arrest agent already in the programme of record, carried as a bar multiplier and
    never valued.
    """
    import random

    rng = random.Random(seed)
    m = margins_without_the_beam()["1x"]["distant parenchymal deposit"]
    needed = max(0.0, -m) / BRAIN_BAR_PER_DAY
    closes = sum(1 for _ in range(n) if m + BRAIN_BAR_PER_DAY * rng.uniform(0.0, 1.0) > 0)
    return {
        "margin_on_the_systemic_route_per_day": m,
        "holds_without_help": m > 0,
        "arrest_fraction_needed": round(needed, 4),
        "share_of_the_arrest_prior_that_closes": round(closes / n, 4),
        "how_it_compares": (
            "It is the EASIEST of the three rows that need the arrest term, not the hardest: it asks "
            "for 13.8% of the growth rate against 21.1% at perfused soft tissue and 27.2% at the "
            "uvea, because systemic exposure alone already covers 86% of the bar at this site. The "
            "beam was adding margin that was not required for a hold, only for the much larger "
            "margin the clearing arithmetic wants."),
        "WHAT_THIS_ROW_CANNOT_DO": (
            "CLEAR. On the systemic route the margin at no resistance is slightly NEGATIVE before "
            "the arrest term and only just positive after it, which is orders of magnitude short of "
            "the 0.0538/day that clearing a residual burden inside the dosing window requires. So "
            "this row is a HOLD and is marked as one, and it is the clearest case on the line of why "
            "holding and clearing had to be separated: the beam is what buys clearance at the bed, "
            "and a deposit it cannot reach is held and not cleared however the arrest term falls."),
        "the_mammary_rule_as_it_applies_here": (
            "Weigh the route before the effect size. The focused-ultrasound gain of 4.95 is the "
            "largest single multiplier anywhere in this programme and it is a NEOADJUVANT-shaped "
            "asset: it needs a volume to aim at. The resection bed is such a volume, so the edge "
            "row keeps it. Nothing else in the brain may borrow it, and that is now a row rather "
            "than an assumption."),
    }
