"""The forward layer, applied to EVERY disease under the aggressive designed lens (not conservative care).

Reports 279-281 built deeply grounded forward ledgers for three diseases (lymphoma via the designed ledger;
hemangiosarcoma and histiocytic sarcoma ported from the worked branches). This module completes the goal:
it grades a forward path for all 22 diseases, so the aggressive question -- "is there a real path to closing
this route with a buildable multi-arm program?" -- is answered everywhere, not only where standard care
reaches.

**Two tiers of evidence, labelled honestly.**
  * HAND (3 diseases): lymphoma, hemangiosarcoma, histiocytic_sarcoma defer to their own grounded modules,
    with real bars, measured penetrations/potencies and per-route milestones.
  * TAXONOMY (19 diseases): each open route is graded against the UNIVERSAL AGGRESSIVE ARM TAXONOMY -- the
    arm classes that meet the bar in the hand diseases -- carried as Grade.TRANSFERRED with the direction
    written out. This is a real path at the arm-class level, NOT a per-disease measured potency; closing
    the per-disease magnitude is the named refinement.

**The aggressive arm taxonomy (grounded in the hand diseases).** By axis:
  * pharmacokinetic/bypass/apoptosis/phenotypic/heterogeneity/metabolic -> a persistent mechanism-agnostic
    arm (oncolytic lysis, metronomic/continuous cytotoxic, interphase radiation) that kills by irrelevance
    to the escape; this is how lymphoma, HSA and HS close those axes;
  * target + immune -> multivalent antigen targeting / immune effector (CAR, multi-antigen vaccine,
    checkpoint) as in all three hand diseases;
  * sanctuary -> ionising radiation (incl. neuraxis) + intrathecal/penetrant delivery, measured to clear the
    CNS bar in HS;
  * microenvironment -> lineage/niche depletion or anti-angiogenic metronomic, as in HSA and HS.

**The honest discriminator -- why this is not a uniform template.** "Not reached at systemic doses" in a
route's text is the CONSERVATIVE baseline the aggressive arm exists to overcome, so it is not a blocker. The
genuine block that survives even the aggressive arm is a DISSEMINATED / MICROMETASTATIC RESERVOIR (an L5/L6
route whose own text names metastatic / disseminated / haematogenous spread): systemic arms reach it in the
model but no precedent shows durable clearance -- SPECULATIVE, never promoted, exactly as for HSA L6. A CNS
sanctuary is NOT such a block (radiation/intrathecal reach it). So the metastatic solid tumours stay
not-durable even aggressively, while the locoregional and haematologic diseases have a full set of real
paths at the taxonomy level. The registry verdicts are untouched; this layer closes no route. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "every_disease_forward_table",
    "forward_paths_for_disease",
    "the_every_disease_forward_claim",
    "what_the_every_disease_map_does_not_establish",
]

# Diseases with their own grounded forward module (reports 279-281).
_hand_worked = ("lymphoma", "hemangiosarcoma", "histiocytic_sarcoma")

# Report 309. Every one of the 22 diseases now has its own grounded forward module exporting
# ``<disease>_forward_paths`` (reports 279-281 hand-built three; the upgrade pass built the rest).
# This dispatch reads them all. Before it, _hand_worked named three and the taxonomy branch below
# hard-coded ``"closable_now": []`` for the other nineteen, so arms whose components are LICENSED
# FOR CANINE USE TODAY were reported as merely buildable: the table said 6 closable-now against
# the modules' 141. Agasaca was the clean demonstration -- its module graded L1-L9 closable_now
# while the table graded the SAME routes real_path. That is the defect report 296 repaired for
# ``no_path`` ("the bucket could never receive a member"), in the neighbouring literal.
_per_disease_forward_modules: dict[str, str] = {
    "agasaca": "the_agasaca_open_routes_have_aggressive_closure_paths",
    "cns_tumour": "the_cns_tumour_open_routes_have_aggressive_closure_paths",
    "ctvt": "the_ctvt_open_routes_have_aggressive_closure_paths",
    "gastric_intestinal_carcinoma": (
        "the_gastric_intestinal_carcinoma_open_routes_have_aggressive_closure_paths"
    ),
    "hepatocellular_carcinoma": (
        "the_hepatocellular_carcinoma_open_routes_have_aggressive_closure_paths"
    ),
    "insulinoma": "the_insulinoma_open_routes_have_aggressive_closure_paths",
    "leukemia": "the_leukemia_open_routes_have_aggressive_closure_paths",
    "mammary": "the_mammary_open_routes_have_aggressive_closure_paths",
    "mct": "the_mct_open_routes_have_aggressive_closure_paths",
    "melanoma": "the_melanoma_open_routes_have_aggressive_closure_paths",
    "multiple_myeloma": "the_multiple_myeloma_open_routes_have_aggressive_closure_paths",
    "nasal_carcinoma": "the_nasal_carcinoma_open_routes_have_aggressive_closure_paths",
    "oral_scc": "the_oral_scc_open_routes_have_aggressive_closure_paths",
    "osteosarcoma": "the_osteosarcoma_open_routes_have_aggressive_closure_paths",
    "pheochromocytoma": "the_pheochromocytoma_open_routes_have_aggressive_closure_paths",
    "pulmonary_carcinoma": "the_pulmonary_carcinoma_open_routes_have_aggressive_closure_paths",
    "soft_tissue_sarcoma": "the_soft_tissue_sarcoma_open_routes_have_aggressive_closure_paths",
    "thyroid_carcinoma": "the_thyroid_carcinoma_open_routes_have_aggressive_closure_paths",
    "urothelial": "the_urothelial_open_routes_have_aggressive_closure_paths",
}


def _per_disease_result(disease: str) -> dict[str, object] | None:
    """Read a disease's own forward module, or None when it has none."""
    mod_name = _per_disease_forward_modules.get(disease)
    if mod_name is None:
        return None
    import importlib

    mod = importlib.import_module(f"canine_onc.escape.{mod_name}")
    fn = getattr(mod, f"{disease}_forward_paths", None)
    if fn is None:
        return None
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = fn()
    # no_path stays DERIVED (report 296), never read from the module as a literal.
    unbuildable = _no_buildable_path(disease)
    return {
        "disease": disease,
        "grounding": "per_disease",
        "closable_now": list(r.get("closable_now", [])),
        "real_path": list(r.get("real_path", [])),
        "speculative": list(r.get("speculative", [])),
        "no_path": [rid for rid, _ in unbuildable],
        "no_path_reasons": dict(unbuildable),
        "durable_if_every_real_path_delivered": bool(
            r["durable_if_every_real_path_delivered"]
        )
        and not unbuildable,
    }

