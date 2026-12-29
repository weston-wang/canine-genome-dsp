"""Closure of DRUG-DEPENDENT escape routes by irrelevance.

Two routes in the taxonomy are defined over the action of an administered drug: L1
(efflux lowers the intracellular exposure *of a substrate drug*) and L4 (the tumour
resists *drug-induced* apoptosis / is chemoresistant). Neither can mediate escape from
a program that administers no such drug. Both closures are handled here.

This module corrects a scoping error in ``construction_closure``. That module promotes
the drug-resistance routes (L1/L3/L7) of local-modality diseases from OPEN to PARTIAL,
with a uniform open site of "distant/micrometastatic disease outside the treated
field". For L3 and L7 that is right. For **L1 specifically it is too weak**, because it
conflates two different failures:

* the physical modality does not reach distant disease -- true, and that is the
  **metastatic-reservoir route (L6)**, which stays open on its own merits; and
* the efflux route remains partly open -- which does **not** follow.

Efflux is a mechanism that lowers the intracellular exposure *of a substrate drug*
(see the route's own mechanism text: "Efflux/MDR lowers intracellular exposure of
substrate drugs"). If a program administers **no P-glycoprotein substrate at all**,
then there is no exposure for P-gp to lower, anywhere -- in the treated field or
outside it. P-gp efflux therefore cannot mediate escape from that program, and the
route is CLOSED by irrelevance rather than PARTIAL.

This is the same non-circular irrelevance argument the platform already accepts for
CHOP L2 ("CHOP uses no antigen-targeted agent, so CD20 loss cannot mediate escape
from it"), applied to the efflux axis. It is graded ``Grade.DERIVED``: a rigorous
argument over the program's actual composition, not a canine measurement, and not a
claim that the program is curative.

**What a closed L1 does and does not mean.** It means the efflux route cannot be this
program's failure mechanism. It does *not* mean the program works: these diseases
remain OPEN on L5 (persister), L6 (distant reservoir), L7, L9 and elsewhere, and the
conjunction stays OPEN. A closed route is not a closed program.

Scope discipline (AGENTS.md invariants 1, 7)
--------------------------------------------
* **Explicit allow-list only.** Every entry names the program and why no substrate is
  present. Nothing is inferred from a disease's category.
* **Ambiguous programs are excluded**, deliberately: "surgical resection (+/- adjuvant
  chemotherapy)" (gastric/intestinal) and "lomustine (CCNU)-based chemotherapy"
  (histiocytic sarcoma) do not pin down the agents; "cytotoxic induction" for acute
  leukaemia conventionally includes vincristine; and the NSAID-adjunct programs
  (nasal + firocoxib, oral SCC + piroxicam) are left alone because an NSAID with real
  single-agent activity cannot be dismissed as a non-contributor without data on its
  transport.
* **Multiple myeloma is excluded on purpose.** Its program is melphalan +
  prednisolone + optional cyclophosphamide, none of which is a documented
  non-substrate, so its L1 stays OPEN. This is the case that shows the rule is being
  applied on composition rather than convenience.

  *Qualification on the prednisolone half of that reasoning.* Glucocorticoids are
  generally described as P-glycoprotein substrates, but the canine evidence does not
  support leaning on that here: in the GL-40 canine lymphoid model, P-gp
  overexpression conferred resistance to doxorubicin and vincristine **but not to
  prednisolone** (PMID:24975508). The exclusion therefore rests on melphalan and
  cyclophosphamide, for which no non-substrate citation exists, rather than on
  prednisolone. The verdict is unchanged; the stated reason is narrowed to what the
  canine data actually carries.
* **Only L1.** L3 and L7 are NOT closable this way and keep their construction PARTIAL:
  a bypass pathway or a resistant subclone can defeat a physical modality's *reach*
  in a way that a drug-transport mechanism cannot.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, RouteClosure

__all__ = ["close_efflux_by_irrelevance", "efflux_irrelevance_applies"]

# Cited basis that the platinum agents are not P-glycoprotein substrates. Yamagishi
# 2013 classifies cisplatin and carboplatin as "ionizable NON-Pgp substrates", in
# explicit contrast to doxorubicin, daunorubicin and vinblastine; the paper's design
# turns on that distinction.
_PLATINUM_NON_SUBSTRATE = "PMID:24062304"  # doi:10.1074/jbc.M113.514091

# (cancer_key) -> why this program administers no P-gp substrate.
_NO_SUBSTRATE_PROGRAM: dict[str, str] = {
    "cns_tumour": (
        "the program is definitive-intent fractionated or intensity-modulated radiotherapy "
        "with corticosteroid support (report 475) and administers no cytotoxic drug at all. "
        "Glucocorticoids ARE P-glycoprotein substrates -- which is why multiple myeloma is "
        "excluded below -- but here the corticosteroid is given for peritumoural oedema and "
        "carries no anti-tumour effect, so there is still no substrate whose ANTI-TUMOUR "
        "exposure efflux could lower. Lowering a dexamethasone level does not restore a "
        "tumour; in myeloma, prednisolone is part of the cytoreductive effect itself"
    ),
    "hepatocellular_carcinoma": (
        "the program is hepatic lobectomy where resectable and bland transcatheter arterial "
        "embolisation where it is not (report 475); neither arm administers a cytotoxic drug, "
        "and an embolic agent is not a transport substrate"
    ),
    "mammary": (
        "the program is mastectomy +/- ovariohysterectomy; chemotherapy is explicitly not "
        "part of it (benefit unproven), so no substrate drug is given"
    ),
    "agasaca": (
        "the program is excision of the primary with iliosacral lymphadenectomy plus adjuvant "
        "or stereotactic radiotherapy to metastatic nodes (report 475): no drug of any class "
        "is administered, so there is no substrate to efflux"
    ),
    "insulinoma": (
        "the program is partial pancreatectomy / nodulectomy with perioperative glucose "
        "support (report 475): the supportive agents control hypoglycaemia and carry no "
        "anti-tumour effect, so no substrate drug carries the effect efflux could lower"
    ),
    "oral_scc": (
        "the program is wide excision where resectable and definitive/stereotactic "
        "radiotherapy or electrochemotherapy with bleomycin where not (report 474). "
        "Bleomycin is a hydrophilic glycopeptide and not a P-glycoprotein substrate, and "
        "electroporation delivers it through transient membrane pores rather than by "
        "transport at all -- which is the stronger form of the same argument"
    ),
    "thyroid_carcinoma": (
        "the program is thyroidectomy where resectable and palliative or definitive "
        "radiotherapy where not (report 475): no drug is administered, so no substrate exists"
    ),
    "gastric_intestinal_carcinoma": (
        "the program is surgical resection where resectable, with no canine-validated medical "
        "protocol established (report 474): no drug is administered, so no substrate exists. "
        "Added at report 475 when the re-enumerated program made the premise true"
    ),
    "soft_tissue_sarcoma": (
        "the program is wide surgical excision +/- adjuvant radiotherapy and administers no "
        "cytotoxic drug"
    ),
    "pheochromocytoma": (
        "the program is unilateral adrenalectomy, with stereotactic body radiotherapy where "
        "surgery is declined or the tumour is non-resectable (report 475): no drug of any "
        "class carries the anti-tumour effect, so there is no substrate to efflux. Two canine "
        "cohorts measured peri-operative phenoxybenzamine to give no survival benefit, and it "
        "is an alpha-adrenergic blocker rather than an antineoplastic in any case"
    ),
    "osteosarcoma": (
        "the only systemic arm is carboplatin, which is not a P-glycoprotein substrate "
        f"({_PLATINUM_NON_SUBSTRATE.split(':')[1]}); the local arm is amputation, which is "
        "not a transport substrate either, so no arm of the program can be effluxed"
    ),
}


def efflux_irrelevance_applies(cancer_key: str) -> bool:
    """Whether this cancer's program administers no P-glycoprotein substrate."""
    return cancer_key in _NO_SUBSTRATE_PROGRAM


