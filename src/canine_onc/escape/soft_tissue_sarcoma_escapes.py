"""Canine soft-tissue sarcoma (STS): escape universe, graded honestly.

STS is, like mammary carcinoma, predominantly a surgical-local-control disease,
and is included to complete the common-cancer tier. The grounded consensus
(ACVIM/Vet Surg literature) is: wide/complete surgical excision -- with adjuvant
radiotherapy for incomplete margins or high-grade tumours -- achieves durable
LOCAL control, and low-/intermediate-grade STS has a LOW metastatic rate
(roughly 10-20%), so for that subset most dogs are effectively cured by local
therapy. The escape universe concerns what local therapy does NOT close: the
metastatic route for high-grade (grade III) tumours, where metastatic rate rises
steeply (~40-50%) and no systemic program reliably closes it.

The verdict is OPEN (the distant-metastatic route for high-grade disease is not
closed), but -- as a milder analogue of the CTVT positive control -- local
control is a genuine, consensus-grounded PARTIAL, which is why STS reads less
hopeless than the aggressive systemic cancers. No route is graded on fabricated
data; all closures cite consensus, not invented measurements.

Latest-research check (2024-2026, PubMed-verified): the recent canine STS
literature is dominated by LOCAL-control reports, reinforcing that STS is a
local-control disease and that the high-grade distant-metastatic route (L8) has no
new closure. The local route (L6) gains its first CONTROLLED canine evidence for an
adjuvant that beats surgery alone: in 43 dogs with incompletely excised low/
intermediate-grade cutaneous/subcutaneous STS, adjuvant bleomycin electrochemotherapy
(ECT) after surgery cut local recurrence from 68.2% (surgery alone, n=22) to 33.3%
(surgery+ECT, n=21) and prolonged time-to-recurrence (median not reached vs 534 d,
p=0.044), well tolerated (Ramos et al. 2026, Vet Comp Oncol, PMID 42421602). This
UPGRADES the L6 local adjunct from anecdotal to MEASURED for the incomplete-margin
subset -- but it strengthens the existing PARTIAL rather than closing L6: a third of
dogs still recur, and distant metastasis is untouched. Other local adjuncts remain
case-level: interstitial yttrium-90 phosphate hydrogel (IsoPet) after marginal
excision -- a single case whose authors state efficacy cannot be established without
a comparator (Isai et al. 2026, Animals, PMID 43027183); and intraoperative ECT for
an infiltrative vesical rhabdomyosarcoma -- a single case with recurrence at 183 d
(Holliday et al. 2026, Top Companion Anim Med, PMID 43020466). None closes distant
metastasis (L8), which stays OPEN.

The adjuvant-systemic route (L4) gains a MEASURED NEGATIVE: in a 115-dog
multi-institutional retrospective of splenic stromal sarcomas, adjuvant
chemotherapy after splenectomy -- whether doxorubicin-based OR low-dose
metronomic -- did NOT improve survival (median 8.4 mo overall); only mitotic
count (>=9/10 hpf, HR 2.27) and metastasis at diagnosis (HR 2.19) were
prognostic (Morey et al. 2026, Aust Vet J, PMID 41139476). This upgrades the L4
annotation from "adjuvant chemo unproven" (absence of evidence) to a measured
negative (evidence of absence), consistent with the chemoresistant biology; the
route stays OPEN on that negative, not on a gap.
"""

from __future__ import annotations

from canine_onc.escape.construction_closure import promote_by_construction
from canine_onc.escape.efflux_irrelevance import close_efflux_by_irrelevance
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "STS_PROGRAM", "soft_tissue_sarcoma_ledger"]

STS_PROGRAM = "wide surgical excision +/- adjuvant radiotherapy (local-control standard)"