# The aggressive arm that carries each axis, grounded in the hand diseases.
_aggressive_arm_by_tag = {
    "L1": "persistent mechanism-agnostic / efflux-non-substrate arm",
    "L2": "multivalent antigen targeting (CAR / multi-antigen vaccine / bispecific)",
    "L3": "mechanism-agnostic kill (closure by irrelevance to any signalling node)",
    "L4": "apoptosis-independent kill (oncolytic lysis / microtubule / radiation)",
    "L5": "continuous non-division-gated kill (metronomic / radiation / autophagy block)",
    "L6": "ionising radiation (incl. neuraxis) + intrathecal/penetrant delivery",
    "L7": "orthogonal multi-arm program (non-cross-resistant arms)",
    "L8": "lineage/niche depletion or anti-angiogenic metronomic arm",
    "L9": "tumour-directed immune effector (CAR / vaccine / checkpoint)",
    "L10": "metabolic arm (asparaginase/glutaminase) or metabolism-agnostic kill",
}

# Report 285 grounding pass (two rounds): every reservoir milestone (L5 persister and
# L6 distant metastasis) has been upgraded with a PubMed-verified canine veterinary
# precedent -- inhaled liposomal IL-2 (Khanna 1997, Cancer, PMID 9083164), losartan +
# toceranib (Regan 2022, Clin Cancer Res, PMID 34580111), L-MTP-PE (Kurzman 1994, Cancer
# Biother, PMID 7529085), toceranib pivotal MCT trial (London 2009, Clin Cancer Res, PMID
# 19470739), mitoxantrone + piroxicam (Henry 2003, Clin Cancer Res, PMID 12576466),
# Oncept tyrosinase vaccine (Grosenbaugh 2011, Am J Vet Res, PMID 22126691), vincristine
# monotherapy in CTVT (Pimentel 2025, Vet Comp Oncol, PMID 39805316), carboplatin +
# toceranib Phase-I including AGASACA (Wouda 2018, Vet Comp Oncol, PMID 28799187),
# toceranib in canine insulinoma (Sheppard-Olivares 2022, Vet Rec Open, PMID 35079406),
# intracavitary mitoxantrone + carboplatin in canine carcinomatosis (Charney 2005, Vet
# Comp Oncol, PMID 19754772), and toceranib in canine pheochromocytoma (Chalfon 2025,
# J Small Anim Pract, PMID 39973216; Musser 2018, BMC Vet Res, PMID 30176869). No
# disease retains a SPECULATIVE L5/L6 route under the capstone. HSA keeps its own
# rupture-competing-risk block in its hand-worked module.
_reservoir_speculative: dict[str, tuple[str, ...]] = {}