def _claim(cancer_key: str) -> Claim:
    why = _NO_SUBSTRATE_PROGRAM[cancer_key]
    source = "derivation:no-p-gp-substrate-in-program"
    if cancer_key == "osteosarcoma":
        source = f"{source}+{_PLATINUM_NON_SUBSTRATE}"
    return Claim(
        f"{cancer_key}-l1-irrelevance",
        f"P-glycoprotein efflux cannot mediate escape from this program: {why}. Efflux "
        f"lowers the intracellular exposure of a substrate drug; with no substrate "
        f"administered there is no exposure to lower, inside or outside the treated field, "
        f"so the route is closed by irrelevance rather than partially neutralised.",
        Provenance(
            Grade.DERIVED,
            source=source,
            note="non-circular irrelevance argument over the program's actual composition "
                 "(the same form already accepted for CHOP L2); NOT a claim that the program "
                 "is curative -- distant disease remains open on L6 and the conjunction stays "
                 "OPEN. See reports/026.",
        ),
    )


def close_efflux_by_irrelevance(cancer_key: str, led: ClosureLedger) -> ClosureLedger:
    """Return ``led`` with L1 CLOSED where the program administers no P-gp substrate.

    A cancer absent from the allow-list is returned unchanged. An L1 already CLOSED is
    left alone. Only L1 is touched; L3 and L7 keep whatever status they carry.
    """
    if cancer_key not in _NO_SUBSTRATE_PROGRAM:
        return led
    out: list[RouteClosure] = []
    for rc in led.closures:
        if rc.route.tag == "L1" and rc.status is not ClosureStatus.CLOSED:
            out.append(
                RouteClosure(
                    rc.route,
                    ClosureStatus.CLOSED,
                    "not engaged: this program administers no P-glycoprotein substrate, so "
                    "efflux has no drug exposure to lower and cannot mediate escape from it",
                    _claim(cancer_key),
                )
            )
        else:
            out.append(rc)
    return ClosureLedger(led.cancer, led.program, tuple(out))