_ACVIM = "consensus:ACVIM-STS/VetSurg"
_ECT = "PMID:42421602"  # Ramos 2026, Vet Comp Oncol -- controlled: surgery+adjuvant ECT vs surgery alone

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux", "Efflux limits any cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "Driver-target escape", "Heterogeneous mesenchymal drivers; no actionable canine target.",
                "target", _ACVIM),
    EscapeRoute("L3", "Parallel survival-pathway bypass", "Redundant survival signalling.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance", "STS is relatively chemoresistant; adjuvant chemo benefit unproven.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy", "Dormant cells at the surgical bed or distant.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Local tumour bed / stromal-angiogenic microenvironment",
                "Residual disease and the angiogenic stroma at the surgical bed drive local "
                "recurrence; wide excision +/- radiotherapy controls this local microenvironment.",
                "microenvironment", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity / grade progression",
                "Grade III tumours harbour aggressive subclones.", "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Distant metastasis (high-grade)",
                "Grade III STS metastasises (lung); local therapy does not close this.",
                "sanctuary", _ACVIM),
    EscapeRoute("L9", "Immune evasion", "No tumour-directed immune effector engaged.", "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape", "No metabolic dependency targeted.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def soft_tissue_sarcoma_ledger() -> ClosureLedger:
    """Escape closure of canine soft-tissue sarcoma. OPEN; local control is a grounded PARTIAL."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no effective systemic cytotoxic standard)", None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN, "none (no actionable canine driver target)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (bypass signalling not targeted)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none (STS chemoresistant; adjuvant chemo MEASURED not to help -- 115-dog splenic "
                     "stromal sarcoma study: neither doxorubicin nor metronomic improved survival, "
                     "PMID 41139476)", None),
        RouteClosure(_U["L5"], ClosureStatus.OPEN, "none (dormant cells unaddressed)", None),
        # Local tumour bed: PARTIAL -- wide excision +/- RT (consensus), and for the hard
        # incomplete-margin subset adjuvant ECT now beats surgery alone in a CONTROLLED cohort.
        RouteClosure(_U["L6"], ClosureStatus.PARTIAL,
                     "wide excision +/- adjuvant radiotherapy controls the tumour bed; for incompletely "
                     "excised STS, adjuvant electrochemotherapy measurably beats surgery alone",
                     Claim("sts-local-control",
                           "Wide/complete surgical excision, with adjuvant radiotherapy for incomplete "
                           "margins, achieves durable control of the local tumour bed in canine STS "
                           "(consensus); low-/intermediate-grade STS has a low metastatic rate, so this "
                           "subset is often cured by local therapy alone. For the harder incompletely "
                           "excised subset a controlled cohort now gives MEASURED benefit over the "
                           "surgery-alone standard: adjuvant bleomycin electrochemotherapy cut local "
                           "recurrence from 68.2% to 33.3% and prolonged time-to-recurrence (median not "
                           "reached vs 534 d, p=0.044) in 43 dogs with low/intermediate-grade STS "
                           "(PMID " + _ECT.split(':')[1] + "). Local control is improved, not made "
                           "absolute (a third still recur), and distant metastasis is untouched.",
                           Provenance(Grade.MEASURED, source=_ECT,
                                      note="controlled cohort (n=22 surgery vs n=21 surgery+ECT); measured "
                                      "local-control benefit over the surgical standard for incomplete "
                                      "margins; does not address high-grade distant metastasis")),
                     sites_open=("high-grade-grade-III-distant-metastasis",
                                 "one-third-still-recur-after-adjuvant-ECT")),
        RouteClosure(_U["L7"], ClosureStatus.OPEN, "none (aggressive grade-III subclones unaddressed)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (grade-III distant metastasis is not closed by local therapy; the 2024-2026 "
                     "literature adds only local-control case reports, PMID 43027183/43020466)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no tumour-directed immune effector engaged)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no metabolic dependency targeted)", None),
    ]
    return close_efflux_by_irrelevance(
        "soft_tissue_sarcoma",
        promote_by_construction(
        "soft_tissue_sarcoma",
        ClosureLedger("canine soft-tissue sarcoma", STS_PROGRAM, tuple(c)),
        ),
    )