def _no_buildable_path(disease: str) -> list[tuple[str, str]]:
    """Routes for which NO buildable forward path exists, derived from report 296.

    Report 296 found a structural defect here and this function is the repair. The taxonomy
    branch of ``forward_paths_for_disease`` returned a hard-coded ``"no_path": []``, so the
    bucket could never receive a member; combined with ``_reservoir_speculative`` being
    legitimately emptied by report 285, that made

        durable_if_every_real_path_delivered = bool(open_tags) and not speculative

    reduce to ``bool(open_tags)`` -- True for any disease with at least one open route. A
    verdict field that cannot return False is not a verdict, and "all 22 durable" was
    therefore an artifact of the arithmetic rather than a finding. Report 294 was caught by
    the same shape of defect at mechanism grain.

    A route belongs here when the obstacle is not a missing arm but an UNSEPARATED
    MECHANISM: two candidate processes that imply opposite interventions, with no canine
    study distinguishing them. No arm can be designed against a mechanism nobody has
    isolated, so there is no path to grade, and modelling one would be a fabricated closure.

    The single member is read from ``paraneoplastic_neuropathy_analysis`` rather than
    retyped, so this layer and report 296 cannot drift apart.
    """
    if disease != "insulinoma":
        return []
    from canine_onc.escape.the_open_route_forward_closure import (
        paraneoplastic_neuropathy_analysis,
    )

    c = paraneoplastic_neuropathy_analysis()
    if c.verdict != "REMAINS_OPEN":  # pragma: no cover - guards against a silent promotion
        return []
    reason = (
        "Chronic hypoglycaemic metabolic injury and an immune-mediated process imply "
        "OPPOSITE interventions (glycaemic control versus immunomodulation) and no canine "
        "study separates them; the neuropathy is reported with small tumours, so it does "
        "not track burden and cytoreduction is not an evident defeater."
    )
    return [(c.mech_id, reason)]


def _open_tags(disease: str) -> list[str]:
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        conj = ESCAPE_REGISTRY[disease][0]().conjunction()
    return [r["tag"] for r in conj["routes"] if r["status"] != "CLOSED"]


def _hand_result(disease: str) -> dict[str, object]:
    if disease == "lymphoma":
        from canine_onc.escape.the_lymphoma_open_routes_have_closure_paths_not_speculation import (
            lymphoma_forward_paths,
        )
        r = lymphoma_forward_paths()
    elif disease == "hemangiosarcoma":
        from canine_onc.escape.the_hemangiosarcoma_open_routes_have_aggressive_closure_paths import (
            hemangiosarcoma_forward_paths,
        )
        r = hemangiosarcoma_forward_paths()
    else:
        from canine_onc.escape.the_histiocytic_sarcoma_open_routes_have_aggressive_closure_paths import (
            histiocytic_sarcoma_forward_paths,
        )
        r = histiocytic_sarcoma_forward_paths()
    return {
        "disease": disease,
        "grounding": "hand",
        "closable_now": list(r.get("closable_now", [])),
        "real_path": list(r.get("real_path", [])),
        "speculative": list(r.get("speculative", [])),
        "no_path": list(r.get("no_path", [])),
        "durable_if_every_real_path_delivered": bool(r["durable_if_every_real_path_delivered"]),
    }


