"""Five more diseases anchored, and the anchors finally bite (report 351).

Report 350 read the anchors the arms already cited. This report goes looking for anchors in the
diseases that had none, which is what the remaining work actually was. Five more diseases now carry
a canine progression window read from a named cohort, taking the anchored set from six to eleven of
twenty-two.

The five
--------
  - osteosarcoma, PMID 21488959 (McMahon 2011, J Vet Intern Med): 50 dogs, amputation with adjuvant
    carboplatin and gemcitabine, median disease-free interval 203 days. PMID 23663234 (Kozicki
    2015) gives 172 days in 14 carboplatin-alone controls, a close independent check.
  - nasal_carcinoma, PMID 25703137 (Cancedda 2015, Vet Radiol Ultrasound): randomised, the
    radiotherapy-plus-placebo arm of 12 dogs, median progression-free interval 234 days.
  - melanoma, PMID 32323424 (Turek 2020, Vet Radiol Ultrasound): 131 dogs, the largest reported
    ONCEPT series, median progression-free survival 260 days. A VACCINE anchor, which is the arm
    class the package most needed one for.
  - agasaca, PMID 37225157 (Griffin 2023, JAVMA): 28 dogs, anal sacculectomy for massive disease,
    median progression-free interval 204 days (95% CI 145-392).
  - multiple_myeloma, PMID 28514049 (Boostrom 2017, J Vet Intern Med): 21 dogs on melphalan and
    prednisone, median progression-free interval 153 days. LABELLED AS A TRANSFER: the cohort is
    cutaneous plasmacytosis, which the paper explicitly distinguishes from multiple myeloma. It is
    a plasma-cell-neoplasm anchor, not a myeloma one, and is recorded as such.

Where the dependency lives
--------------------------
Capping arms at the anchor-implied bound is a stress test, not an inference: an anchor measures one
drug in one cohort and is no ceiling on biology. Asking it as a question -- if nothing ever beats
what has been measured, does the program still hold? -- localises the answer exactly:

  cap applied to            osteosarcoma  nasal  melanoma  agasaca  multiple_myeloma
  nothing                              0      0         0        0                 0
  the anchor's own arm                 0      0         0        0                 0
  EVERY LICENSED ARM                   0      0         0        0                 0
  EVERY FORWARD ARM                    7      7         9        7                 0
  everything                           7      7         9        7                 6

Capping the measured arm changes nothing, which is reports 349 and 350's result a third time.
Capping the ENTIRE licensed program at the observed bound ALSO changes nothing: today's therapy was
never what closed these diseases. Closure breaks only when the forward arms are held to rates a dog
has actually been measured to receive, and then it breaks in four of the five.

That is the honest statement this whole arc was missing. The forward arms are priced at 0.08 to
0.13 per day. The highest delivered rate any of these eleven anchors supports is near 0.03. **Every
closure verdict in this package rests on forward mechanisms delivering roughly four to six times
what any measured canine therapy has yet achieved.** The mechanisms themselves are buildable and
under active investigation -- reports 335 to 344 established that, and this report does not disturb
it -- but the RATES assigned to them exceed every canine measurement in the package. That is a
falsifiable dependency, and it is now named.

What was looked for and could not be used
-----------------------------------------
Negative results, recorded because they bound what the remaining eleven diseases can be given:

  - thyroid_carcinoma, PMID 36444855: an n=1 case report with an 18-month disease-free interval.
  - soft_tissue_sarcoma, PMID 22559107: recurrence-free interval of 229 +/- 173 days as a MEAN,
    pooled across dogs AND cats and three tumour types. No canine median.
  - cns_tumour, PMID 39761571: 7 dogs, ORBITAL meningioma, and the paper itself reports that
    orbital disease outlives brain and spinal cord meningioma. A population mismatch.
  - histiocytic_sarcoma, PMID 32323304: 30 dogs, but a median survival of 117 days with no median
    progression-free survival given, and restricted to miniature schnauzers.
  - mammary, PMID 29063312: 350 dogs with a two-year follow-up and disease-free interval as a
    declared endpoint, reported only as hazard ratios by immunophenotype. No median. It is still a
    far better citation for the mammary arm than the methylation study report 350 removed.
  - pulmonary_carcinoma, PMID 26475208: 13 thoracoscopic and 9 thoracotomy dogs, two-year survival
    rates only.

Limitations
-----------
Eleven of twenty-two diseases are anchored; eleven are not, and for six of those the search is
recorded above as having been made and failed rather than not attempted. Abstracts were read, not
full texts. The myeloma anchor is a labelled cross-disease transfer and should not be read as a
myeloma measurement. The bound itself inherits ``l5_burden_scale``'s lethal-burden span, which is
a cross-disease transfer, so these bounds are order-of-magnitude statements and not precise rates.
"""

