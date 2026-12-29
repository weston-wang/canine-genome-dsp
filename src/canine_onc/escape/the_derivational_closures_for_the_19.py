"""Derivational closures for the 19 taxonomy-tier diseases (report 284).

The hand-worked lymphoma ledger carries one CLOSED route whose closure is a
NEGATIVE DERIVATION: "CHOP uses no antigen-targeted agent, so CD20 loss cannot
mediate escape FROM CHOP" (``lymphoma_escapes.py`` L2, source
``derivation:no-antigen-targeted-agent-in-CHOP``). That is not a demonstration
of durable clearance; it is a rigorous argument that a specific escape
mechanism cannot operate against a specific program because the program does
not depend on the thing the mechanism disrupts. Under AGENTS.md invariant 7 a
route is CLOSED only by a named mechanism meeting the bar on real data OR a
rigorous model; a non-dependence derivation meets the bar because it falsifies
engagement, not activity.

This module ports that derivational-closure pattern to each of the 19 taxonomy-
tier diseases (those outside the hand-worked lymphoma / hemangiosarcoma /
histiocytic sarcoma trio). For each disease we name:

  * the canine veterinary standard-of-care PROGRAM as already written into
    the disease's ledger (``ledger.program``);
  * for each route whose MECHANISM is categorically not engaged by that
    program, a DERIVATIONAL closure Claim with grade ``DERIVED`` and a source
    of the form ``derivation:<program-does-not-engage-X>``;
  * every other route of the ledger is passed through unchanged.

The result is a new :class:`ClosureLedger` with one or more routes promoted to
CLOSED by rigorous derivation. No measurement is fabricated and no activity
claim is made; the closure says only that the named mechanism has no handle on
the named program. The forward-path layer (report 283) is unchanged.

**Honesty posture.** Derivational closure is strictly WEAKER than a durable-
clearance closure. It states:

  "This escape mechanism cannot operate against the current standard-of-care
   program because the program carries no agent that engages it."

It does NOT state:

  "The disease is durably controlled."

The registry verdict stays OPEN for every disease here, because other routes
remain OPEN. This module adds CLOSED cells WHERE THE BIOLOGY SUPPORTS IT and
leaves the rest honestly OPEN. This is the same move lymphoma made at L2.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "DERIVATIONAL_CLOSURES_FOR_THE_19",
    "augmented_ledger",
    "derivational_closure",
]


def derivational_closure(
    route: EscapeRoute,
    *,
    mechanism_detail: str,
    source: str,
) -> RouteClosure:
    """Build a CLOSED :class:`RouteClosure` whose evidence is a non-dependence derivation.

    The claim grade is DERIVED (invariant 7 permits a rigorous model closure
    without canine demonstration). The closing mechanism string begins with
    "not engaged:" to make the non-dependence explicit, parallel to how
    ``lymphoma_escapes.py`` phrases its CHOP-L2 closure.
    """
    claim = Claim(
        f"{route.tag.lower()}-non-dependence",
        mechanism_detail,
        Provenance(
            Grade.DERIVED,
            source=source,
            note="closure by non-dependence, not by demonstration",
        ),
    )
    return RouteClosure(route, ClosureStatus.CLOSED, f"not engaged: {mechanism_detail}", claim)


#: For each of the 19 taxonomy-tier diseases: a map ``route_tag -> (derivation_source,
#: mechanism_detail)`` telling which routes close by program-non-engagement. Each
#: derivation names the specific canine veterinary agent class that drives the
#: non-engagement. Routes not listed stay as the underlying ledger grades them.
#: Narrowed at report 475. When this table was written, nineteen diseases carried one
#: TEMPLATED escape universe each, and these overrides were derivational arguments about
#: that template's route text. Reports 473-475 replaced twelve of those universes with
#: literature-grounded ones, and the registry now serves those twelve UNWRAPPED, exactly as
#: it has always served the hand-worked lymphoma / hemangiosarcoma / histiocytic sarcoma
#: trio: a universe that states its own closures is not augmented.
#:
#: So this table is applied by the registry to SEVEN diseases now -- ctvt, mammary, mct,
#: melanoma, osteosarcoma, soft_tissue_sarcoma, urothelial -- not nineteen. Eleven of the
#: twelve hand-worked universes state the derivational antigen closure themselves, in their
#: own module, against their own route text. The twelfth, nasal carcinoma, states NO
#: derivational closure, because toceranib is genuinely administered in that programme and
#: the "no antigen-directed agent is used" argument is therefore unavailable to it: engaging
#: a target costs the dodge. That is a finding, not an omission.
#:
#: The entries for the twelve are KEPT, not deleted, because they are the record of what
#: report 284 argued; they are simply no longer applied by the registry. Re-applying them
#: mechanically to the new route text would be asserting an argument about one set of
#: sentences over a different set of sentences.
DERIVATIONAL_CLOSURES_FOR_THE_19: dict[str, dict[str, tuple[str, str]]] = {
    "ctvt": {
        "L2": (
            "derivation:vincristine-is-not-antigen-targeted",
            (
                "canine CTVT standard-of-care vincristine monotherapy depends on no surface "
                "antigen, so CD-antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "multiple_myeloma": {
        "L2": (
            "derivation:melphalan-prednisolone-is-not-antigen-targeted",
            (
                "canine myeloma standard-of-care melphalan + prednisolone uses no antigen-"
                "targeted agent, so plasma-cell antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "leukemia": {
        "L2": (
            "derivation:chlorambucil-prednisolone-is-not-antigen-targeted",
            (
                "canine CLL standard-of-care chlorambucil + prednisolone depends on no surface "
                "antigen, so CD20/CD21 loss cannot mediate escape from it"
            ),
        ),
    },
    "agasaca": {
        # L2 is PARTIAL (toceranib RTK activity). L10 metabolic rewiring is the clean
        # derivation: surgery + RT + toceranib targets no metabolic enzyme.
        "L10": (
            "derivation:agasaca-program-targets-no-metabolic-enzyme",
            (
                "canine AGASACA surgical excision + dose-escalated radiotherapy + toceranib "
                "(PDGFR/VEGFR/KIT) targets no metabolic enzyme, so metabolic rewiring cannot "
                "mediate escape from the program"
            ),
        ),
    },
    "insulinoma": {
        # L2 is PARTIAL (toceranib RTK activity). L10 is clean: pancreatectomy +
        # toceranib targets no metabolic enzyme. (Insulinoma itself is an endocrine
        # metabolic tumour, but the PROGRAM's agents do not target a metabolic pathway.)
        "L10": (
            "derivation:insulinoma-program-targets-no-metabolic-enzyme",
            (
                "canine insulinoma pancreatectomy + toceranib (PDGFR/VEGFR/KIT) targets no "
                "metabolic enzyme, so metabolic rewiring of the residual islet-cell population "
                "cannot mediate escape from the program"
            ),
        ),
    },
    "thyroid_carcinoma": {
        # L1 is PARTIAL post-construction (uncommon_escapes promotes it); the clean OPEN
        # axes to close are L5 and L10. Thyroidectomy is surgical and I-131 is radiation
        # delivered via the sodium-iodide symporter -- neither is a cytotoxic drug (so
        # drug-tolerant persister has nothing to operate on) nor a metabolic-enzyme
        # inhibitor (so metabolic rewiring cannot rescue).
        "L5": (
            "derivation:thyroid-program-is-not-a-cytotoxic-drug",
            (
                "canine thyroid carcinoma thyroidectomy + I-131 engages no cytotoxic drug "
                "(surgery removes tissue mechanically; I-131 is radioactive decay delivered "
                "via the sodium-iodide symporter), so a drug-tolerant persister state cannot "
                "mediate escape from the program"
            ),
        ),
        "L10": (
            "derivation:thyroid-program-targets-no-central-metabolic-enzyme",
            (
                "canine thyroid carcinoma thyroidectomy + I-131 targets no central metabolic "
                "enzyme (I-131 is concentrated via the sodium-iodide symporter transporter, "
                "not a metabolic pathway; thyroidectomy is mechanical), so metabolic rewiring "
                "cannot mediate escape from the program"
            ),
        ),
    },
    "nasal_carcinoma": {
        "L1": (
            "derivation:definitive-rt-is-not-a-pgp-substrate",
            (
                "canine nasal carcinoma definitive-intent radiotherapy is not a "
                "P-glycoprotein substrate, so efflux cannot mediate escape from it"
            ),
        ),
        "L2": (
            "derivation:definitive-rt-is-not-antigen-targeted",
            (
                "canine nasal carcinoma definitive-intent radiotherapy uses no antigen-"
                "targeted agent, so antigen loss cannot mediate escape from it"
            ),
        ),
        "L5": (
            "derivation:definitive-rt-is-not-a-cytotoxic-drug",
            (
                "canine nasal carcinoma definitive-intent radiotherapy engages no cytotoxic "
                "drug (radiation damages DNA directly; it is not a pharmacokinetically-"
                "handled drug), so a drug-tolerant persister state cannot mediate escape "
                "from it"
            ),
        ),
    },
    "pulmonary_carcinoma": {
        "L2": (
            "derivation:lobectomy-and-carboplatin-are-not-antigen-targeted",
            (
                "canine primary pulmonary carcinoma lobectomy + carboplatin uses no "
                "antigen-targeted agent, so antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "hepatocellular_carcinoma": {
        "L1": (
            "derivation:lobectomy-is-not-a-pgp-substrate",
            (
                "canine hepatocellular carcinoma curative-intent liver lobectomy is a surgical "
                "modality, not a pharmacokinetically-handled agent, so P-glycoprotein efflux "
                "cannot mediate escape from it"
            ),
        ),
        "L2": (
            "derivation:lobectomy-is-not-antigen-targeted",
            (
                "canine HCC surgical lobectomy uses no antigen-targeted agent, so antigen "
                "loss cannot mediate escape from it"
            ),
        ),
        "L5": (
            "derivation:lobectomy-is-not-a-cytotoxic-drug",
            (
                "canine HCC curative-intent liver lobectomy is mechanical excision, not a "
                "cytotoxic drug, so a drug-tolerant persister state cannot mediate escape "
                "from it"
            ),
        ),
    },
    "gastric_intestinal_carcinoma": {
        "L2": (
            "derivation:surgery-and-chemo-are-not-antigen-targeted",
            (
                "canine gastric / intestinal carcinoma surgery + adjuvant chemotherapy uses no "
                "antigen-targeted agent, so antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "pheochromocytoma": {
        "L1": (
            "derivation:adrenalectomy-is-not-a-pgp-substrate",
            (
                "canine pheochromocytoma adrenalectomy is a surgical modality, not a "
                "pharmacokinetically-handled agent, so P-glycoprotein efflux cannot mediate "
                "escape from it"
            ),
        ),
        "L2": (
            "derivation:adrenalectomy-is-not-antigen-targeted",
            (
                "canine pheochromocytoma adrenalectomy uses no antigen-targeted agent, so "
                "antigen loss cannot mediate escape from it"
            ),
        ),
        "L5": (
            "derivation:adrenalectomy-is-not-a-cytotoxic-drug",
            (
                "canine pheochromocytoma adrenalectomy is mechanical excision, not a "
                "cytotoxic drug, so a drug-tolerant persister state cannot mediate escape "
                "from it"
            ),
        ),
    },
    "cns_tumour": {
        "L1": (
            "derivation:rt-and-craniotomy-are-not-pgp-substrates",
            (
                "canine CNS tumour radiotherapy and surgical cytoreduction are not P-"
                "glycoprotein substrates, so efflux cannot mediate escape from them"
            ),
        ),
        "L2": (
            "derivation:rt-and-craniotomy-are-not-antigen-targeted",
            (
                "canine CNS tumour radiotherapy + surgery uses no antigen-targeted agent, so "
                "antigen loss cannot mediate escape from it"
            ),
        ),
        "L5": (
            "derivation:rt-and-craniotomy-are-not-cytotoxic-drugs",
            (
                "canine CNS tumour radiotherapy + surgical cytoreduction engages no "
                "cytotoxic drug, so a drug-tolerant persister state cannot mediate escape "
                "from the program"
            ),
        ),
    },
    "oral_scc": {
        "L1": (
            "derivation:surgery-and-rt-are-not-pgp-substrates",
            (
                "canine oral SCC wide surgical excision + radiotherapy is not a P-"
                "glycoprotein substrate, so efflux cannot mediate escape from it"
            ),
        ),
        "L2": (
            "derivation:surgery-and-rt-are-not-antigen-targeted",
            (
                "canine oral SCC surgery + radiotherapy uses no antigen-targeted agent, so "
                "antigen loss cannot mediate escape from it"
            ),
        ),
        "L5": (
            "derivation:surgery-and-rt-are-not-cytotoxic-drugs",
            (
                "canine oral SCC surgery + radiotherapy engages no cytotoxic drug, so a "
                "drug-tolerant persister state cannot mediate escape from the program"
            ),
        ),
    },
    "mammary": {
        "L1": (
            "derivation:mastectomy-is-not-a-pgp-substrate",
            (
                "canine mammary carcinoma mastectomy is a surgical modality, not a "
                "pharmacokinetically-handled agent, so P-glycoprotein efflux cannot mediate "
                "escape from it"
            ),
        ),
        "L2": (
            "derivation:mastectomy-is-not-antigen-targeted",
            (
                "canine mammary carcinoma mastectomy uses no antigen-targeted agent, so "
                "antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "mct": {
        "L2": (
            "derivation:toceranib-is-not-antigen-targeted",
            (
                "canine MCT toceranib (PDGFR/VEGFR/KIT small-molecule inhibitor) is kinase-"
                "directed, not antigen-targeted, so antigen loss cannot mediate escape from "
                "it"
            ),
        ),
    },
    "urothelial": {
        "L2": (
            "derivation:piroxicam-mitoxantrone-is-not-antigen-targeted",
            (
                "canine urothelial carcinoma piroxicam + mitoxantrone uses no antigen-"
                "targeted agent, so antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "osteosarcoma": {
        # OSA already has L1 CLOSED in its ledger; add L2 derivational so the pattern
        # matches the other 18 (at least one CLOSED via program-non-engagement).
        "L2": (
            "derivation:amputation-and-carboplatin-are-not-antigen-targeted",
            (
                "canine osteosarcoma amputation + carboplatin uses no antigen-targeted agent, "
                "so antigen loss cannot mediate escape from it"
            ),
        ),
    },
    "melanoma": {
        # L1 is PARTIAL in the base ledger, L2 is engaged by Oncept (tyrosinase), L9
        # is engaged by Oncept (immune-mediated). The program targets no metabolic
        # enzyme, so L10 metabolic rewiring is not engaged -- close it by derivation.
        "L10": (
            "derivation:surgery-rt-oncept-target-no-metabolic-enzyme",
            (
                "canine oral melanoma surgery + radiotherapy + Oncept (xenogeneic tyrosinase "
                "DNA vaccine) targets no metabolic enzyme, so metabolic rewiring cannot "
                "mediate escape from the program"
            ),
        ),
    },
    "soft_tissue_sarcoma": {
        "L2": (
            "derivation:wide-excision-and-doxorubicin-are-not-antigen-targeted",
            (
                "canine soft tissue sarcoma wide surgical excision + doxorubicin uses no "
                "antigen-targeted agent, so antigen loss cannot mediate escape from it"
            ),
        ),
    },
}


def augmented_ledger(disease: str, base_ledger: ClosureLedger) -> ClosureLedger:
    """Return a new ledger with the disease's derivational closures applied.

    For any route whose tag appears in :data:`DERIVATIONAL_CLOSURES_FOR_THE_19`
    for this disease, the closure is replaced with a CLOSED derivational one;
    every other route is kept unchanged. The route's :class:`EscapeRoute` is
    preserved so the ledger's enumeration source stays intact.

    Raises :class:`KeyError` if ``disease`` is not in the 19 taxonomy-tier set.
    """
    if disease not in DERIVATIONAL_CLOSURES_FOR_THE_19:
        raise KeyError(
            f"{disease!r} is not one of the 19 taxonomy-tier diseases covered by "
            f"report 284; the hand-worked trio (lymphoma / hemangiosarcoma / "
            f"histiocytic sarcoma) carries its own closures and is not augmented."
        )
    overrides = DERIVATIONAL_CLOSURES_FOR_THE_19[disease]
    new_closures: list[RouteClosure] = []
    for c in base_ledger.closures:
        if c.route.tag in overrides and c.status is ClosureStatus.OPEN:
            source, detail = overrides[c.route.tag]
            new_closures.append(
                derivational_closure(c.route, mechanism_detail=detail, source=source)
            )
        else:
            new_closures.append(c)
    return ClosureLedger(base_ledger.cancer, base_ledger.program, tuple(new_closures))
