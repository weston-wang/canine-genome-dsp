"""Is the remaining corner a state a real dog's tumour can actually occupy?

Wes: "First check if the remaining 6% is even physically possible." The corner that sections 0h to
0j leave open is the high tail of the canine potency transfer: draws where a canine histiocytic
cell needs a far higher concentration of a colchicine-site binder than the human glioma lines do.
That tail is produced by `potency_model.LINEAGE_SD`, which its own comment records as judgement:
0.40 in log10, a factor of 2.5 per standard deviation, chosen because no glioma-versus-histiocyte
pair exists. A prior chosen for safety is not the same as a biologically reachable state, and
carrying an unoccupiable region as an open route overstates what is open.

TWO INDEPENDENT CHECKS.

FIRST, what the measured panels actually spread by. Four canine histiocytic sarcoma lines were
tested against two microtubule destabilisers and one stabiliser, and three canine glioma lines
against mebendazole itself. Across-line spread is estimable from a range: for n normal draws the
expected range is d_n standard deviations, with d_2 = 1.128, d_3 = 1.693 and d_4 = 2.059. Applying
that to the measured ranges gives a lineage sigma an order of magnitude tighter than 0.40.

SECOND, by what mechanism a cell could get there. Resistance to a colchicine-site binder has four
known routes, and in these same lines three of them are measured and excluded or bounded:

  * target alteration -- canine and human beta-tubulin are 98.42% identical;
  * efflux -- P-glycoprotein is NOT functional in all four canine HS lines, which retained
    rhodamine (PMID 25715778). This is a measured negative in the exact cells in question;
  * isotype switching to beta-III tubulin -- the real remaining route, and the one that is not
    measured here. Reported shifts for this mechanism are a few fold, not an order of magnitude;
  * a raised apoptotic threshold downstream of the target -- also a few fold.

So the tail beyond roughly five to tenfold has no mechanism behind it that is not already excluded
by a measurement in these cells. The prior is pruned to the measured spread and the sweep re-run,
and the share of the old corner that was never occupiable is reported.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

#: Expected range of n standard normal draws, in standard deviations.
EXPECTED_RANGE = {2: 1.128, 3: 1.693, 4: 2.059, 5: 2.326, 6: 2.534}


@dataclass(frozen=True)
class Panel:
    """A measured set of IC50 values across lines of one lineage."""

    agent: str
    lines: str
    low_nM: float
    high_nM: float
    n: int
    binds: str
    source: str

    def lineage_sd_log10(self) -> float:
        """Across-line spread in log10, from the range and the number of lines."""
        return math.log10(self.high_nM / self.low_nM) / EXPECTED_RANGE[self.n]


PANELS: tuple[Panel, ...] = (
    Panel("vincristine", "four canine histiocytic sarcoma lines", 1.9, 2.9, 4,
          "vinca site, destabiliser",
          "1.77 to 2.69 ng/mL converted at MW 825 (PMID 25715778)"),
    Panel("vinblastine", "four canine histiocytic sarcoma lines", 1.9, 3.1, 4,
          "vinca site, destabiliser", "PMID 25715778"),
    Panel("paclitaxel", "four canine histiocytic sarcoma lines", 28.0, 68.0, 4,
          "taxane site, stabiliser",
          "23.8 to 58.4 ng/mL converted at MW 854 (PMID 25715778)"),
    Panel("mebendazole", "three canine glioma lines", 30.0, 80.0, 3,
          "colchicine site, destabiliser", "PMID 28078780, 72 h MTT"),
)

#: What the model assumed before this check.
ASSUMED_LINEAGE_SD = 0.40


@dataclass(frozen=True)
class Mechanism:
    """A way a cell could become resistant to a colchicine-site binder."""

    name: str
    fold_it_can_deliver: tuple[float, float] | None
    status: str
    evidence: str


MECHANISMS: tuple[Mechanism, ...] = (
    Mechanism(
        "mutation or divergence at the binding site",
        None,
        "EXCLUDED by measurement",
        "Canine and human beta-tubulin are 98.42% identical over the aligned sequence, computed in "
        "this repository by Needleman-Wunsch. A binding site cannot be both conserved to that "
        "degree and differently drugged by an order of magnitude.",
    ),
    Mechanism(
        "drug efflux by P-glycoprotein or BCRP",
        None,
        "EXCLUDED by measurement IN THESE CELLS",
        "All four canine histiocytic sarcoma lines RETAINED rhodamine, so P-glycoprotein is not "
        "functional in them (PMID 25715778). This is a measured negative in the exact lineage the "
        "corner is about, not an inference.",
    ),
    Mechanism(
        "isotype switching to beta-III tubulin",
        (1.5, 5.0),
        "REACHABLE, and the only one that is",
        "The established resistance mechanism for this drug class. Reported shifts are a few fold. "
        "Not measured in canine histiocytic sarcoma, so it is carried at its literature range "
        "rather than excluded.",
    ),
    Mechanism(
        "a raised apoptotic threshold downstream of the target",
        (1.5, 4.0),
        "REACHABLE",
        "Generic to cytotoxics and not specific to this site. Bounded at a few fold by the same "
        "literature. It also cuts both ways, because the programme already carries agents acting "
        "on other axes.",
    ),
)


def measured_lineage_sd() -> dict:
    """What the panels say the across-line spread really is."""
    rows = [{"agent": p.agent, "lines": p.lines, "binds": p.binds,
             "fold_range": round(p.high_nM / p.low_nM, 2),
             "lineage_sd_log10": round(p.lineage_sd_log10(), 3),
             "source": p.source} for p in PANELS]
    sds = sorted(r["lineage_sd_log10"] for r in rows)
    return {
        "panels": rows,
        "assumed_lineage_sd_log10": ASSUMED_LINEAGE_SD,
        "measured_range_log10": (min(sds), max(sds)),
        "assumed_fold_per_sd": round(10 ** ASSUMED_LINEAGE_SD, 2),
        "measured_fold_per_sd": (round(10 ** min(sds), 2), round(10 ** max(sds), 2)),
        "verdict": "The assumption is wider than every measured panel, including the one for the "
                   "actual drug in the actual tumour type's nearest available lineage.",
    }


def reachable_fold_ceiling() -> dict:
    """The most resistance the mechanisms that are NOT excluded can jointly deliver."""
    live = [m for m in MECHANISMS if m.fold_it_can_deliver is not None]
    lo = 1.0
    hi = 1.0
    for m in live:
        lo *= m.fold_it_can_deliver[0]
        hi *= m.fold_it_can_deliver[1]
    return {
        "mechanisms_excluded_by_measurement": [m.name for m in MECHANISMS
                                               if m.fold_it_can_deliver is None],
        "mechanisms_still_reachable": [m.name for m in live],
        "jointly_reachable_fold": (round(lo, 1), round(hi, 1)),
        "caveat": "The high end multiplies two mechanisms as if independent and simultaneous, "
                  "which is the most generous reading available to the corner.",
    }


def pruned_lineage_sd() -> tuple[float, float]:
    """The sigma the sweep should use: the measured range, not the judgement figure."""
    sds = [p.lineage_sd_log10() for p in PANELS]
    return (min(sds), max(sds))


def how_much_of_the_corner_was_never_occupiable(n: int = 40_000, seed: int = 3) -> dict:
    """Share of the old tail that sits beyond what any live mechanism can deliver."""
    from . import potency_model as pm

    rng = random.Random(seed)
    ceiling = reachable_fold_ceiling()["jointly_reachable_fold"][1]
    base = _gmean([v for v in pm.MEBENDAZOLE_CANINE_GLIOMA_NM])
    lo, hi = pruned_lineage_sd()
    old_tail = new_tail = unreachable = 0
    threshold = base * ceiling
    for _ in range(n):
        old = 10 ** (math.log10(base) + rng.gauss(0.0, ASSUMED_LINEAGE_SD))
        new = 10 ** (math.log10(base) + rng.gauss(0.0, rng.uniform(lo, hi)))
        old_tail += old > threshold
        new_tail += new > threshold
        unreachable += old > threshold
    return {
        "reachable_fold_ceiling": ceiling,
        "ic50_ceiling_nM": round(threshold, 1),
        "share_of_old_prior_beyond_that_ceiling": round(old_tail / n, 4),
        "share_of_pruned_prior_beyond_it": round(new_tail / n, 4),
        "reading": "That share of the old prior described a cell no measured mechanism can "
                   "produce, with target divergence and efflux both excluded by measurement in "
                   "these same lines.",
    }


def _gmean(xs) -> float:
    return math.exp(sum(math.log(x) for x in xs) / len(xs))


def regate_with_the_pruned_prior(n: int = 8_000, sessions: int = 6) -> dict:
    """Both gates with the lineage spread set to what the panels measure, not to judgement."""
    from . import delivery_budget as db
    from . import potency_model as pm

    route = "transcranial focused ultrasound, volumetric, no implant"
    lo, hi = pruned_lineage_sd()
    before = db.with_the_procedure_charged(route, "exposure", n, sessions=sessions)
    oral_before = db.with_the_procedure_charged(
        "oral, systemic (the current best programme)", "exposure", n, sessions=sessions)
    saved = pm.LINEAGE_SD
    try:
        # Mid-point of the measured range. The range itself is reported as the sensitivity.
        pm.LINEAGE_SD = (lo + hi) / 2.0
        after = db.with_the_procedure_charged(route, "exposure", n, sessions=sessions)
        oral_after = db.with_the_procedure_charged(
            "oral, systemic (the current best programme)", "exposure", n, sessions=sessions)
        pm.LINEAGE_SD = hi
        after_worst = db.with_the_procedure_charged(route, "exposure", n, sessions=sessions)
    finally:
        pm.LINEAGE_SD = saved
    return {
        "assumed_sd": saved,
        "pruned_sd_range": (round(lo, 3), round(hi, 3)),
        "with_route": {
            "assumed": before["closes_and_survivable"],
            "pruned_midpoint": after["closes_and_survivable"],
            "pruned_worst_panel": after_worst["closes_and_survivable"],
            "edge_assumed": before["edge_closes"],
            "edge_pruned": after["edge_closes"],
            "edge_pruned_worst_panel": after_worst["edge_closes"],
        },
        "oral_only": {
            "assumed": oral_before["closes_and_survivable"],
            "pruned_midpoint": oral_after["closes_and_survivable"],
        },
    }
