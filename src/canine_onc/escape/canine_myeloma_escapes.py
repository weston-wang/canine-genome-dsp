"""Canine multiple myeloma: a hand-built escape universe, replacing the shared template.

Report 473. Replaces the ten-axis template that twelve cancers shared verbatim
(report 472) with routes enumerated from the canine myeloma literature.

It carries **twelve** routes on **eleven** axes, because canine myeloma has a class of
escape the tumour-escape taxonomy does not contain: the tumour's *product* kills the
patient independently of the tumour's burden. A dog can be in biochemical response and
die of hyperviscosity. Two routes sit on that new ``paraneoplastic`` axis -- hyperviscosity
and renal failure -- and both are grounded in canine data. Adding an axis is the same move
report 471 made for procedural mortality: a completeness claim is only as wide as the
taxonomy it names, and this taxonomy was too narrow for this disease.

Grounded facts (canine-measured, cited by PMID)
-----------------------------------------------
* **Outcome is good, and that matters for the bar.** Fernandez & Chon 2018, J Vet Intern
  Med, PMID 29566439: 38 dogs on pulse-dose or daily melphalan, **overall median survival
  930 days**, both regimens similarly effective and tolerated. **Renal disease and the
  neutrophil-to-lymphocyte ratio were negative prognostic factors; hypercalcaemia and
  osteolytic lesions were not.** The two things that look like myeloma on a radiograph did
  not predict outcome, and a kidney did.
* **Dose intensity buys response.** Teddy et al. 2023, Vet Comp Oncol, PMID 37277928: 17
  dogs on a cyclical 10-day melphalan protocol, complete response 10 of 17 (59%), partial 3
  (18%), overall response 76%, **median overall survival 512 days**. The authors attribute
  the lower response rate against other protocols to **lower dosing intensity**, with fewer
  adverse events -- a measured exposure-response trade in this disease. Retinal detachment
  was associated with overall survival on multivariate analysis.
* **Refractory disease escapes a whole drug class, measured in one dog through it.** Jang
  et al. 2025, Animals, PMID 40867733: a West Highland White Terrier with relapsed
  refractory myeloma taken through melphalan, vincristine, doxorubicin, dexamethasone,
  radiotherapy, verdinexor, **bortezomib, carfilzomib and ixazomib**, toceranib and
  sorafenib. Verdinexor gave the longest stable remission; bortezomib with dexamethasone
  controlled hyperglobulinaemia at doses at or above 1.45 mg/m2 until cumulative
  haematologic and gastrointestinal toxicity limited it; **second-line proteasome
  inhibitors and the tyrosine kinase inhibitors showed limited efficacy**. The dog died of
  **persistent hyperglobulinaemia and hyperviscosity syndrome**, and the authors record
  that the **absence of plasmapheresis contributed to the fatal outcome**.
* **Extramedullary disease is the same clone.** Fukumoto et al. 2012, J Vet Med Sci, PMID
  21873808: anaplastic myeloma with extensive cutaneous involvement; PCR and sequencing of
  rearranged immunoglobulin and T-cell receptor genes showed the skin and marrow cells
  **share a common original precursor**. Survival 175 days. Independently, Boostrom et al.
  2017, J Vet Intern Med, PMID 28514049: 21 dogs with cutaneous plasmacytosis, melphalan
  and prednisone overall response 73.7%, median progression-free interval 153 days, median
  survival 542 days.

What is honestly OPEN and uncited
---------------------------------
No canine myeloma measurement of apoptotic threshold, immune evasion or metabolic
dependency was found; those routes are named for this disease and left OPEN with **no
evidence attached**.

Limitations
-----------
The refractory-disease anchor is a **single case report** taken through nine agents: it
establishes that canine myeloma escapes the proteasome-inhibitor class and that
hyperviscosity kills, never at what rate. Cutaneous plasmacytosis (PMID 28514049) is a
related but distinct syndrome, explicitly excluding dogs suspected of myeloma, and is used
here only for the extramedullary-compartment route it shares. The 930-day and 512-day
medians are survival under treatment, not growth rates, and do not set the growth bar.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import (
    ClosureLedger,
    ClosureStatus,
    EscapeRoute,
    RouteClosure,
)

__all__ = ["ESCAPE_UNIVERSE_MYELOMA", "canine_myeloma_ledger"]

_FERNANDEZ = "PMID:29566439"
_TEDDY = "PMID:37277928"
_JANG = "PMID:40867733"
_FUKUMOTO = "PMID:21873808"
_BOOSTROM = "PMID:28514049"

#: Twelve routes on eleven axes. The eleventh axis, ``paraneoplastic``, carries the two
#: routes by which the paraprotein kills the patient without the clone growing.
ESCAPE_UNIVERSE_MYELOMA: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1",
        "Dose intensity traded against toxicity",
        "A better-tolerated melphalan schedule gave a lower response rate, which the "
        "authors attribute to lower dosing intensity: exposure and response are coupled in "
        "this disease, and the coupling is measured in dogs.",
        "pharmacokinetic",
        _TEDDY,
    ),
    EscapeRoute(
        "L2",
        "Plasma-cell antigen escape",
        "Loss or absence of a plasma-cell surface antigen that an antigen-directed agent "
        "would depend on. No such agent is in the canine standard programme.",
        "target",
        _FERNANDEZ,
    ),
    EscapeRoute(
        "L3",
        "Proteasome-inhibitor class cross-resistance",
        "After response to bortezomib, the second-line proteasome inhibitors carfilzomib "
        "and ixazomib showed limited efficacy in the same dog, as did two tyrosine kinase "
        "inhibitors: escape is from the drug class, not from one agent.",
        "bypass",
        _JANG,
    ),
    EscapeRoute(
        "L4",
        "Plasma-cell apoptotic threshold",
        "Malignant plasma cells survive the apoptotic signal alkylating agents and "
        "corticosteroids depend on. No canine myeloma measurement of this threshold exists.",
        "apoptosis",
        "no canine datum",
    ),
    EscapeRoute(
        "L5",
        "Relapse after biochemical complete response",
        "Response is measured by serum globulin, and dogs achieving complete response by "
        "that measure still relapse into refractory disease that no subsequent agent "
        "controls durably.",
        "phenotypic",
        _JANG,
    ),
    EscapeRoute(
        "L6",
        "Extramedullary compartment carrying the marrow clone",
        "Cutaneous and other extramedullary deposits carry cells sharing a common original "
        "precursor with the marrow plasmacytosis, established by immunoglobulin and T-cell "
        "receptor gene rearrangement; a marrow-directed programme does not define the "
        "disease's extent.",
        "sanctuary",
        _FUKUMOTO + "+" + _BOOSTROM,
    ),
    EscapeRoute(
        "L7",
        "Anaplastic transformation of the plasma-cell clone",
        "The clone transforms to anaplastic morphology while remaining the same clone by "
        "rearrangement analysis, with survival of 175 days in the reported dog.",
        "heterogeneity",
        _FUKUMOTO,
    ),
    EscapeRoute(
        "L8",
        "Marrow niche and osteolysis",
        "Plasma cells remodel the marrow microenvironment and drive osteolytic lesions. "
        "Notably, osteolytic lesions and hypercalcaemia were **not** prognostic in 38 dogs, "
        "so the visible bone disease is not what determines outcome.",
        "microenvironment",
        _FERNANDEZ,
    ),
    EscapeRoute(
        "L9",
        "Immune evasion by malignant plasma cells",
        "No tumour-directed immune effector is engaged by melphalan and prednisolone. No "
        "canine myeloma measurement of plasma-cell immune evasion exists.",
        "immune",
        "no canine datum",
    ),
    EscapeRoute(
        "L10",
        "Metabolic dependency escape",
        "No metabolic dependency of canine myeloma cells is targeted by this programme, and "
        "none is measured in dogs.",
        "metabolic",
        "no canine datum",
    ),
    EscapeRoute(
        "L11",
        "Hyperviscosity from the paraprotein",
        "The secreted paraprotein raises serum viscosity and kills independently of tumour "
        "burden: a dog whose hyperglobulinaemia was controlled for a time by bortezomib "
        "still died of hyperviscosity syndrome, and the absence of plasmapheresis "
        "contributed. Retinal detachment, a hyperviscosity sign, was associated with "
        "survival on multivariate analysis in a separate cohort. Killing the clone is not "
        "the same as saving the patient.",
        "paraneoplastic",
        _JANG + "+" + _TEDDY,
    ),
    EscapeRoute(
        "L12",
        "Renal failure as an independent killer",
        "Renal disease was a negative prognostic factor in 38 dogs on melphalan, while the "
        "classic myeloma findings of hypercalcaemia and osteolysis were not. The kidney "
        "fails on a path the anti-tumour programme does not address.",
        "paraneoplastic",
        _FERNANDEZ,
    ),
)
_U = {route.tag: route for route in ESCAPE_UNIVERSE_MYELOMA}


def canine_myeloma_ledger() -> ClosureLedger:
    """Escape closure of canine multiple myeloma under its standard programme. OPEN."""
    closures = [
        RouteClosure(
            _U["L1"],
            ClosureStatus.PARTIAL,
            "melphalan at full daily or pulse dosing reaches a 930-day median survival; the "
            "exposure-response coupling itself is not closed",
            Claim(
                "myeloma-dose-response",
                "Pulse-dose and daily melphalan were similarly effective, overall median "
                "survival 930 days (38 dogs); a lower-intensity 10-day cyclical schedule "
                "gave response 76% and median survival 512 days (17 dogs), which the "
                "authors attribute to lower dosing intensity.",
                Provenance(
                    Grade.MEASURED,
                    source=_FERNANDEZ + "+" + _TEDDY,
                    note="two canine retrospective cohorts; the comparison across them is "
                    "not a randomised one",
                ),
            ),
            sites_open=("toxicity-limited-intensity", "no-randomised-canine-comparison"),
        ),
        # Derivational, carried over from report 284 and restated against the named route.
        RouteClosure(
            _U["L2"],
            ClosureStatus.CLOSED,
            "not engaged: melphalan and prednisolone use no antigen-targeted agent, so "
            "plasma-cell antigen loss cannot mediate escape from this programme",
            Claim(
                "myeloma-no-antigen-engaged",
                "The canine standard programme administers no antigen-directed agent, so "
                "antigen loss has nothing to act on.",
                Provenance(
                    Grade.DERIVED,
                    source=_FERNANDEZ,
                    note="derivational closure: closed by what the programme does not use. "
                    "It reopens the moment an anti-CD38 or anti-BCMA arm is added, and no "
                    "such agent is canine-validated.",
                ),
            ),
        ),
        RouteClosure(
            _U["L3"],
            ClosureStatus.OPEN,
            "none (the class fails together)",
            Claim(
                "myeloma-class-resistance",
                "Bortezomib with dexamethasone controlled hyperglobulinaemia at >=1.45 "
                "mg/m2 until cumulative toxicity limited it; carfilzomib, ixazomib, "
                "toceranib and sorafenib then showed limited efficacy in the same dog.",
                Provenance(
                    Grade.MEASURED,
                    source=_JANG,
                    note="single canine case taken through nine agents; establishes class "
                    "cross-resistance occurs, not its frequency",
                ),
            ),
            sites_open=("second-line-proteasome-inhibition", "TKI-salvage"),
        ),
        RouteClosure(_U["L4"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L5"],
            ClosureStatus.OPEN,
            "none (relapse occurs from biochemical complete response)",
            Claim(
                "myeloma-relapse",
                "Relapsed refractory disease progressed through nine agents after initial "
                "therapeutic response.",
                Provenance(
                    Grade.MEASURED,
                    source=_JANG,
                    note="single canine case; response was tracked by serum globulin",
                ),
            ),
            sites_open=("refractory-clone", "durability-ceiling"),
        ),
        RouteClosure(
            _U["L6"],
            ClosureStatus.OPEN,
            "none (no compartment-directed arm; alkylators reach extramedullary deposits "
            "only as systemic exposure allows)",
            Claim(
                "myeloma-extramedullary",
                "Skin and marrow neoplastic cells shared a common original precursor by "
                "immunoglobulin and TCR rearrangement analysis; separately, 21 dogs with "
                "cutaneous plasma-cell disease reached 73.7% response and 542-day median "
                "survival on alkylators.",
                Provenance(
                    Grade.MEASURED,
                    source=_FUKUMOTO + "+" + _BOOSTROM,
                    note="one case report plus a related-syndrome series that explicitly "
                    "excluded myeloma; the shared-clone finding is the load-bearing part",
                ),
            ),
            sites_open=("cutaneous-deposits", "other-extramedullary-sites"),
        ),
        RouteClosure(
            _U["L7"],
            ClosureStatus.OPEN,
            "none (the programme does not prevent transformation)",
            Claim(
                "myeloma-anaplastic",
                "Anaplastic myeloma with extensive cutaneous involvement, treated with "
                "UW-Madison or melphalan/prednisone, survived 175 days.",
                Provenance(
                    Grade.MEASURED,
                    source=_FUKUMOTO,
                    note="single canine case; 175 days against a 930-day cohort median",
                ),
            ),
            sites_open=("anaplastic-transformation",),
        ),
        RouteClosure(
            _U["L8"],
            ClosureStatus.OPEN,
            "none (no bone-directed or niche-directed arm in the standard programme)",
            Claim(
                "myeloma-bone-not-prognostic",
                "Osteolytic lesions and hypercalcaemia were NOT prognostic factors in 38 "
                "dogs treated with melphalan.",
                Provenance(
                    Grade.MEASURED,
                    source=_FERNANDEZ,
                    note="a measured negative: the microenvironment route is real but the "
                    "bone disease it produces does not predict outcome, so closing the "
                    "lesions would not be the same as closing the route",
                ),
            ),
            sites_open=("marrow-niche-support", "osteoclast-activation"),
        ),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no canine datum)", None),
        RouteClosure(
            _U["L11"],
            ClosureStatus.PARTIAL,
            "melphalan lowers the paraprotein in responders (response is measured by serum "
            "globulin), but refractory hyperglobulinaemia kills and plasmapheresis is not "
            "available in the reported canine setting",
            Claim(
                "myeloma-hyperviscosity",
                "A dog whose hyperglobulinaemia responded to bortezomib still died of "
                "persistent hyperglobulinaemia and hyperviscosity syndrome, the authors "
                "recording that the absence of plasmapheresis contributed; retinal "
                "detachment was associated with overall survival in a separate 17-dog "
                "cohort.",
                Provenance(
                    Grade.MEASURED,
                    source=_JANG + "+" + _TEDDY,
                    note="the tumour's product, not its mass, is the proximate cause of "
                    "death; this route is invisible to a taxonomy of tumour escape",
                ),
            ),
            sites_open=("refractory-hyperglobulinaemia", "no-canine-plasmapheresis"),
        ),
        RouteClosure(
            _U["L12"],
            ClosureStatus.OPEN,
            "none (no renal-directed arm; the programme treats the clone)",
            Claim(
                "myeloma-renal",
                "Renal disease was a negative prognostic factor for overall survival in 38 "
                "dogs treated with melphalan, as was the neutrophil-to-lymphocyte ratio.",
                Provenance(
                    Grade.MEASURED,
                    source=_FERNANDEZ,
                    note="canine retrospective cohort; prognostic association, not a "
                    "demonstrated causal path from paraprotein to renal failure in dogs",
                ),
            ),
            sites_open=("renal-function-at-presentation",),
        ),
    ]
    return ClosureLedger(
        "canine multiple myeloma / plasma cell tumour",
        "melphalan + prednisolone (pulse or daily dosing; +/- cyclophosphamide)",
        tuple(closures),
    )
