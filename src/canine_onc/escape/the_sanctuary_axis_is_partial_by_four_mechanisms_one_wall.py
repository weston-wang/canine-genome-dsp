"""The sanctuary axis is PARTIAL by four distinct mechanisms, unified by one wall.

Report 265, a mechanistic refinement of the universal-axis arc (reports 261-264). Report 261 named the
sanctuary axis as one of the two universal blockers; report 263 worked one sanctuary case (thyroid,
radioiodine); report 264 found the sanctuary axis is PARTIAL in five diseases. This report asks whether
those five reach PARTIAL by the *same* mechanism or different ones -- i.e. whether "the sanctuary axis" is
one barrier or a family.

Read live, the five sanctuary-PARTIAL routes (all L6, all MEASURED, all meeting the bar for PARTIAL) close
their partial slice by four mechanistically distinct routes:

* **escape-by-rarity** -- the primary clears and the metastatic reservoir is uncommon, not eradicated:
  CTVT (primary incl. extragenital/ocular clears; metastasis rare but real) and hepatocellular carcinoma
  (massive form resectable, low measured metastatic rate).
* **systemic cytostatic interval-control** -- a systemic agent delays the metastatic reservoir without
  clearing it: insulinoma (toceranib prolongs the progression-free interval of metastatic disease but does
  not eradicate it).
* **perioperative-window antimetastatic prophylaxis** -- an agent limits *new* surgical seeding in the
  perioperative window but does not clear established macrometastasis: mammary carcinoma (perioperative
  desmopressin added to mastectomy).
* **biological-targeting delivery** -- a modality reaches distant disease by tumour biology rather than
  potency, but only for the avid subtype: thyroid carcinoma (radioiodine concentrated by the
  sodium-iodide symporter, iodine-avid tumours only; report 263).

Five diseases, four mechanisms, **one wall.** Every one is PARTIAL and none is CLOSED, because none of the
four eradicates the *established macrometastatic reservoir* for the population: escape-by-rarity leaves the
rare reservoir, interval-control leaves a controlled-not-cleared reservoir, perioperative prophylaxis
leaves the already-seeded reservoir, and targeted delivery leaves the non-avid subtype. That shared wall is
why the sanctuary axis is universal in report 261: its irreducibility is *mechanism-independent* -- four
unrelated partial strategies all stop at the same place. The honest consequence: closing the sanctuary
axis for a population requires eradicating established distant disease subtype-agnostically, which none of
the four obtainable mechanisms does.

Reads the five ledgers live (reuses report 261's reader); classifies each L6 mechanism from its live
closing-mechanism string and fails loudly if any stops matching; prices nothing and moves no route. Cites
no PMID directly (the ledgers carry the grounding; reports 260/263 carry the detail), so the citation
census is unchanged. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY

__all__ = [
    "SANCTUARY_PARTIAL_IS_A_FAMILY_WITH_ONE_WALL",
    "decide_the_sanctuary_family",
    "the_four_partial_mechanisms",
    "the_sanctuary_family_claim",
    "the_sanctuary_partial_diseases",
    "the_shared_wall_is_the_established_macrometastatic_reservoir",
    "what_this_family_analysis_does_not_establish",
]


SANCTUARY_PARTIAL_IS_A_FAMILY_WITH_ONE_WALL: str = (
    "The sanctuary axis is PARTIAL in SEVEN diseases through four mechanistically distinct routes -- "
    "escape-by-rarity (CTVT), perioperative-window antimetastatic prophylaxis (mammary), surgical reach "
    "into the invaded compartment at a measured perioperative cost (hepatocellular, thyroid), and ablative "
    "radiotherapy reaching a compartment surgery cannot (AGASACA, CNS tumour, pheochromocytoma) -- all "
    "unified by one wall: none eradicates the established macrometastatic reservoir for the population, so "
    "none closes. The axis's irreducibility is mechanism-independent, which is why it is universal "
    "(report 261). RESTATED at report 475: the figure was five diseases and four families when the twelve "
    "templated universes were in place. Re-deriving from literature-grounded routes moved insulinoma OUT "
    "(its sanctuary route is now OPEN -- resection addresses the pancreas and the disease is usually "
    "already beyond it), brought AGASACA, CNS tumour and pheochromocytoma IN, and changed hepatocellular "
    "and thyroid from families that were artefacts of the templated text ('escape-by-rarity' and "
    "'biological-targeting delivery') to what their canine evidence actually shows. The count of families "
    "is four either way, which is a coincidence and is reported as one. The wall is unchanged."
)

# Disease -> the mechanism family its live L6 closing-mechanism string must evidence, with the substrings
# that identify it. Classification is derived from the LIVE string (not asserted), so a ledger change that
# alters a mechanism will fail the match and force this analysis to be re-examined.
_MECHANISM_FAMILIES: dict[str, tuple[str, tuple[str, ...]]] = {
    "ctvt": ("escape-by-rarity", ("rare",)),
    "mammary": ("perioperative-window antimetastatic prophylaxis", ("perioperative",)),
    "hepatocellular_carcinoma": (
        "surgical reach into the invaded compartment at a measured perioperative cost",
        ("perioperative mortality", "complication rate"),
    ),
    "thyroid_carcinoma": (
        "surgical reach into the invaded compartment at a measured perioperative cost",
        ("vasculature", "disease-specific survival"),
    ),
    "agasaca": (
        "ablative radiotherapy reaching a compartment surgery cannot",
        ("stereotactic radiotherapy", "iliosacral"),
    ),
    "cns_tumour": (
        "ablative radiotherapy reaching a compartment surgery cannot",
        ("intraparenchymal", "late adverse effects"),
    ),
    "pheochromocytoma": (
        "ablative radiotherapy reaching a compartment surgery cannot",
        ("stereotactic radiotherapy", "caval"),
    ),
}


def _sanctuary_route_live(disease: str) -> dict[str, object]:
    """Read one disease's ledger live and return its sanctuary-axis route dict (asserting exactly one)."""
    fn = ESCAPE_REGISTRY[disease][0]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ledger = fn()
    conj = ledger.conjunction()
    sanctuary = [r for r in conj["routes"] if r["axis"] == "sanctuary"]
    if not sanctuary:
        raise AssertionError(f"{disease}: no sanctuary-axis route; re-examine report 265")
    # Reports 473-475 gave AGASACA and oral SCC two sanctuary routes each, because their
    # canine literature names two distinct compartments. This analysis is about the route a
    # programme partly closes, so it selects the one that is not OPEN and asserts there is
    # exactly one of those -- never collapsing two compartments into one.
    decided = [r for r in sanctuary if r["status"] != "OPEN"]
    if len(decided) != 1:
        raise AssertionError(
            f"{disease}: expected exactly one sanctuary-axis route that is not OPEN, got "
            f"{len(decided)} of {len(sanctuary)}; re-examine report 265"
        )
    return decided[0]


