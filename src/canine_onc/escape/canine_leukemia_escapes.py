"""Canine leukaemia: a hand-built escape universe, replacing the shared template.

Report 473. Until now canine leukaemia carried the ten-axis template that twelve
cancers shared verbatim (report 472): ten generic route names, ten generic mechanism
sentences, not one naming a gene or citing a canine paper. This module replaces it with
routes enumerated from the canine leukaemia literature.

It carries **eleven** routes, not ten. The target axis holds two, because canine acute
leukaemia escapes a targeted agent in two mechanistically distinct ways -- a driver that
most cases do not carry, and blasts that carry no lineage antigen at all -- and collapsing
them into one route was an artefact of one-route-per-axis bookkeeping, not biology. The
count varying by disease is the point: ten was never a finding.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Outcome and the speed of resistance.** Bennett et al. 2017, Vet Comp Oncol, PMID
  27402031: 50 dogs with acute leukaemia across three academic hospitals; 36 treated with
  cytotoxic chemotherapy, 23 responded for a median of 56 days, median survival with
  treatment **55 days** against 7.5 days untreated or palliated. The authors record that
  **most dogs developed chemoresistance within weeks of initiating treatment**. That is a
  canine-measured statement about the *rate* at which the persister route opens.
* **FLT3-ITD is real and is a minority driver.** Suter et al. 2011, BMC Cancer, PMID
  21272320: FLT3 internal tandem duplications with FLT3 mRNA up-regulation in the canine
  B-cell line GL-1 and in **2 of 7** dogs cytologically diagnosed with ALL. Lestaurtinib
  inhibited GL-1 growth but not two canine lymphoid lines lacking the mutation, and
  downstream mediators (STAT5, ERK) were confirmed by Western blot.
* **Some blasts carry no lineage antigen.** Gelain et al. 2014, Vet Immunol Immunopathol,
  PMID 24629892: of 20 canine acute leukaemias immunophenotyped, **4 were acute
  undifferentiated leukaemias**. An agent directed at a lineage antigen has no target in
  those.
* **CD44 is over-expressed, measured in canine leukaemia.** Same study: CD44 mean
  fluorescent index significantly higher in leukaemic samples than controls, and higher in
  acute leukaemia than in CLL. CD44 is the hyaluronan receptor mediating the cell-matrix
  interaction that holds blasts in the marrow niche.
* **The CNS is reached, and by the same clone.** Conway et al. 2020, Vet Clin Pathol, PMID
  32215932: a dog with T-cell CLL transformed to Richter syndrome with CNS involvement;
  PCR for antigen-receptor rearrangement found a **clonal TCR rearrangement of the same
  molecular size** in the original leukaemic cells, the transformed node and the CSF. The
  sanctuary and the transformation are documented in one animal, clonally linked.
  Independently, Dappiano et al. 2022, Schweiz Arch Tierheilkd, PMID 35383032, report acute
  myelomonocytic leukaemia M4 with **intraparenchymal spinal cord infiltration** at
  postmortem.
* **A prognostic factor that is about marrow function, not tumour burden.** Novacco et al.
  2016, Vet Comp Oncol, PMID 25623886: a normal neutrophil count at presentation
  significantly prolonged survival (P = 0.027), and adding cytosine arabinoside produced a
  moderate but **not significant** increase in median survival.

What is honestly OPEN and uncited
---------------------------------
No canine leukaemia measurement of apoptotic threshold, immune evasion or metabolic
dependency was found. Those three routes are enumerated and named for this disease, and
left OPEN with **no evidence attached**. Per AGENTS.md invariant 1 that is the correct
outcome: a named route with no canine datum, not a borrowed human number.

Limitations
-----------
Canine leukaemia is at least four diseases -- acute lymphoid, acute myeloid, acute
undifferentiated and chronic lymphocytic -- with survival differing by more than an order
of magnitude, and this universe prices the acute presentation, which is the one that
kills quickly. The CLL arm of the standard programme is addressed only where a route is
specific to it. Two of the sanctuary and transformation anchors are **single case
reports**, which establish that a route exists in dogs, never how often it is taken.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_LEUKEMIA", "canine_leukemia_ledger"]

_BENNETT = "PMID:27402031"
_SUTER = "PMID:21272320"
_GELAIN = "PMID:24629892"
_CONWAY = "PMID:32215932"
_DAPPIANO = "PMID:35383032"
_NOVACCO = "PMID:25623886"

#: Eleven routes. The target axis carries two; every other axis carries one.
ESCAPE_UNIVERSE_LEUKEMIA: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1",
        "Marrow-shared dose ceiling",
        "The tumour occupies the compartment whose toxicity limits the dose. Acute "
        "leukaemia presents with a major cytopenia by definition, so the cytopenia that "
        "caps cytotoxic dose intensity is caused by the disease being treated; a normal "
        "neutrophil count at presentation significantly prolongs survival.",
        "pharmacokinetic",
        _NOVACCO,
    ),
    EscapeRoute(
        "L2",
        "Lineage-null blasts present no antigen",
        "Acute undifferentiated leukaemia (4 of 20 canine acute leukaemias phenotyped) "
        "expresses no lineage-defining antigen, so an antigen-directed agent has no target "
        "at all -- a different failure from losing a target the tumour once had.",
        "target",
        _GELAIN,
    ),
    EscapeRoute(
        "L3",
        "STAT5 and ERK signalling downstream of the receptor",
        "FLT3 activation signals through STAT5 and ERK, confirmed by Western blot in canine "
        "FLT3-ITD cells; activation of those mediators by any upstream input sustains "
        "proliferation when the receptor itself is inhibited.",
        "bypass",
        _SUTER,
    ),
    EscapeRoute(
        "L4",
        "Blast apoptotic threshold",
        "Blasts survive the apoptotic signal that cytarabine, cyclophosphamide and "
        "prednisolone depend on. No canine leukaemia measurement of this threshold exists.",
        "apoptosis",
        "no canine datum",
    ),
    EscapeRoute(
        "L5",
        "Chemoresistance within weeks of induction",
        "Across 50 dogs, responses lasted a median of 56 days and most dogs developed "
        "chemoresistance within weeks of starting treatment -- the persister route is not "
        "merely present in canine acute leukaemia, it is measured as fast.",
        "phenotypic",
        _BENNETT,
    ),
    EscapeRoute(
        "L6",
        "Central nervous system and spinal cord parenchyma",
        "Leukaemic cells reach the CSF and the spinal cord parenchyma in dogs: a clonally "
        "identical TCR rearrangement was recovered from blood, node and CSF in one animal, "
        "and intraparenchymal spinal cord infiltration was found at postmortem in another. "
        "Systemic cytotoxics do not reliably follow.",
        "sanctuary",
        _CONWAY + "+" + _DAPPIANO,
    ),
    EscapeRoute(
        "L7",
        "Richter transformation of an indolent clone",
        "An indolent CLL clone transforms to aggressive large-cell disease while remaining "
        "the same clone by antigen-receptor rearrangement. The programme that controlled "
        "the indolent disease does not control what it becomes.",
        "heterogeneity",
        _CONWAY,
    ),
    EscapeRoute(
        "L8",
        "CD44-mediated marrow niche adhesion",
        "CD44, the hyaluronan receptor mediating cell-matrix adhesion, is expressed "
        "significantly above control in canine leukaemia and higher in acute leukaemia than "
        "in CLL. Adhesion to the marrow niche is a measured property of these cells, and "
        "the standard programme does not address it.",
        "microenvironment",
        _GELAIN,
    ),
    EscapeRoute(
        "L9",
        "Immune evasion by leukaemic blasts",
        "No tumour-directed immune effector is engaged by chlorambucil, prednisolone or "
        "cytotoxic induction. No canine leukaemia measurement of blast immune evasion "
        "exists.",
        "immune",
        "no canine datum",
    ),
    EscapeRoute(
        "L10",
        "Metabolic dependency escape",
        "No metabolic dependency of canine leukaemic blasts is targeted by this programme, "
        "and none is measured in dogs.",
        "metabolic",
        "no canine datum",
    ),
    EscapeRoute(
        "L11",
        "FLT3-ITD is a minority driver",
        "FLT3 internal tandem duplication with FLT3 up-regulation occurs in a minority of "
        "canine ALL (2 of 7 dogs, plus the GL-1 line); a FLT3 inhibitor active against "
        "mutant cells leaves the majority of cases untouched.",
        "target",
        _SUTER,
    ),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_LEUKEMIA}


def canine_leukemia_ledger() -> ClosureLedger:
    """Escape closure of canine leukaemia under its standard programme. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"],
            ClosureStatus.OPEN,
            "none (the disease causes the cytopenia that caps the dose)",
            Claim(
                "leukemia-neutrophil-prognosis",
                "A normal neutrophil count at presentation significantly prolonged survival "
                "(P = 0.027); adding cytosine arabinoside did not significantly improve it.",
                Provenance(
                    Grade.MEASURED,
                    source=_NOVACCO,
                    note="canine retrospective cohort; marrow function is prognostic, "
                    "which is what a shared-compartment dose ceiling predicts",
                ),
            ),
            sites_open=("dose-intensity-ceiling", "marrow-function-at-presentation"),
        ),
        # Derivational, carried over from report 284 and restated against the named route:
        # the standard programme targets no antigen, so antigen loss cannot escape it.
        RouteClosure(
            _U["L2"],
            ClosureStatus.CLOSED,
            "not engaged: chlorambucil, prednisolone and cytotoxic induction depend on no "
            "surface antigen, so lineage-null blasts have nothing to escape from",
            Claim(
                "leukemia-no-antigen-engaged",
                "The standard canine programme administers no antigen-directed agent, so "
                "absence of a lineage antigen cannot mediate escape from it.",
                Provenance(
                    Grade.DERIVED,
                    source=_GELAIN,
                    note="derivational closure: the route is closed by what the programme "
                    "does not use, not by evidence that the mechanism is absent. It reopens "
                    "the moment an antigen-directed arm is added.",
                ),
            ),
        ),
        RouteClosure(
            _U["L3"],
            ClosureStatus.OPEN,
            "none (no arm in the standard programme addresses STAT5 or ERK)",
            Claim(
                "leukemia-downstream",
                "STAT5 and ERK were confirmed as downstream mediators of canine FLT3-ITD "
                "activation by Western blot.",
                Provenance(
                    Grade.MEASURED,
                    source=_SUTER,
                    note="canine; establishes the bypass node exists, not that it is used "
                    "under treatment",
                ),
            ),
            sites_open=("STAT5-reactivation", "ERK-reactivation"),
        ),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"],
            ClosureStatus.OPEN,
            "none (resistance is measured to arrive within weeks)",
            Claim(
                "leukemia-fast-resistance",
                "50 dogs; 23 of 36 treated responded for a median of 56 days, median "
                "survival 55 days, and most dogs developed chemoresistance within weeks.",
                Provenance(
                    Grade.MEASURED,
                    source=_BENNETT,
                    note="three academic hospitals, 1989-2014; a measured rate, not an "
                    "assertion that persisters exist",
                ),
            ),
            sites_open=("persister-fraction-unmeasured", "resistance-within-weeks"),
        ),
        RouteClosure(
            _U["L6"],
            ClosureStatus.OPEN,
            "none (no CNS-directed arm in the standard programme)",
            Claim(
                "leukemia-cns",
                "Clonally identical TCR rearrangement recovered from blood, lymph node and "
                "CSF in one dog; intraparenchymal spinal cord infiltration at postmortem in "
                "another.",
                Provenance(
                    Grade.MEASURED,
                    source=_CONWAY + "+" + _DAPPIANO,
                    note="two single case reports: they establish the route is taken in "
                    "dogs, never how often",
                ),
            ),
            sites_open=("CSF-compartment", "spinal-cord-parenchyma"),
        ),
        RouteClosure(
            _U["L7"],
            ClosureStatus.OPEN,
            "none (the programme controlling indolent disease does not control the "
            "transformed clone)",
            Claim(
                "leukemia-richter",
                "T-cell CLL transformed to Richter syndrome under chlorambucil and "
                "prednisolone, the transformed cells carrying the same clonal TCR "
                "rearrangement; the dog was euthanased on progression.",
                Provenance(
                    Grade.MEASURED,
                    source=_CONWAY,
                    note="single canine case; clonal identity is PCR-established",
                ),
            ),
            sites_open=("indolent-to-aggressive-transformation",),
        ),
        RouteClosure(
            _U["L8"],
            ClosureStatus.OPEN,
            "none (no arm addresses CD44 or niche adhesion)",
            Claim(
                "leukemia-cd44",
                "CD44 mean fluorescent index significantly higher in canine leukaemia than "
                "in healthy controls, and higher in acute leukaemia than in CLL; CD44 "
                "exon 1-5 transcripts significantly raised in acute leukaemia.",
                Provenance(
                    Grade.MEASURED,
                    source=_GELAIN,
                    note="54 dogs (20 acute, 21 CLL, 13 healthy); expression measured, "
                    "adhesion function inferred from receptor biology",
                ),
            ),
            sites_open=("marrow-niche-adhesion", "hyaluronan-matrix-interaction"),
        ),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"],
            ClosureStatus.OPEN,
            "none meeting the bar (a FLT3 inhibitor addresses the minority that carry the "
            "duplication)",
            Claim(
                "leukemia-flt3",
                "FLT3-ITD with FLT3 up-regulation in 2 of 7 dogs with ALL and in GL-1; "
                "lestaurtinib inhibited GL-1 but not two FLT3-wild-type canine lines.",
                Provenance(
                    Grade.MEASURED,
                    source=_SUTER,
                    note="canine cells and canine cases; the selectivity is the finding and "
                    "the prevalence is the limit",
                ),
            ),
            sites_open=("FLT3-wild-type-majority", "no-canine-in-vivo-FLT3-inhibitor-series"),
        ),
    ]
    return ClosureLedger(
        "canine leukaemia (acute lymphoid, myeloid and undifferentiated; chronic lymphocytic)",
        "chlorambucil + prednisolone (indolent CLL); cytarabine-based cytotoxic induction "
        "(acute, grave)",
        tuple(closures),
    )
