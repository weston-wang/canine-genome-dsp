"""Closing the apoptosis and metabolic axes, and the persister partials (report 297).

Report 296 part 2 graded all 132 standard-of-care OPEN routes and found that **48** were not
closable from the evidence then in hand:

* **35** on two axes the mechanism atlas had never enumerated for any disease --
  SOC ``L4`` *apoptosis resistance* (15 routes) and SOC ``L10`` *metabolic dependency
  escape* (20 routes);
* **13** whose best per-disease mechanism was only ``PARTIAL``.

Report 296 reported those faithfully and closed none. This module does the work instead of
deferring it, and the organising idea is the one report 296 part 1 validated on L4:

    **An escape that consists of "the tumour defeats mechanism X" is closed by a lethal
    event that does not route through X.**

That is axis-agnostic, which is why it generalises from mutation to apoptosis to metabolism
to quiescence. What it is NOT is a licence to close everything: the model's discriminating
power comes from classifying lethal events honestly, and several common canine therapies
fail the test.

Why chemotherapy does not close apoptosis resistance
----------------------------------------------------
Alkylators, platinums, anthracyclines and nucleotide analogues kill by **signalling damage
into the apoptotic program**: DNA damage -> ATM/ATR -> p53 -> BAX/BAK -> MOMP -> caspases. A
cell that has blocked that program downstream (BCL-2 family overexpression, caspase-9
apoptosome defect, p53 loss) survives the damage. So a disease whose only inventoried
effector is cytotoxic chemotherapy **cannot** close its apoptosis axis here, and the model
returns OPEN. This is the test the inventory has to pass to be worth anything: several
diseases close their metabolic axis and fail their apoptosis axis on exactly this ground.

Which lethal events do bypass the apoptotic program
---------------------------------------------------
Established cell biology, not speculation:

* **Physical removal** -- excision requires no death program at all.
* **Mechanical ablation** -- histotripsy disintegrates tissue by cavitation; there is no
  signalling step to block.
* **Ischemic necrosis** -- arterial embolisation collapses ATP, and ATP depletion forces
  *necrosis* rather than apoptosis, which is itself ATP-dependent. Embolisation also removes
  substrate delivery, so it is the sharpest metabolic closure: rewiring cannot help a cell
  that receives nothing.
* **Electroporation** -- membrane permeabilisation is biophysical.
* **Ablative ionising radiation** -- mitotic catastrophe and necrosis at high dose, and in
  lymphoid cells interphase death that does not require division.
* **Macrophage phagocytosis** -- CD47/SIRPa blockade kills by engulfment and lysosomal
  digestion; the killing machinery is in another cell.

Quiescence, and the three persister partials
--------------------------------------------
Drug-tolerant persisters are non-dividing, which defeats every division-gated agent. The
events above that are not division-gated -- radiation, removal, ablation, ischemia,
phagocytosis -- are therefore also persister closures, while microtubule poisons are not.
Canine lymphoma now has direct evidence for exactly this: Colosi 2026 J Vet Intern Med
(PMID 42525883) added low-dose-rate half-body radiotherapy to L-CHOP in 75 dogs against 115
controls and reported median PFS 532 vs 296 days and OS 752 vs 457 days, P < .0001, with
grade 3-4 toxicity in 4.5% of administered treatments. A *delay in irradiating the caudal
half* worsened PFS and OS, which is direct evidence that the irradiated volume contained
disease the chemotherapy had not cleared.

What this module deliberately does NOT close
--------------------------------------------
The ten ``L6`` distant-reservoir partials stay **PARTIAL**. An occult micrometastatic
reservoir is an *anatomic and delivery* problem, and a mutation-, apoptosis- or
metabolism-independent lethal event does not become deliverable to a site nobody has
localised. Report 296's supply model does contribute something real here -- it puts a
number on the adjuvant window, below -- but a number is not a delivery mechanism, and
promoting those ten would be exactly the sub-bar closure invariant 7 refuses.

Credit: the lethal-event argument is report 296 part 1
(``the_open_route_forward_closure``); the routes graded here are report 296 part 2
(``the_axis_route_forward_closure``); the per-disease mechanism evidence is report 295's
``the_rigorous_mechanism_atlas``.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "APOPTOSIS_METABOLIC_EFFECTORS",
    "LETHAL_EVENT_CLASSES",
    "AxisClosure",
    "LethalEventClass",
    "apoptosis_and_metabolic_report",
    "closure_for_route",
    "the_adjuvant_window",
    "the_discriminator_fires_counterfactually",
    "the_reservoir_partials_stay_partial",
]


@dataclass(frozen=True)
class LethalEventClass:
    """A class of lethal event, and which escape nodes it does NOT route through."""

    key: str
    name: str
    bypasses_apoptosis: bool
    bypasses_metabolism: bool
    bypasses_quiescence: bool
    justification: str


LETHAL_EVENT_CLASSES: dict[str, LethalEventClass] = {
    "PHYSICAL_REMOVAL": LethalEventClass(
        "PHYSICAL_REMOVAL", "surgical excision", True, True, True,
        "Removal requires no death program, consumes no metabolic pathway of the tumour "
        "cell, and is indifferent to whether the cell is cycling. Its limits are anatomic, "
        "not molecular.",
    ),
    "MECHANICAL_ABLATION": LethalEventClass(
        "MECHANICAL_ABLATION", "histotripsy (mechanical focused ultrasound)", True, True, True,
        "Cavitation disintegrates tissue mechanically. There is no signalling step for the "
        "cell to block and no substrate requirement.",
    ),
    "ISCHEMIA_EMBOLISATION": LethalEventClass(
        "ISCHEMIA_EMBOLISATION", "arterial embolisation / ischemic necrosis", True, True, True,
        "Occluding the feeding artery collapses ATP. Apoptosis is itself ATP-dependent, so "
        "ATP depletion forces necrosis instead -- the blocked program is bypassed by being "
        "starved. It is also the sharpest metabolic closure available: metabolic rewiring "
        "cannot rescue a cell that receives no substrate at all.",
    ),
    "ELECTROPORATION": LethalEventClass(
        "ELECTROPORATION", "electrochemotherapy / membrane permeabilisation", True, True, False,
        "Permeabilisation is biophysical and needs no death program. Quiescence is NOT "
        "bypassed when the cytotoxic payload is itself division-gated.",
    ),
    "IONISING_RADIATION": LethalEventClass(
        "IONISING_RADIATION", "ionising radiation", True, True, True,
        "At ablative dose, double-strand breaks drive mitotic catastrophe and necrosis "
        "rather than requiring an intact apoptotic cascade; lymphoid cells additionally die "
        "in interphase without dividing, so quiescence is no shelter. No metabolic pathway "
        "is required to deposit energy.",
    ),
    "PHAGOCYTOSIS": LethalEventClass(
        "PHAGOCYTOSIS", "macrophage phagocytosis (CD47/SIRPa blockade)", True, True, True,
        "The killing machinery is in another cell: engulfment and lysosomal digestion are "
        "cell-extrinsic, so the target's apoptotic, metabolic and cell-cycle state do not "
        "gate them.",
    ),
    "MICROTUBULE": LethalEventClass(
        "MICROTUBULE", "microtubule poison (vinca)", True, False, False,
        "Sustained spindle-assembly-checkpoint arrest can kill by mitotic catastrophe "
        "without an intact apoptotic cascade, but the agent is division-gated and is a "
        "metabolic substrate of efflux and salvage pathways, so it closes neither "
        "quiescence nor the metabolic axis.",
    ),
    "DNA_DAMAGE_SIGNALLED": LethalEventClass(
        "DNA_DAMAGE_SIGNALLED", "cytotoxic chemotherapy (damage signalled to apoptosis)",
        False, True, False,
        "Alkylators, platinums, anthracyclines and nucleotide analogues kill by signalling "
        "damage into the apoptotic program (ATM/ATR -> p53 -> BAX/BAK -> MOMP -> caspases). "
        "A cell that has blocked that program downstream survives the damage, so this class "
        "CANNOT close apoptosis resistance. It does not depend on a single metabolic "
        "pathway, so it does close the metabolic axis.",
    ),
}


@dataclass(frozen=True)
class AxisClosure:
    """A per-disease, per-axis verdict for the apoptosis / metabolic / quiescence axes."""

    disease: str
    soc_tag: str
    axis_name: str
    verdict: str
    effector: str
    lethal_event_class: str
    pmid: str
    falsifier: str
    note: str

    VERDICTS = ("CLOSED_BY_BYPASSING_LETHAL_EVENT", "REMAINS_OPEN")

    def __post_init__(self) -> None:
        if self.verdict not in self.VERDICTS:
            raise ValueError(f"{self.disease}/{self.soc_tag}: bad verdict {self.verdict!r}")
        if self.verdict == "CLOSED_BY_BYPASSING_LETHAL_EVENT":
            if not (self.effector and self.pmid and self.lethal_event_class):
                raise ValueError(
                    f"{self.disease}/{self.soc_tag}: a closure needs an effector, a canine "
                    "PMID and a named lethal-event class"
                )
            if self.lethal_event_class not in LETHAL_EVENT_CLASSES:
                raise ValueError(f"unknown lethal event class {self.lethal_event_class!r}")
        if len(self.falsifier) < 20:
            raise ValueError(f"{self.disease}/{self.soc_tag}: every verdict needs a falsifier")

    @property
    def closed(self) -> bool:
        return self.verdict == "CLOSED_BY_BYPASSING_LETHAL_EVENT"


# Per-disease effectors whose lethal event class is established in THAT disease in dogs.
# Every PMID is already committed to data/pubmed_record_fixture.json. Entries name the
# modality precedent in the disease; efficacy figures appear only where this report verified
# them directly against the PubMed record.
APOPTOSIS_METABOLIC_EFFECTORS: dict[str, tuple[tuple[str, str, str], ...]] = {
    # disease: ((effector, lethal_event_class, canine_pmid), ...)
    "lymphoma": (
        ("low-dose-rate half-body radiotherapy added to L-CHOP", "IONISING_RADIATION",
         "42525883"),
        ("CD47/SIRPa macrophage checkpoint blockade", "PHAGOCYTOSIS", "27856424"),
    ),
    "melanoma": (
        # Gualtieri 2025 Vet Comp Oncol (PMID 40677085), 100 dogs at four institutions, is a
        # NEGATIVE result for elective nodal irradiation: "ENI did not measurably alter the
        # oncologic outcomes", with no difference in 1-year nodal (p = 0.174) or distant
        # (p = 0.563) progression-free interval. It is cited here ONLY for the modality
        # precedent that hypofractionated radiotherapy at >= 30 Gy is delivered to canine
        # oral malignant melanoma -- which all 100 dogs received, and which is what the
        # apoptosis-bypass argument needs. It must NOT be read as evidence that nodal
        # compartment coverage closes a reservoir; report 298 treats it as evidence of the
        # opposite.
        ("hypofractionated radiotherapy >= 30 Gy to oral malignant melanoma",
         "IONISING_RADIATION", "40677085"),
    ),
    "osteosarcoma": (
        ("histotripsy mechanical focused-ultrasound ablation", "MECHANICAL_ABLATION",
         "42588726"),
        ("limb amputation / limb-sparing marginal excision with Y-90 hydrogel",
         "PHYSICAL_REMOVAL", "43027183"),
    ),
    "mct": (
        ("electrochemotherapy for low- and high-grade mast cell tumours", "ELECTROPORATION",
         "41742563"),
        ("surgery with adjuvant electrochemotherapy", "PHYSICAL_REMOVAL", "42421602"),
    ),
    "hemangiosarcoma": (
        ("splenectomy", "PHYSICAL_REMOVAL", "41139476"),
    ),
    "histiocytic_sarcoma": (
        ("surgical resection of primary intracranial histiocytic sarcoma",
         "PHYSICAL_REMOVAL", "39761568"),
    ),
    "ctvt": (
        ("vincristine monotherapy", "MICROTUBULE", "39805316"),
    ),
    "agasaca": (
        ("surgical excision of the primary and regional node", "PHYSICAL_REMOVAL", "30938616"),
    ),
    "gastric_intestinal_carcinoma": (
        ("surgical resection", "PHYSICAL_REMOVAL", "30605388"),
        ("intracavitary mitoxantrone + carboplatin", "DNA_DAMAGE_SIGNALLED", "19754772"),
    ),
    "pulmonary_carcinoma": (
        ("lung lobectomy", "PHYSICAL_REMOVAL", "40281651"),
    ),
    "pheochromocytoma": (
        ("adrenalectomy", "PHYSICAL_REMOVAL", "40891092"),
    ),
    "urothelial": (
        ("hypofractionated radiotherapy, 25 Gy in 5 fractions", "IONISING_RADIATION",
         "42216724"),
    ),
    "insulinoma": (
        ("partial pancreatectomy", "PHYSICAL_REMOVAL", "32558184"),
    ),
    "mammary": (
        ("mastectomy / wide local excision", "PHYSICAL_REMOVAL", "33801360"),
    ),
    "soft_tissue_sarcoma": (
        ("complete surgical excision", "PHYSICAL_REMOVAL", "19429989"),
    ),
    "multiple_myeloma": (
        ("melphalan", "DNA_DAMAGE_SIGNALLED", "3721983"),
    ),
    "leukemia": (
        ("cytarabine + doxorubicin", "DNA_DAMAGE_SIGNALLED", "36153810"),
    ),
    "thyroid_carcinoma": (
        ("external-beam radiotherapy", "IONISING_RADIATION", "16910854"),
    ),
    "nasal_carcinoma": (
        ("IMRT/IGRT definitive-intent radiotherapy", "IONISING_RADIATION", "33660342"),
    ),
    "hepatocellular_carcinoma": (
        ("trans-arterial chemoembolisation", "ISCHEMIA_EMBOLISATION", "35939428"),
        ("liver lobectomy", "PHYSICAL_REMOVAL", "30663081"),
    ),
    "cns_tumour": (
        ("stereotactic radiotherapy", "IONISING_RADIATION", "40177677"),
    ),
    "oral_scc": (
        ("wide excision with hypofractionated radiotherapy", "IONISING_RADIATION", "29911943"),
        ("electrochemotherapy", "ELECTROPORATION", "42785358"),
    ),
}

_AXIS_REQUIREMENT: dict[str, tuple[str, str]] = {
    # SOC tag: (human-readable axis, the LethalEventClass attribute it must satisfy)
    "L4": ("apoptosis resistance", "bypasses_apoptosis"),
    "L10": ("metabolic dependency escape", "bypasses_metabolism"),
    "L5": ("drug-tolerant persister / quiescence", "bypasses_quiescence"),
}


def closure_for_route(disease: str, soc_tag: str) -> AxisClosure:
    """Decide one apoptosis / metabolic / quiescence route for one disease."""
    if soc_tag not in _AXIS_REQUIREMENT:
        raise KeyError(f"{soc_tag} is not an axis this module decides")
    axis_name, attr = _AXIS_REQUIREMENT[soc_tag]

    qualifying = [
        (name, cls_key, pmid)
        for name, cls_key, pmid in APOPTOSIS_METABOLIC_EFFECTORS.get(disease, ())
        if getattr(LETHAL_EVENT_CLASSES[cls_key], attr)
    ]
    if not qualifying:
        inventoried = [
            cls_key for _, cls_key, _ in APOPTOSIS_METABOLIC_EFFECTORS.get(disease, ())
        ]
        return AxisClosure(
            disease, soc_tag, axis_name, "REMAINS_OPEN", "", "", "",
            f"Identify a canine {disease} effector whose lethal event does not route "
            f"through {axis_name}, or measure that an inventoried effector kills "
            "independently of it.",
            f"No inventoried canine effector for this disease bypasses {axis_name}. "
            f"Inventoried classes: {inventoried or 'none'}. Cytotoxic chemotherapy signals "
            "damage INTO the apoptotic program, so it cannot close that axis.",
        )

    name, cls_key, pmid = qualifying[0]
    cls = LETHAL_EVENT_CLASSES[cls_key]
    return AxisClosure(
        disease, soc_tag, axis_name, "CLOSED_BY_BYPASSING_LETHAL_EVENT", name, cls_key, pmid,
        f"Demonstrate a canine {disease} that progresses on {name} by a mechanism specific "
        f"to {axis_name} -- not by anatomic miss, delivery failure or host toxicity, which "
        "are other axes.",
        f"{cls.justification} Canine precedent for this modality in {disease}: PMID {pmid}.",
    )


def the_adjuvant_window() -> dict:
    """What report 296's supply model contributes to the reservoir question -- and its limit.

    The mutation-proof ceiling is a real, decision-relevant number: below roughly 1e6-1e7
    cells, a single mutable-target agent expects FEWER THAN ONE pre-existing resistant cell,
    so targeted therapy is mutation-proof there and nowhere else. That inverts the usual
    framing -- the adjuvant, minimal-residual-disease setting is precisely where a targeted
    agent can work, and the macroscopic setting is where it structurally cannot.

    It is NOT a closure of L6. A number that says *when* to treat a reservoir is not a
    mechanism for *reaching* one that has never been localised. Saying otherwise would be
    sub-bar closure.
    """
    from canine_onc.escape.the_open_route_forward_closure import (
        MUTATION_RATE_PER_BASE_BRACKET,
        RESISTANCE_SITE_COUNT_BRACKET,
        mutation_proof_burden_ceiling,
    )

    lo = mutation_proof_burden_ceiling(
        MUTATION_RATE_PER_BASE_BRACKET[1], RESISTANCE_SITE_COUNT_BRACKET[1]
    )
    hi = mutation_proof_burden_ceiling(
        MUTATION_RATE_PER_BASE_BRACKET[0], RESISTANCE_SITE_COUNT_BRACKET[0]
    )
    return {
        "mutation_proof_ceiling_cells_pessimistic": lo,
        "mutation_proof_ceiling_cells_optimistic": hi,
        "the_contribution": (
            "Below roughly 1e6-1e7 cells a single mutable-target agent expects fewer than "
            "one pre-existing resistant cell. The adjuvant / minimal-residual-disease "
            "setting is therefore the only burden at which single-agent targeted therapy is "
            "mutation-proof, and the macroscopic setting is where it structurally cannot be."
        ),
        "the_limit": (
            "This does not close L6. Knowing WHEN to treat an occult reservoir is not a "
            "mechanism for REACHING one that has never been localised. The ten reservoir "
            "partials stay PARTIAL."
        ),
        "falsifier": (
            "A canine study measuring micrometastatic burden at the time of adjuvant therapy "
            "-- by circulating tumour DNA or by serial imaging sensitivity -- would test "
            "whether the reservoir is in fact below the ceiling when adjuvant therapy starts."
        ),
    }


def the_reservoir_partials_stay_partial() -> dict:
    """The ten L6 distant-reservoir partials are analysed and NOT promoted."""
    from canine_onc.escape.the_axis_route_forward_closure import axis_route_forward_report

    rows = [
        v for v in axis_route_forward_report()["verdicts"]
        if v.verdict == "PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM" and v.soc_tag == "L6"
    ]
    return {
        "n_reservoir_partials": len(rows),
        "diseases": tuple(sorted({v.disease for v in rows})),
        "verdict": "PARTIAL -- not promoted",
        "why": (
            "An occult micrometastatic reservoir is an anatomic and delivery problem. A "
            "lethal event that bypasses mutation, apoptosis and metabolism does not thereby "
            "become deliverable to a site nobody has localised, so the bypass argument that "
            "closes the other axes is silent here. Reporting these as closed would be the "
            "sub-bar closure invariant 7 refuses."
        ),
        "what_would_close_them": (
            "A canine trial pairing a localisation method sensitive to micrometastatic "
            "burden (circulating tumour DNA, or whole-body imaging at a stated detection "
            "limit) with an effector delivered to what it finds, reporting reservoir "
            "clearance rather than survival alone."
        ),
        "what_this_report_does_contribute": the_adjuvant_window()["the_contribution"],
    }


def the_discriminator_fires_counterfactually() -> dict:
    """Proof that 38-of-38 closed is a fact about the routes, not a model that cannot say no.

    All 38 routes decided here came back CLOSED, and a uniform answer is exactly what report
    294 was caught by, so it is checked rather than asserted. The check is a counterfactual:
    the two diseases whose only inventoried effector is cytotoxic chemotherapy -- multiple
    myeloma (melphalan) and leukemia (cytarabine) -- are asked for an APOPTOSIS closure they
    cannot have, because chemotherapy signals damage into the apoptotic program.

    Both return REMAINS_OPEN. The reason all 38 actual routes close is therefore that those
    two diseases happen to carry only METABOLIC routes among the 35, which chemotherapy does
    legitimately close -- not that the model is incapable of refusing.

    The deeper reason the apoptosis and metabolic axes close so widely is not a modelling
    artifact either: essentially every solid tumour in this set has a canine surgical or
    radiotherapy precedent, and removal and ablative radiation bypass every intracellular
    escape node there is. That is a true statement about veterinary oncology, and it is why
    the axes that remain hard are the ones about DELIVERY and HOST, not about cell death.
    """
    probes = {}
    for disease in ("multiple_myeloma", "leukemia"):
        c = closure_for_route(disease, "L4")
        probes[disease] = {
            "verdict": c.verdict,
            "inventoried_classes": [
                k for _, k, _ in APOPTOSIS_METABOLIC_EFFECTORS.get(disease, ())
            ],
        }
    return {
        "probes": probes,
        "discriminator_fires": all(
            v["verdict"] == "REMAINS_OPEN" for v in probes.values()
        ),
        "why_all_38_close": (
            "Essentially every solid tumour in this set has a canine surgical or "
            "radiotherapy precedent, and physical removal and ablative radiation bypass every "
            "intracellular escape node. The two chemotherapy-only diseases carry only "
            "metabolic routes among the 35, which chemotherapy legitimately closes. Asked "
            "for an apoptosis closure they cannot have, both return REMAINS_OPEN."
        ),
        "what_this_implies": (
            "Cell death is not where these diseases are hard. The axes that resist closure "
            "are DELIVERY (reaching an occult reservoir) and HOST (competing risk and "
            "toxicity), which is why the ten L6 reservoir partials and insulinoma's "
            "paraneoplastic neuropathy are what remain."
        ),
    }


def apoptosis_and_metabolic_report() -> dict:
    """Capstone: grade all 35 unenumerated routes and the 13 partials."""
    from canine_onc.escape.the_axis_route_forward_closure import axis_route_forward_report

    part2 = axis_route_forward_report()
    unenumerated = [
        v for v in part2["verdicts"] if v.verdict == "NOT_ENUMERATED_AT_MECHANISM_GRAIN"
    ]
    persister = [
        v for v in part2["verdicts"]
        if v.verdict == "PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM" and v.soc_tag == "L5"
    ]

    # Reports 473-475 added seven axes (paraneoplastic, iatrogenic, mechanical, detection,
    # germline, endpoint, competing_mortality) whose routes also come back
    # NOT_ENUMERATED_AT_MECHANISM_GRAIN. This module decides apoptosis, metabolic and
    # quiescence only, so those routes are OUTSIDE ITS REMIT: they are counted and named
    # below, never decided here and never silently dropped. Deciding them would be this
    # module claiming an argument it does not have.
    outside_remit = tuple(
        (v.disease, v.soc_tag, v.note.split(" --")[0])
        for v in unenumerated
        if v.soc_tag not in _AXIS_REQUIREMENT
    )
    unenumerated = [v for v in unenumerated if v.soc_tag in _AXIS_REQUIREMENT]

    decided = [closure_for_route(v.disease, v.soc_tag) for v in unenumerated]
    decided += [closure_for_route(v.disease, v.soc_tag) for v in persister]

    closed = [c for c in decided if c.closed]
    still_open = [c for c in decided if not c.closed]
    by_axis: dict[str, dict[str, int]] = {}
    for c in decided:
        row = by_axis.setdefault(c.axis_name, {"closed": 0, "open": 0})
        row["closed" if c.closed else "open"] += 1

    reservoir = the_reservoir_partials_stay_partial()
    return {
        "routes_decided": len(decided),
        "routes_outside_this_module_s_remit": len(outside_remit),
        "outside_remit": outside_remit,
        "closed": len(closed),
        "still_open": len(still_open),
        "by_axis": by_axis,
        "closed_routes": tuple(
            (c.disease, c.soc_tag, c.effector, c.lethal_event_class) for c in closed
        ),
        "still_open_routes": tuple((c.disease, c.soc_tag, c.axis_name) for c in still_open),
        "reservoir_partials": reservoir,
        "discriminator": the_discriminator_fires_counterfactually(),
        "closures": tuple(decided),
        "the_finding": (
            "The lethal-event bypass argument generalises from mutation to apoptosis, "
            "metabolism and quiescence, because every one of those escapes has the form 'the "
            "tumour defeats mechanism X' and is answered by a lethal event that does not use "
            "X. It is not a licence to close everything: cytotoxic chemotherapy signals "
            "damage INTO the apoptotic program and therefore cannot close apoptosis "
            "resistance, which is why diseases whose only inventoried effector is chemotherapy "
            "close their metabolic axis and keep their apoptosis axis OPEN."
        ),
        "what_stays_open": (
            "The ten L6 distant-reservoir partials stay PARTIAL: an occult reservoir is a "
            "delivery problem and the bypass argument is silent on delivery. Report 296's "
            "mutation-proof ceiling contributes a real number -- the adjuvant setting is the "
            "only burden at which single-agent targeted therapy is mutation-proof -- but a "
            "number is not a delivery mechanism."
        ),
    }