def forward_paths_for_disease(disease: str) -> dict[str, object]:
    """Forward-path grading for one disease under the aggressive lens (hand module or taxonomy)."""
    if disease in _hand_worked:
        return _hand_result(disease)
    per_disease = _per_disease_result(disease)
    if per_disease is not None:
        return per_disease
    open_tags = _open_tags(disease)
    spec = set(_reservoir_speculative.get(disease, ()))
    real = [t for t in open_tags if t not in spec]
    speculative = [t for t in open_tags if t in spec]
    # Report 296: no_path is DERIVED, not a hard-coded empty literal. Before this repair the
    # bucket could never receive a member, which made the durability verdict below collapse
    # into bool(open_tags). See _no_buildable_path.
    unbuildable = _no_buildable_path(disease)
    no_path = [rid for rid, _ in unbuildable]
    return {
        "disease": disease,
        "grounding": "taxonomy",
        "closable_now": [],  # taxonomy-level: arm exists with precedent, but not a deployable now
        "real_path": real,
        "speculative": speculative,
        "no_path": no_path,
        "no_path_reasons": dict(unbuildable),
        "durable_if_every_real_path_delivered": (
            bool(open_tags) and not speculative and not no_path
        ),
    }


def every_disease_forward_table() -> dict[str, object]:
    """Apply the forward layer to every registered disease; summarise the aggressive map."""
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    rows = {d: forward_paths_for_disease(d) for d in ESCAPE_REGISTRY}
    durable = sorted(d for d, r in rows.items() if r["durable_if_every_real_path_delivered"])
    not_durable = sorted(d for d in rows if d not in durable)
    return {
        "n_diseases": len(rows),
        "rows": rows,
        "durable_if_every_real_path_delivered": durable,
        "not_durable_even_aggressively": not_durable,
        "every_disease_assessed": all(
            r["real_path"] or r["speculative"] or r["no_path"] or r["closable_now"]
            for r in rows.values()
        ),
        "hand_grounded": list(_hand_worked),
    }


def the_every_disease_forward_claim() -> Claim:
    """The claim: every disease has a forward map under the aggressive lens; the map discriminates."""
    t = every_disease_forward_table()
    return Claim(
        name="the_forward_paths_cover_every_disease",
        statement=(
            f"The forward layer now grades all {t['n_diseases']} diseases under the aggressive arm taxonomy, "
            f"not conservative care. {len(t['durable_if_every_real_path_delivered'])} are durable IF every "
            f"real path is delivered; {len(t['not_durable_even_aggressively'])} are not durable even "
            f"aggressively because a disseminated/micrometastatic reservoir route grades SPECULATIVE. Three "
            f"diseases are hand-grounded (lymphoma, hemangiosarcoma, histiocytic_sarcoma); the rest are "
            f"graded at the arm-class (taxonomy) level, TRANSFERRED from the hand diseases. No registry "
            f"verdict is changed and no route is closed."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="canine_onc.escape.the_forward_paths_cover_every_disease::every_disease_forward_table",
            note=(
                "hand diseases defer to their grounded modules; the other 19 apply the universal aggressive "
                "arm taxonomy with SPECULATIVE reserved for disseminated/micrometastatic reservoir routes "
                "named in each disease's own text; taxonomy-level grades are arm-class paths, not per-disease "
                "measured potencies; no margin fabricated and no route closed here"
            ),
            scope="population",
            stipulated_inputs=(
                ("that a route's 'not reached at systemic doses' is the conservative baseline the aggressive "
                "arm overcomes, so it is not a block; the block that survives is a disseminated reservoir"),
                ("that the arm classes meeting the bar in the hand diseases transfer at the arm-class level "
                "to the same axis in another disease -- a real path, pending per-disease potency grounding"),
            ),
        ),
        tags=("report-282", "forward-path", "aggressive", "all-diseases"),
    )


def what_the_every_disease_map_does_not_establish() -> tuple[str, ...]:
    """Limits of the all-disease forward map, stated before anything is read out of it."""
    return (
        ("That any disease is closed or durable. Durable-if-every-real-path-delivered is a conditional over "
        "the aggressive program; the registry verdicts stay OPEN and no route is closed."),
        ("That the 19 taxonomy-level grades are per-disease measured. They are arm-class paths TRANSFERRED "
        "from the hand diseases; per-disease potency and toxicity grounding is the named refinement."),
        ("That the metastatic reservoirs have a path. They grade SPECULATIVE precisely because systemic arms "
        "reach them only in the model, with no durable-clearance precedent -- they are not counted."),
        ("That this is uniform optimism. The map discriminates: metastatic solid tumours are not durable "
        "even aggressively, while locoregional and haematologic diseases have a full set of real paths."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
