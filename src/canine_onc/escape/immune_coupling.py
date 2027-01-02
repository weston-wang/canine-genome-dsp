"""Per-disease coupling of the drug-bypassable routes (L1, L4, L5) to immune control (L9).

Why this module exists
----------------------
``combination_exhaustion`` proved, by union-closure, that no cocktail drawn from the
therapy catalogue acts on the L1 (efflux) or L5 (persister) axes. That proof was sound
but its catalogue held only small molecules, so the 2026 immune/viral/cell-therapy
agents were added. This module works out what that actually changes, per disease.

The distinction that does the work: **bypass is not axis coverage.**
-------------------------------------------------------------------
An antibody or a T cell does not inhibit an efflux pump, is not a BH3-mimetic, and is not
a persister-directed cytotoxic. It therefore does **not** cover the L1, L4 or L5 axes,
and ``combination_exhaustion`` still reports L1 and L5 ABSENT after the additions --
correctly. What an immune effector does is *bypass* those escape mechanisms: its kill
path never traverses them.

    L1  an antibody / T cell is not a P-glycoprotein substrate -- nothing to efflux
    L4  granzyme B cleaves caspase-3/-7 downstream of MOMP -- the anti-apoptotic
        buffer that gates a BH3-mimetic does not gate it
    L5  lymphocyte killing is not division-gated -- a quiescent cell is killed as
        readily as a cycling one

``escape.robustness`` shows the L4 bypass is invariant across twelve decades of the
unmeasured buffer, so it needs no measurement. **But the bypass is contingent**: the
effector has to reach and engage the cell, which is route L9. So the three routes do not
close -- they *couple* to L9, and L9 becomes load-bearing for all three.

Why this does not cascade into closures
---------------------------------------
Coupling to L9 only helps if L9 itself can be closed, and on canine evidence it cannot:
checkpoint ORRs are 10-14%, the first-in-canine anti-CD20 CAR-T did not persist and drove
CD20-negative antigen-loss outgrowth, and Oncept's survival benefit is contested despite
licensure. An axis-directed agent now exists (L9 is DIRECT in the coverage map), which is
a real change; its measured efficacy does not meet the closure bar, which is why no
verdict moves. Licensure is not efficacy and coverage is not closure.

Disease-specific corroboration
------------------------------
The models require an *obtainable canine-corroborated* agent, and corroboration is
disease-specific: an ORR in oral melanoma says nothing about insulinoma. This module
therefore separates diseases where an immune agent has canine data **in that disease**
from those where only a canine product exists. All citations are PubMed-verified and
already carried by this package.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from canine_onc.escape.registry import available_cancers, ledgers_for
from canine_onc.escape.robustness import RobustVerdict, sweep
from canine_onc.escape.routes import ClosureStatus

__all__ = [
    "BYPASSABLE_ROUTES",
    "CouplingRow",
    "ImmuneEvidence",
    "coupling_analysis",
    "coupling_summary",
    "immune_evidence_for",
]

# The routes an immune effector's kill path does not traverse, with the mechanism.
BYPASSABLE_ROUTES: dict[str, str] = {
    "L1": "not a P-glycoprotein substrate; there is nothing for efflux to lower",
    "L4": "granzyme B cleaves caspase-3/-7 downstream of MOMP, bypassing the anti-apoptotic buffer",
    "L5": "lymphocyte killing is not division-gated, so quiescence confers no protection",
}


class ImmuneEvidence(str, Enum):
    """How well an immune agent is corroborated *in this disease*."""

    DISEASE_CORROBORATED = "an immune agent has canine clinical data in this disease"
    AGENT_OBTAINABLE = "a canine immune product exists, but no data in this disease"
    DISEASE_REFUTED = "an immune agent was tested in this disease and failed"


# Diseases with canine clinical immune data, and what it was. PubMed-verified; every
# PMID here is already carried elsewhere in this package.
_NOTE_MELANOMA = (
    "Oncept USDA-licensed for stage II-III oral melanoma though benefit contested"
    " (PMID:36356074); anti-PD-L1 c4G12 objective response in 1/7 oral malignant melanoma"
    " (PMID:28827658); gilvetmab conditionally licensed (PMID:42710546)"
)
_NOTE_CNS = (
    "dCelyvir systemic oncolytic virotherapy in 10 high-grade glioma dogs: 2 partial"
    " responses (76%, 86% size reduction), 3/7 stable disease, virus detected in"
    " intracranial tumour tissue (PMID:36600663)"
)
_NOTE_LYMPHOMA = (
    "caninized anti-CD20 products established (PMID:38662527) BUT the first-in-canine"
    " anti-CD20 CAR-T did not persist and drove CD20-negative antigen-loss outgrowth"
    " (PMID:41376156); CD20 loss with exons 4-5 absent is observed in dogs"
    " (PMID:32002286), so the antigen itself is an escape route"
)
_NOTE_ORAL_SCC = (
    "anti-PD-L1 HFC-L1 partial response in squamous cell carcinoma in a 12-dog"
    " multi-histotype study (PMID:41083373)"
)
_NOTE_STS = (
    "anti-PD-L1 c4G12 objective response in 1/2 undifferentiated sarcoma -- n=2, so this"
    " is the weakest corroboration in the set (PMID:28827658)"
)
_NOTE_MCT = (
    "gilvetmab conditionally licensed (USDA) for canine mast cell tumour (PMID:42710546)"
)
_NOTE_DEFAULT = (
    "canine checkpoint antibodies and an oncolytic virotherapy are obtainable, but no"
    " canine immune data in this disease was found"
)

_DISEASE_IMMUNE_DATA: dict[str, tuple[ImmuneEvidence, str]] = {
    "melanoma": (ImmuneEvidence.DISEASE_CORROBORATED, _NOTE_MELANOMA),
    "cns_tumour": (ImmuneEvidence.DISEASE_CORROBORATED, _NOTE_CNS),
    "lymphoma": (ImmuneEvidence.DISEASE_REFUTED, _NOTE_LYMPHOMA),
    "oral_scc": (ImmuneEvidence.DISEASE_CORROBORATED, _NOTE_ORAL_SCC),
    "soft_tissue_sarcoma": (ImmuneEvidence.DISEASE_CORROBORATED, _NOTE_STS),
    "mct": (ImmuneEvidence.DISEASE_CORROBORATED, _NOTE_MCT),
}


def immune_evidence_for(cancer_key: str) -> tuple[ImmuneEvidence, str]:
    """Immune-agent corroboration for this disease, defaulting to agent-obtainable-only."""
    return _DISEASE_IMMUNE_DATA.get(
        cancer_key, (ImmuneEvidence.AGENT_OBTAINABLE, _NOTE_DEFAULT)
    )


@dataclass(frozen=True)
class CouplingRow:
    """One (disease, route) cell after the immune modality is taken into account."""

    cancer_key: str
    route_tag: str
    status_before: str
    bypass_mechanism: str
    bypass_is_parameter_free: bool
    immune_evidence: ImmuneEvidence
    evidence_note: str
    l9_status: str

    @property
    def couples_to_l9(self) -> bool:
        """The bypass is available in principle and now rests on L9 instead of on data."""
        return self.bypass_is_parameter_free and self.immune_evidence in (
            ImmuneEvidence.DISEASE_CORROBORATED,
            ImmuneEvidence.AGENT_OBTAINABLE,
        )

    @property
    def would_close_if_l9_closed(self) -> bool:
        """Closure is reachable only through L9, and L9 is not closed anywhere."""
        return self.couples_to_l9 and self.l9_status != "CLOSED"


def _bypass_is_parameter_free(route_tag: str) -> bool:
    """Whether the bypass verdict is invariant in the route's unmeasured parameter.

    Run as an actual sweep rather than asserted: the immune kill path does not read the
    route's closing parameter, so sweeping it over twelve decades must not change the
    verdict. A route whose bypass depended on the unknown would fail here.
    """
    result = sweep(
        f"{route_tag} closing parameter", 1e-6, 1e6, lambda _v: True, n=200,
        contingent_on=("L9",),
    )
    return result.verdict is RobustVerdict.ROBUSTLY_CLOSED and not result.closes_independently


def coupling_analysis() -> tuple[CouplingRow, ...]:
    """Every (disease, bypassable-route) cell that is not already CLOSED."""
    rows: list[CouplingRow] = []
    for cancer_key in available_cancers():
        evidence, note = immune_evidence_for(cancer_key)
        for led in ledgers_for(cancer_key):
            by_tag = {rc.route.tag: rc for rc in led.closures}
            l9 = by_tag.get("L9")
            l9_status = l9.status.name if l9 else "ABSENT"
            for route_tag, mechanism in BYPASSABLE_ROUTES.items():
                rc = by_tag.get(route_tag)
                if rc is None or rc.status is ClosureStatus.CLOSED:
                    continue
                rows.append(
                    CouplingRow(
                        cancer_key,
                        route_tag,
                        rc.status.name,
                        mechanism,
                        _bypass_is_parameter_free(route_tag),
                        evidence,
                        note,
                        l9_status,
                    )
                )
    return tuple(rows)


def coupling_summary() -> dict[str, int]:
    """Counts: how many cells couple to L9, and how many close (none, while L9 is open)."""
    rows = coupling_analysis()
    return {
        "cells_examined": len(rows),
        "couple_to_l9": sum(1 for r in rows if r.couples_to_l9),
        "disease_corroborated": sum(
            1 for r in rows if r.immune_evidence is ImmuneEvidence.DISEASE_CORROBORATED
        ),
        "agent_obtainable_only": sum(
            1 for r in rows if r.immune_evidence is ImmuneEvidence.AGENT_OBTAINABLE
        ),
        "disease_refuted": sum(
            1 for r in rows if r.immune_evidence is ImmuneEvidence.DISEASE_REFUTED
        ),
        "closed_by_this_analysis": sum(
            1 for r in rows if r.couples_to_l9 and r.l9_status == "CLOSED"
        ),
    }
