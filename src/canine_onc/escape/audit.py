"""Independent audit of an escape universe, built from an EXTERNAL taxonomy.

A ledger's own route list cannot certify its own completeness: asking "what is
missing?" while re-reading the list that shaped the question finds nothing
(the recurring failure recorded on the reference branch, rules 9 and 16). The
fix is to rebuild the candidate universe from a taxonomy that does not know
about this project, then diff.

The external taxonomies used here, named so the next reviewer can pick a
different one:

  * **Hallmarks of Cancer** (Hanahan 2022, Cancer Discovery; Hanahan & Weinberg
    2011) -- read for capability CATEGORIES a durable therapy must deny the
    tumour, not for drugs.
  * **Cancer drug-resistance reviews** -- Holohan et al. 2013 (Nat Rev Cancer,
    PMID 24060863) and Vasan/Baselga/Hyman 2019 (Nature, PMID 31723286) -- read
    for resistance CATEGORIES.

Each candidate route is matched against the ledger BY MECHANISM/AXIS, not by
name, and reported as ALREADY_IN_LIST, SUBSUMED (a real mechanism already
covered by a listed route, so it adds no new requirement), or NEW_GAP.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from canine_onc.escape.routes import ClosureLedger

__all__ = ["EXTERNAL_TAXONOMY", "AuditOutcome", "Candidate", "audit_universe"]


class AuditOutcome(Enum):
    ALREADY_IN_LIST = "same mechanism already enumerated in the ledger"
    SUBSUMED = "real, but covered by a listed route; adds no new requirement"
    NEW_GAP = "a mechanism the ledger does not contain"


@dataclass(frozen=True)
class Candidate:
    """One escape route proposed independently of the ledger."""

    tag: str
    name: str
    axis: str
    source: str  # the external taxonomy entry
    expected_axis_in_ledger: bool  # whether a well-formed ledger should cover this axis


# The external enumeration. ``expected_axis_in_ledger`` encodes which axes a
# complete durable-therapy ledger must address; a candidate on a covered axis is
# ALREADY_IN_LIST/SUBSUMED, one on an uncovered axis is a NEW_GAP.
EXTERNAL_TAXONOMY: tuple[Candidate, ...] = (
    Candidate("H1", "sustained proliferative signalling", "bypass",
              "Hanahan2022:hallmark", True),
    Candidate("H2", "evading growth suppressors", "bypass", "Hanahan2022:hallmark", True),
    Candidate("H3", "resisting cell death (apoptosis evasion)", "apoptosis",
              "Hanahan2022:hallmark", True),
    Candidate("H4", "replicative immortality / telomere maintenance", "bypass",
              "Hanahan2022:hallmark", True),
    Candidate("H5", "inducing/accessing vasculature (angiogenesis)", "microenvironment",
              "Hanahan2022:hallmark", True),
    Candidate("H6", "invasion & metastasis / sanctuary seeding", "sanctuary",
              "Hanahan2022:hallmark", True),
    Candidate("H7", "avoiding immune destruction", "immune", "Hanahan2022:hallmark", True),
    Candidate("H8", "genome instability & mutation (clonal heterogeneity)", "heterogeneity",
              "Hanahan2022:hallmark", True),
    Candidate("H9", "deregulating cellular metabolism", "metabolic",
              "Hanahan2022:hallmark", True),
    Candidate("H10", "non-mutational epigenetic reprogramming (phenotypic plasticity)",
              "phenotypic", "Hanahan2022:hallmark", True),
    Candidate("R1", "drug efflux / ABC-transporter upregulation", "pharmacokinetic",
              "Holohan2013:resistance", True),
    Candidate("R2", "drug-target alteration (mutation/loss of binding site)", "target",
              "Holohan2013:resistance", True),
    Candidate("R3", "pathway reactivation & parallel bypass", "bypass",
              "Vasan2019:resistance", True),
    Candidate("R4", "drug inactivation / altered metabolism", "pharmacokinetic",
              "Holohan2013:resistance", True),
    Candidate("R5", "tumour-cell heterogeneity & pre-existing resistant subclones",
              "heterogeneity", "Vasan2019:resistance", True),
    Candidate("R6", "dormancy / drug-tolerant persister cells", "phenotypic",
              "Vasan2019:resistance", True),
    Candidate("R7", "pharmacological sanctuary (CNS / privileged site)", "sanctuary",
              "Holohan2013:resistance", True),
)


def _ledger_axes(ledger: ClosureLedger) -> set[str]:
    return {c.route.axis for c in ledger.closures}


def audit_universe(ledger: ClosureLedger) -> dict:
    """Diff the ledger against the external taxonomy.

    Returns the per-candidate outcome and, crucially, the list of NEW_GAP
    candidates -- axes the external taxonomy demands that the ledger does not
    cover at all. A NEW_GAP is not necessarily fatal, but it must be folded in
    and closed or recorded as OPEN; silence is not allowed.
    """
    axes = _ledger_axes(ledger)
    results = []
    gaps = []
    for cand in EXTERNAL_TAXONOMY:
        if cand.axis in axes:
            outcome = AuditOutcome.ALREADY_IN_LIST
        elif not cand.expected_axis_in_ledger:
            outcome = AuditOutcome.SUBSUMED
        else:
            outcome = AuditOutcome.NEW_GAP
            gaps.append(cand)
        results.append({
            "tag": cand.tag, "name": cand.name, "axis": cand.axis,
            "source": cand.source, "outcome": outcome.name,
        })
    return {
        "taxonomy": "Hanahan2022 hallmarks + Holohan2013/Vasan2019 resistance categories",
        "ledger_axes": sorted(axes),
        "results": results,
        "new_gaps": [{"tag": c.tag, "name": c.name, "axis": c.axis} for c in gaps],
        "complete_against_taxonomy": not gaps,
    }