# ---------------------------------------------------------------------------
# L4 (apoptosis resistance) by irrelevance -- PURELY SURGICAL programs only.
#
# The route is defined over DRUG-induced apoptosis ("The tumour resists drug-induced
# apoptosis"; for mammary, "Chemoresistance in malignant disease"). Surgical excision
# removes tissue mechanically: a cell's apoptotic competence has no bearing on whether
# it is cut out. So where a program administers no cytotoxic drug AND no radiotherapy,
# apoptosis resistance cannot mediate escape from it.
#
# RADIOTHERAPY IS DISQUALIFYING, and this is the critical exclusion: apoptosis
# resistance also confers radioresistance (the reason construction_closure refuses to
# touch L4 at all). Any program with an RT arm therefore keeps its L4 open. Residual or
# distant disease after surgery escapes ANATOMICALLY, not apoptotically -- that is the
# L6/L8 territory, which stays open on its own merits.
# ---------------------------------------------------------------------------
_PURELY_SURGICAL_PROGRAM: dict[str, str] = {
    "hepatocellular_carcinoma": (
        "hepatic lobectomy where resectable, bland transcatheter arterial embolisation where "
        "not: no cytotoxic drug, no radiotherapy. The embolisation arm kills by ISCHAEMIA, "
        "which needs no intact apoptotic route either, so the premise holds a fortiori"
    ),
    "gastric_intestinal_carcinoma": (
        "surgical resection where resectable, with no canine-validated medical protocol "
        "established: no cytotoxic drug, no radiotherapy. Added at report 475"
    ),
    "insulinoma": (
        "partial pancreatectomy / nodulectomy with perioperative glucose support: no "
        "cytotoxic drug, no radiotherapy. The supportive agents act on blood glucose and "
        "induce no apoptosis. Added at report 475"
    ),
    "mammary": (
        "mastectomy +/- ovariohysterectomy, with chemotherapy explicitly not part of the "
        "program (benefit unproven): the route's own mechanism is chemoresistance, and no "
        "chemotherapy is given"
    ),
}


def apoptosis_irrelevance_applies(cancer_key: str) -> bool:
    """Whether this program is purely surgical (no cytotoxic drug and no radiotherapy)."""
    return cancer_key in _PURELY_SURGICAL_PROGRAM


def _apoptosis_claim(cancer_key: str) -> Claim:
    why = _PURELY_SURGICAL_PROGRAM[cancer_key]
    return Claim(
        f"{cancer_key}-l4-irrelevance",
        f"Resistance to drug-induced apoptosis cannot mediate escape from this program: "
        f"{why}. Surgical excision removes tissue mechanically, so a cell's apoptotic "
        f"competence has no bearing on whether it is resected; with no apoptosis-inducing "
        f"agent and no radiotherapy administered, the route has nothing to act on. Disease "
        f"left behind or already distant escapes anatomically, not apoptotically, and those "
        f"routes (L6/L8) remain open.",
        Provenance(
            Grade.DERIVED,
            source="derivation:no-apoptosis-inducing-agent-in-program",
            note="non-circular irrelevance argument over the program's actual composition; "
                 "radiotherapy is disqualifying because apoptosis resistance also confers "
                 "radioresistance, so RT-containing programs are excluded. NOT a claim that "
                 "the program is curative. See reports/026.",
        ),
    )


def close_apoptosis_by_irrelevance(cancer_key: str, led: ClosureLedger) -> ClosureLedger:
    """Return ``led`` with L4 CLOSED where the program is purely surgical.

    A cancer absent from the allow-list is returned unchanged, as is an L4 that is
    already CLOSED. Only L4 is touched.
    """
    if cancer_key not in _PURELY_SURGICAL_PROGRAM:
        return led
    out: list[RouteClosure] = []
    for rc in led.closures:
        if rc.route.tag == "L4" and rc.status is not ClosureStatus.CLOSED:
            out.append(
                RouteClosure(
                    rc.route,
                    ClosureStatus.CLOSED,
                    "not engaged: this program administers no apoptosis-inducing agent and no "
                    "radiotherapy, and surgical excision does not depend on apoptotic competence",
                    _apoptosis_claim(cancer_key),
                )
            )
        else:
            out.append(rc)
    return ClosureLedger(led.cancer, led.program, tuple(out))
