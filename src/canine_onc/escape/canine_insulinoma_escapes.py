"""Canine insulinoma: a hand-built escape universe.

Report 475. **Eleven routes on eleven axes**, the eleventh being ``paraneoplastic``: in this
disease the hormone is the illness. A dog with insulinoma is harmed by insulin, not by tumour
bulk, and the programme is judged on blood glucose.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Surgery resolves the hormone in 80% and 44% of those relapse.** Cleland et al. 2021, Vet
  Comp Oncol, PMID 32558184: 49 dogs treated surgically across two institutions. **39 (80%)
  had immediate resolution of hypoglycaemia and 10 (20%) remained persistently
  hypoglycaemic.** Median survival 561 days for all dogs and **746 days for those whose
  hypoglycaemia resolved**. Median overall euglycaemic time (surgery to first detection of
  hypoglycaemia at any later point) **424 days**, and **44% of those that resolved relapsed
  into hypoglycaemia by two years**. Pathological stage predicted persistent postoperative
  hypoglycaemia, which in turn predicted survival.
* **It is a malignant disease almost by definition.** Buishand 2022, Vet Sci, PMID 36288153:
  canine insulinomas are considered malignant in **more than 95% of cases because they almost
  always metastasise**; diagnosis requires simultaneous hypoglycaemia and insulin within or
  above the high end of the reference interval; staging is preferably by contrast-enhanced CT;
  and **clinical hypoglycaemia almost always returns, through metastasis or tumour regrowth**.

What is honestly OPEN and uncited
---------------------------------
No canine insulinoma measurement of drug exposure, bypass signalling, apoptotic threshold,
clonal heterogeneity, stromal dependency, immune evasion or metabolic-dependency escape was
found. **Seven of eleven routes carry the literal source** ``no canine datum`` -- the highest
proportion of any universe in this package, and an accurate picture of a disease whose canine
literature is built on surgery and glucose curves rather than tumour biology.

Limitations
-----------
PMID 36288153 is a **review**, so its ">95% malignant" is a summary of the veterinary
literature rather than a primary measurement, and it is graded accordingly. A feline surgical
series reporting comparable survival exists and is **deliberately not used here**: AGENTS.md
invariant 2 forbids substituting another species' values for missing canine data, and nothing
is missing that it would fill. No canine medical-management cohort (diazoxide, octreotide,
streptozotocin) is anchored in this universe, so the non-surgical arm is unpriced.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_INSULINOMA", "canine_insulinoma_ledger"]

_CLELAND = "PMID:32558184"
_BUISHAND = "PMID:36288153"
_NO_CANINE_DATUM_INSULINOMA = "no canine datum"

ESCAPE_UNIVERSE_INSULINOMA: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "Drug exposure at pancreatic and metastatic deposits",
        "Any systemic agent must reach both the pancreatic primary and its metastases. No "
        "canine insulinoma exposure measurement exists.",
        "pharmacokinetic", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L2", "Antigen-directed target escape",
        "Loss of a surface antigen an antigen-directed agent would depend on. No such agent is "
        "used in dogs with this disease.",
        "target", _CLELAND),
    EscapeRoute(
        "L3", "Proliferative signalling bypass",
        "Reactivation of growth signalling downstream of a targeted agent. No canine insulinoma "
        "pathway measurement exists.",
        "bypass", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L4", "Neuroendocrine apoptotic threshold",
        "Cells survive the apoptotic signal a cytotoxic would depend on. No canine insulinoma "
        "measurement of this threshold exists.",
        "apoptosis", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L5", "Hypoglycaemia returns after it was resolved",
        "Of dogs rendered euglycaemic by surgery, 44% were hypoglycaemic again within two "
        "years, and the median overall euglycaemic time was 424 days. The programme's own "
        "endpoint is reached and then lost.",
        "phenotypic", _CLELAND),
    EscapeRoute(
        "L6", "Metastatic deposits outside the resected pancreas",
        "Canine insulinomas are regarded as malignant in over 95% of cases because they almost "
        "always metastasise, and pathological stage predicted persistent postoperative "
        "hypoglycaemia -- which is to say, disease the surgeon did not remove.",
        "sanctuary", _BUISHAND + "+" + _CLELAND),
    EscapeRoute(
        "L7", "Clonal heterogeneity among deposits",
        "Primary and metastatic deposits may differ in secretory behaviour or drug sensitivity. "
        "No canine insulinoma measurement of such heterogeneity exists.",
        "heterogeneity", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L8", "Pancreatic and hepatic niche support",
        "The pancreatic and hepatic microenvironments support deposit survival. No canine "
        "measurement of niche dependency in insulinoma exists.",
        "microenvironment", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L9", "Immune evasion by neuroendocrine cells",
        "No tumour-directed immune effector is engaged by pancreatic resection. No canine "
        "insulinoma measurement of immune evasion exists.",
        "immune", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L10", "Metabolic dependency escape",
        "No metabolic dependency of canine insulinoma cells is targeted by the programme, and "
        "none is measured in dogs. (Distinct from the hormone the tumour secretes, which is "
        "route L11.)",
        "metabolic", _NO_CANINE_DATUM_INSULINOMA),
    EscapeRoute(
        "L11", "The insulin is the disease",
        "What harms the dog is secreted insulin, not tumour bulk: 20% of surgically treated "
        "dogs were never rendered euglycaemic at all, those who were lived 746 days against 561 "
        "for the cohort, and clinical hypoglycaemia almost always returns. Removing tumour mass "
        "is only useful here insofar as it lowers a hormone, and the hormone is what is "
        "measured.",
        "paraneoplastic", _CLELAND + "+" + _BUISHAND),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_INSULINOMA}


def canine_insulinoma_ledger() -> ClosureLedger:
    """Escape closure of canine insulinoma under surgical management. OPEN."""
    closures = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: pancreatic resection depends on no surface antigen, so antigen loss "
            "cannot mediate escape from this programme",
            Claim("insulinoma-no-antigen-engaged",
                  "No antigen-directed agent is administered, so antigen loss has nothing to "
                  "act on.",
                  Provenance(Grade.DERIVED, source=_CLELAND,
                             note="derivational closure: closed by what the programme does not "
                             "use. It reopens the moment an antigen-directed arm is added.")),
        ),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (euglycaemia is achieved and then lost in 44% within two years)",
            Claim("insulinoma-relapse",
                  "Median overall euglycaemic time 424 days; 44% of dogs whose hypoglycaemia "
                  "resolved were hypoglycaemic again by two years postoperatively.",
                  Provenance(Grade.MEASURED, source=_CLELAND,
                             note="49 dogs, two institutions; euglycaemic time is measured from "
                             "surgery to first detected hypoglycaemia at any later point")),
            sites_open=("recurrent-hypoglycaemia", "durability-ceiling")),
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none (resection addresses the pancreas; the disease is usually already beyond it)",
            Claim("insulinoma-metastasis",
                  "Canine insulinomas are regarded as malignant in more than 95% of cases "
                  "because they almost always metastasise; pathological stage predicted "
                  "persistent postoperative hypoglycaemia, which predicted survival.",
                  Provenance(Grade.MEASURED, source=_BUISHAND + "+" + _CLELAND,
                             note="the >95% figure is from a REVIEW summarising the veterinary "
                             "literature, not a single primary measurement; the stage-to-"
                             "persistence link is from the 49-dog cohort")),
            sites_open=("hepatic-and-nodal-metastasis", "disease-beyond-resection")),
        RouteClosure(_U["L7"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"], ClosureStatus.PARTIAL,
            "surgery resolves the hypoglycaemia immediately in 80% of dogs and those dogs live "
            "longer (746 vs 561 days); it fails outright in 20% and is lost again in 44% of the "
            "rest within two years",
            Claim("insulinoma-hormone",
                  "39 of 49 dogs (80%) had immediate resolution of hypoglycaemia and 10 (20%) "
                  "remained persistently hypoglycaemic; median survival 561 days overall and "
                  "746 days among those resolving; clinical hypoglycaemia almost always returns "
                  "through metastasis or regrowth.",
                  Provenance(Grade.MEASURED, source=_CLELAND + "+" + _BUISHAND,
                             note="the strongest canine evidence in this universe, and the only "
                             "route here graded on a measured therapeutic effect rather than on "
                             "absence of data")),
            sites_open=("persistent-postoperative-hypoglycaemia", "recurrence-through-metastasis")),
    ]
    return ClosureLedger(
        "canine insulinoma (pancreatic neuroendocrine tumour)",
        "partial pancreatectomy / nodulectomy with perioperative glucose support",
        tuple(closures),
    )