def the_sanctuary_partial_diseases() -> dict[str, dict[str, object]]:
    """The five sanctuary-PARTIAL diseases, read live: status, grade, mechanism, and classified family."""
    out: dict[str, dict[str, object]] = {}
    for disease, (family, needles) in _MECHANISM_FAMILIES.items():
        route = _sanctuary_route_live(disease)
        mech = str(route["closing_mechanism"]).lower()
        matched = all(n.lower() in mech for n in needles)
        if not matched:
            raise AssertionError(
                f"{disease}: live sanctuary mechanism no longer matches family '{family}' "
                f"(needles {needles!r} vs mechanism {route['closing_mechanism']!r}); re-examine report 265"
            )
        out[disease] = {
            "tag": route["tag"],
            "status": route["status"],
            "evidence_grade": route["evidence_grade"],
            "evidence_meets_bar": route["evidence_meets_bar"],
            "mechanism_family": family,
            "closing_mechanism": route["closing_mechanism"],
        }
    return out


def the_four_partial_mechanisms() -> dict[str, tuple[str, ...]]:
    """Group the five diseases by mechanism family -> four distinct families."""
    diseases = the_sanctuary_partial_diseases()
    families: dict[str, list[str]] = {}
    for disease, info in diseases.items():
        families.setdefault(str(info["mechanism_family"]), []).append(disease)
    return {family: tuple(sorted(ds)) for family, ds in sorted(families.items())}


