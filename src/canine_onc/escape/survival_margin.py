"""Survival-derived net-rate margins: the reference branch's "finite survival is a
positive net growth rate, therefore OPEN" logic, computed from measured MSTs.

The durable-response branches' distinctive move was to refuse odds and instead
*compute a margin*: a program closes a route only if its kill rate out-paces the
tumour's regrowth (``kill > growth bar``); a finite expected survival means the
net rate is still positive, which is structurally OPEN, not a gamble worth taking.

``margin.py`` ports the kill-vs-bar arithmetic but needs an absolute kill rate
(IC50 x exposure), which is only grounded for lymphoma. This module supplies the
*other* half of the same logic for cancers where the grounded quantity is a
**measured median survival time (MST)** rather than a PK-derived kill rate -- and
it does so using only the RATIO of survival times, so nothing is fabricated:

Model (stated so it can be checked):
    Treat tumour burden as B(t) = B0 * exp(r_net * t) up to a fixed lethal burden
    B_lethal. Then expected survival T = ln(B_lethal / B0) / r_net. For two arms of
    the SAME disease (same B_lethal/B0), the lethal-burden factor cancels, so

        r_treated / r_baseline = T_baseline / T_treated.

    This needs no absolute rate and no PK -- only the measured MST ratio. It yields
    the *fold reduction* in net growth rate a program buys.

The decision (the honest, uncomfortable part, exactly as on the reference branch):
    A FINITE treated MST means r_treated > 0 -- the tumour still wins, later. A
    positive net rate does NOT meet a durable-control bar (which requires net rate
    <= 0, i.e. no regrowth). So survival data alone can show a program *slows* a
    cancer (a real, quantified effect) but can NEVER by itself CLOSE a route:
    closure needs independent evidence of no regrowth (a cure fraction / absence of
    recurrence), which is a different measurement. :func:`survival_rate_suppression`
    returns the fold-slowing; :func:`survival_margin_status` returns OPEN for any
    finite-MST slowing and refuses to upgrade to CLOSED without cure evidence.

This vindicates the qualitative ledger quantitatively: every finite-MST PARTIAL in
the catalogue is correctly NOT closed, and only the cure-grade signals (CTVT
complete remission; HCC resection with no local recurrence) are consistent with a
closed route. It is an analysis, not veterinary advice.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "ANCHORED_SURVIVAL",
    "SurvivalArm",
    "SurvivalSuppression",
    "survival_margin_status",
    "survival_rate_suppression",
]


@dataclass(frozen=True)
class SurvivalArm:
    """One measured survival arm: a median survival time with its source."""

    label: str
    mst_days: float
    source: str  # PMID or consensus tag
    censored_long_tail: bool = False  # True when the value is a reported lower bound (>N days)
    endpoint: str = "median survival"  # the time-to-event endpoint, e.g. "time-to-progression"

    def __post_init__(self) -> None:
        if self.mst_days <= 0:
            raise ValueError(f"{self.label}: the time-to-event value must be a positive number of days")
        if not self.source:
            raise ValueError(f"{self.label}: a survival arm needs a source")


@dataclass(frozen=True)
class SurvivalSuppression:
    """The fold reduction in net growth rate a treated arm buys over a baseline.

    ``fold_slowing`` = r_baseline / r_treated = MST_treated / MST_baseline (>1 means
    the treated arm grows net-slower). It is a *slowing*, never a closure: a finite
    treated MST still implies a positive net rate.
    """

    treated: SurvivalArm
    baseline: SurvivalArm

    @property
    def fold_slowing(self) -> float:
        # r_baseline / r_treated = T_treated / T_baseline (lethal-burden factor cancels)
        return self.treated.mst_days / self.baseline.mst_days

    @property
    def net_rate_still_positive(self) -> bool:
        """A finite treated MST always implies a positive net growth rate."""
        return not math.isinf(self.treated.mst_days)

    def as_claim(self) -> Claim:
        return Claim(
            name=f"survival-slowing-{self.treated.label}",
            statement=(
                f"{self.treated.label} ({self.treated.endpoint} {self.treated.mst_days:g} d) grows "
                f"net {self.fold_slowing:.2f}x slower than {self.baseline.label} "
                f"({self.baseline.endpoint} {self.baseline.mst_days:g} d); the finite treated value "
                f"means the net growth rate is still POSITIVE, so this slows but does not close the disease."
            ),
            provenance=Provenance(
                Grade.DERIVED,
                source=f"model:exponential-burden-ratio+{self.treated.source}+{self.baseline.source}",
                note="ratio-only model (no absolute kill rate / no PK invented); "
                "assumes exponential burden to a fixed lethal threshold shared by both arms",
            ),
        )


def survival_rate_suppression(treated: SurvivalArm, baseline: SurvivalArm) -> SurvivalSuppression:
    """Fold slowing in net growth rate from two measured survival arms of one disease."""
    return SurvivalSuppression(treated=treated, baseline=baseline)


def survival_margin_status(
    suppression: SurvivalSuppression, *, cure_evidence: Claim | None = None
) -> tuple[str, Claim]:
    """Decide what a survival signal licenses.

    * finite treated MST, no cure evidence -> ("OPEN", slowing-claim):
      a positive net rate is not durable control, however large the slowing.
    * cure_evidence that meets the bar                 -> ("CLOSED-ELIGIBLE", cure_evidence):
      survival slowing plus independent no-regrowth evidence is consistent with a
      closed route; the ledger still decides closure through RouteClosure.

    The function never returns CLOSED on survival data alone -- that is the guard.
    """
    slowing = suppression.as_claim()
    if cure_evidence is not None and not cure_evidence.is_open:
        return ("CLOSED-ELIGIBLE", cure_evidence)
    return ("OPEN", slowing)


# Anchored measured survival arms (PMIDs verified via PubMed in this program).
# Baselines are measured/consensus untreated or non-surgical arms of the SAME study
# where available, so the ratio model is applied within one disease.
ANCHORED_SURVIVAL: dict[str, SurvivalSuppression] = {
    # Massive HCC: non-surgical arm is the within-study baseline (Liptak 2004, PMID 15521445).
    # Treated arm MST is a reported lower bound (>1460 d) -> slowing is a conservative floor.
    "hepatocellular_carcinoma": survival_rate_suppression(
        treated=SurvivalArm("HCC lobectomy", 1460.0, "PMID:15521445", censored_long_tail=True),
        baseline=SurvivalArm("HCC non-surgical", 270.0, "PMID:15521445"),
    ),
    # Nasal carcinoma: a CLEAN within-study two-arm ratio, both arms measured in the
    # same randomized trial (Cancedda 2015, PMID 25703137) -- RT + firocoxib (OS 335 d)
    # vs RT + placebo (OS 244 d). No baseline is asserted; the ratio quantifies only the
    # COX-2 add-on, which buys ~1.37x net slowing (not significant) -- exactly why the
    # COX-2 microenvironment route is PARTIAL, never CLOSED.
    "nasal_carcinoma": survival_rate_suppression(
        treated=SurvivalArm("nasal RT + firocoxib", 335.0, "PMID:25703137"),
        baseline=SurvivalArm("nasal RT + placebo", 244.0, "PMID:25703137"),
    ),
    # Urothelial carcinoma: a within-study randomized two-arm ratio (Knapp 2016,
    # PMID 27376143) -- vinblastine progression-free interval 143 d vs vinblastine +
    # piroxicam 199 d (remission 22% -> 58%, P<.02). The COX add-on buys ~1.39x on PFI,
    # quantifying why the COX-2 microenvironment route is PARTIAL not CLOSED. (The study's
    # OS comparison is confounded by a sequential-piroxicam crossover arm, so the clean
    # randomized PFI endpoint is used, labelled as PFI.)
    "urothelial": survival_rate_suppression(
        treated=SurvivalArm("UC vinblastine + piroxicam", 199.0, "PMID:27376143",
                            endpoint="progression-free interval"),
        baseline=SurvivalArm("UC vinblastine alone", 143.0, "PMID:27376143",
                             endpoint="progression-free interval"),
    ),
    # Histiocytic sarcoma: lomustine MST 106 d (Skorupski 2007, PMID 17338159). Untreated
    # disseminated HS is rapidly fatal (weeks); a conservative 30-day baseline (labelled
    # consensus) gives a LOWER-bound slowing. Still finite => OPEN.
    "histiocytic_sarcoma": survival_rate_suppression(
        treated=SurvivalArm("HS lomustine", 106.0, "PMID:17338159"),
        baseline=SurvivalArm("HS untreated (conservative)", 30.0, "consensus:HS-untreated"),
    ),
    # Mast cell tumour: a CLEAN within-study two-arm ratio from a double-blind
    # placebo-controlled RCT (Hahn 2008, PMID 18823406) -- masitinib raised overall
    # time-to-progression from 75 d (placebo) to 118 d (P=.038). Endpoint is TTP, not
    # survival, labelled as such. The KIT inhibitor buys ~1.57x net slowing overall
    # (3.37x as first-line, 253 vs 75 d) -- quantifying why the KIT route is PARTIAL.
    "mct": survival_rate_suppression(
        treated=SurvivalArm("MCT masitinib", 118.0, "PMID:18823406", endpoint="time-to-progression"),
        baseline=SurvivalArm("MCT placebo", 75.0, "PMID:18823406", endpoint="time-to-progression"),
    ),
    # Osteosarcoma: amputation + carboplatin MST 321 d (Bergman 1996, PMID 8683484),
    # which that same prospective trial found significantly longer than amputation alone
    # (P<.001). No in-study amputation-alone MST is printed, so a conservative 135-day
    # baseline (labelled consensus) is used as a LOWER bound -- the computed slowing is a
    # floor, not an overstatement. Still finite => still OPEN (the pulmonary metastatic
    # reservoir is why).
    "osteosarcoma": survival_rate_suppression(
        treated=SurvivalArm("OSA amputation + carboplatin", 321.0, "PMID:8683484"),
        baseline=SurvivalArm("OSA amputation alone (conservative)", 135.0,
                             "consensus:OSA-amputation-alone"),
    ),
    # Multiple myeloma: treated MST 540 d (Matus 1986, PMID 3721983). No untreated arm was
    # reported; a conservative historical untreated baseline for symptomatic canine myeloma is
    # on the order of weeks. We use a deliberately conservative 60-day baseline labelled
    # consensus, so the computed slowing is a LOWER bound, not an overstatement.
    "multiple_myeloma": survival_rate_suppression(
        treated=SurvivalArm("myeloma melphalan/prednisolone", 540.0, "PMID:3721983"),
        baseline=SurvivalArm("myeloma untreated (conservative)", 60.0, "consensus:myeloma-untreated"),
    ),
}