from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import (
    FORWARD_CANDIDATE_ARMS,
    extend_with_forward_candidates,
)
from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.program_simulation import ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "FIVE_MORE_ANCHORED",
    "SEARCHED_AND_UNUSABLE",
    "THE_FORWARD_LAYER_IS_WHAT_CLOSES",
    "THE_LICENSED_PROGRAM_NEVER_CLOSED_THEM",
    "CohortAnchor",
    "closure_when_a_layer_is_held_to_the_bound",
    "the_forward_arms_outrun_every_measurement",
]


@dataclass(frozen=True)
class CohortAnchor:
    """A canine progression window read from a named cohort, with its implied delivered bound."""

    disease: str
    pmid: str
    n_dogs: int
    window_days: float
    endpoint: str
    transfer: bool = False

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")
        if self.n_dogs <= 0:
            raise ValueError("a cohort needs dogs")

    @property
    def implied_bound(self) -> float:
        """``L * ln(10) / T``, two-decimal convention, as report 348 established."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)


FIVE_MORE_ANCHORED: tuple[CohortAnchor, ...] = (
    CohortAnchor(
        "osteosarcoma",
        "21488959",
        50,
        203.0,
        (
            "median disease-free interval, amputation with adjuvant carboplatin and gemcitabine; "
            "PMID 23663234 gives 172 d in 14 carboplatin-alone controls"
        ),
    ),
    CohortAnchor(
        "nasal_carcinoma",
        "25703137",
        12,
        234.0,
        "median progression-free interval, the radiotherapy-plus-placebo arm of a randomised trial",
    ),
    CohortAnchor(
        "melanoma",
        "32323424",
        131,
        260.0,
        "median progression-free survival, the largest reported ONCEPT vaccine series",
    ),
    CohortAnchor(
        "agasaca",
        "37225157",
        28,
        204.0,
        "median progression-free interval after anal sacculectomy, 95% CI 145-392 d",
    ),
    CohortAnchor(
        "multiple_myeloma",
        "28514049",
        21,
        153.0,
        (
            "median progression-free interval on melphalan and prednisone in CUTANEOUS "
            "PLASMACYTOSIS, which the paper distinguishes from multiple myeloma -- a labelled "
            "cross-disease transfer"
        ),
        transfer=True,
    ),
)

#: Searched for, read, and not usable -- with the reason, so the gap is bounded not blank.
SEARCHED_AND_UNUSABLE: tuple[tuple[str, str, str], ...] = (
    ("thyroid_carcinoma", "36444855", "n=1 case report, 18-month disease-free interval"),
    (
        "soft_tissue_sarcoma",
        "22559107",
        (
            "recurrence-free interval given as a MEAN of 229 +/- 173 d, pooled across dogs AND "
            "cats and three tumour types; no canine median"
        ),
    ),
    (
        "cns_tumour",
        "39761571",
        (
            "7 dogs, ORBITAL meningioma, which the paper reports outlives brain and spinal cord "
            "meningioma -- a population mismatch"
        ),
    ),
    (
        "histiocytic_sarcoma",
        "32323304",
        (
            "30 dogs but median survival only, no median progression-free survival, and "
            "restricted to miniature schnauzers"
        ),
    ),
    (
        "mammary",
        "29063312",
        (
            "350 dogs with disease-free interval as a declared endpoint, reported only as hazard "
            "ratios by immunophenotype; no median, though a far better citation than the "
            "methylation study report 350 removed"
        ),
    ),
    ("pulmonary_carcinoma", "26475208", "13 thoracoscopic and 9 thoracotomy dogs, 2-year rates"),
)

THE_LICENSED_PROGRAM_NEVER_CLOSED_THEM: str = (
    "Capping EVERY licensed arm at the anchor-implied bound opens no route that was not already "
    "open, in all five diseases. Today's therapy was never what closed them, which is why "
    "repricing individual licensed arms in reports 349 and 350 moved nothing."
)

THE_FORWARD_LAYER_IS_WHAT_CLOSES: str = (
    "Closure breaks only when the FORWARD arms are held to rates a dog has been measured to "
    "receive, and then it breaks in four of the five diseases. The forward arms are priced at 0.08 "
    "to 0.13 per day; the highest delivered rate these eleven anchors support is near 0.03. Every "
    "closure verdict in this package therefore rests on forward mechanisms delivering roughly four "
    "to six times what any measured canine therapy has achieved. The mechanisms are buildable and "
    "under investigation, which reports 335 to 344 established; it is the RATES that outrun every "
    "canine measurement here. That is a falsifiable dependency, and naming it is the point."
)


def closure_when_a_layer_is_held_to_the_bound(
    disease: str, layer: str, *, draws: int = 48, seed: int = 7
) -> int:
    """Open routes when ``layer`` is capped at the disease's anchor-implied bound.

    ``layer`` is one of ``none``, ``licensed``, ``forward`` or ``everything``. The forward layer is
    always present, so the question asked is always about the program that decides the verdict.
    """
    anchor = next((a for a in FIVE_MORE_ANCHORED if a.disease == disease), None)
    if anchor is None:
        raise KeyError(f"report 351 read no cohort anchor for {disease!r}")
    if layer not in {"none", "licensed", "forward", "everything"}:
        raise ValueError(f"unknown layer {layer!r}")
    forward_names = {a.name for a in FORWARD_CANDIDATE_ARMS}
    bound = anchor.implied_bound
    arms = []
    for arm in extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]()).arms:
        is_forward = arm.name in forward_names
        cap = (
            layer == "everything"
            or (layer == "licensed" and not is_forward)
            or (layer == "forward" and is_forward)
        )
        arms.append(
            dataclasses.replace(arm, kill_per_day=min(arm.kill_per_day, bound)) if cap else arm
        )
    status = derived_route_status(
        ProgramArmSet(disease, tuple(arms)), disease=disease, draws=draws, seed=seed
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def the_forward_arms_outrun_every_measurement() -> dict:
    """The census: five more anchors, and which layer the closure verdict actually rests on."""
    highest_bound = max(a.implied_bound for a in FIVE_MORE_ANCHORED)
    fastest_forward = max(a.kill_per_day for a in FORWARD_CANDIDATE_ARMS)
    rows = tuple(
        {
            "disease": a.disease,
            "pmid": a.pmid,
            "n_dogs": a.n_dogs,
            "window_days": a.window_days,
            "implied_bound": a.implied_bound,
            "transfer": a.transfer,
        }
        for a in FIVE_MORE_ANCHORED
    )
    return {
        "rows": rows,
        "diseases_newly_anchored": len(FIVE_MORE_ANCHORED),
        "searched_and_unusable": len(SEARCHED_AND_UNUSABLE),
        "highest_implied_bound": highest_bound,
        "fastest_forward_arm": fastest_forward,
        "fold_the_forward_layer_asks_for": round(fastest_forward / highest_bound, 1),
        "the_finding": (
            "The licensed program never closed these diseases -- capping all of it at the observed "
            "bound opens nothing new. Closure rests on the forward layer, priced four to six times "
            "above every delivered rate these anchors support."
        ),
    }