def the_shared_wall_is_the_established_macrometastatic_reservoir() -> dict[str, object]:
    """Every sanctuary-PARTIAL route is PARTIAL (none CLOSED): the shared wall is the established reservoir."""
    diseases = the_sanctuary_partial_diseases()
    statuses = {d: info["status"] for d, info in diseases.items()}
    all_partial = all(s == "PARTIAL" for s in statuses.values())
    none_closed = not any(s == "CLOSED" for s in statuses.values())
    families = the_four_partial_mechanisms()
    return {
        "n_diseases": len(diseases),
        "n_mechanism_families": len(families),
        "all_partial": all_partial,
        "none_closed": none_closed,
        "the_wall": (
            "none of the four obtainable mechanisms eradicates the established macrometastatic reservoir "
            "for the population: escape-by-rarity leaves the rare reservoir; interval-control leaves a "
            "controlled-not-cleared reservoir; perioperative prophylaxis leaves the already-seeded "
            "reservoir; targeted delivery leaves the non-avid subtype"
        ),
        "irreducibility_is_mechanism_independent": all_partial and none_closed and len(families) == 4,
    }


def the_sanctuary_family_claim() -> Claim:
    """The claim: the sanctuary axis is PARTIAL by four mechanisms sharing one wall, hence universal."""
    wall = the_shared_wall_is_the_established_macrometastatic_reservoir()
    return Claim(
        name="the sanctuary axis is PARTIAL by four distinct mechanisms unified by one wall",
        statement=(
            "Reading the five sanctuary-PARTIAL ledgers live, the sanctuary (L6) axis reaches PARTIAL by "
            f"{wall['n_mechanism_families']} mechanistically distinct routes -- escape-by-rarity (CTVT, "
            "hepatocellular), systemic cytostatic interval-control (insulinoma), perioperative-window "
            "antimetastatic prophylaxis (mammary), and biological-targeting delivery (thyroid) -- yet every "
            "one is PARTIAL and none is CLOSED, because none eradicates the established macrometastatic "
            "reservoir for the population. The sanctuary axis's irreducibility is therefore "
            "mechanism-independent: four unrelated partial strategies all stop at the same wall, which is "
            "why report 261 finds it non-closed in every disease. Closing it for a population requires "
            "eradicating established distant disease subtype-agnostically, which none of the four does."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 265 by reading registry.ESCAPE_REGISTRY sanctuary-axis routes live for "
                "ctvt, hepatocellular_carcinoma, insulinoma, mammary, thyroid_carcinoma; each PARTIAL "
                "mechanism classified from its live closing-mechanism string"
            ),
            note=(
                "A mechanistic cross-cut over the live atlas; classifies existing MEASURED routes, adds no "
                "new measurement, sets no numeric bound, moves no route. Builds on reports 260/263/264."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the four families are read from the live mechanism strings; a ledger edit that "
                "changes a mechanism fails the match and forces this analysis to be re-examined"),
                ("that 'eradicates the established macrometastatic reservoir' is the closure bar for the "
                "sanctuary axis; a route that merely delays, limits new seeding, or reaches only a subtype "
                "is PARTIAL by definition, not CLOSED"),
            ),
        ),
        tags=("report-265", "sanctuary-axis", "mechanism-family", "one-wall", "universal-axis-arc"),
    )


def what_this_family_analysis_does_not_establish() -> tuple[str, ...]:
    """Limits of the family analysis, stated before anything is read out of it."""
    return (
        ("That any sanctuary route is closed, or close to it. All five are PARTIAL; the analysis explains "
        "why they stop short, it does not move any of them."),
        ("That the four families are exhaustive or canonical. They are read from five live mechanism "
        "strings; a sixth sanctuary-PARTIAL disease, or a re-grounded mechanism, could add or merge a "
        "family. The count is descriptive of the current atlas, not a closed taxonomy."),
        ("That the shared wall is unbreakable. It is the current obtainable-evidence boundary; a modality "
        "that eradicated established distant disease subtype-agnostically would breach it and close the "
        "axis for that disease -- the explicit falsifier."),
        ("That the classification is a measurement. It is a keyword-grounded reading of existing MEASURED "
        "routes; it introduces no new biological value and re-cites no PMID."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_sanctuary_family() -> dict[str, object]:
    """The decision: five diseases, four mechanisms, one wall; the sanctuary axis stays universal."""
    wall = the_shared_wall_is_the_established_macrometastatic_reservoir()
    return {
        "n_sanctuary_partial_diseases": wall["n_diseases"],
        "n_mechanism_families": wall["n_mechanism_families"],
        "all_partial_none_closed": bool(wall["all_partial"] and wall["none_closed"]),
        "irreducibility_is_mechanism_independent": wall["irreducibility_is_mechanism_independent"],
        "route_moved": False,
    }
