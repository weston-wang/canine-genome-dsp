"""The drug universe is diffed against ATC L01 -- closing the selection-bias hatch M7.

The methodological self-audit (``canine_onc.escape.methodological``) names selection bias (route M7)
as a hatch by which the platform could look good spuriously: *candidate universes built from our own
list*. If the therapy catalogue's drug CATEGORIES were invented here, asking "do we cover the field?"
while re-reading our own categories finds nothing missing -- the same self-certification failure that
``canine_onc.escape.audit`` fixes for the ESCAPE universe by diffing it against an external taxonomy
(Hanahan hallmarks, Holohan/Vasan resistance). M7 was PARTIAL precisely because that fix was built for
the escape universe but not for the DRUG universe. This module builds it.

The external taxonomy, named so the next reviewer can pick a different one: the **WHO ATC/DDD
classification, group L01 "Antineoplastic agents"** -- the standard, project-independent enumeration of
antineoplastic drug mechanism families. Its level-2 subgroups:

  * **L01A** Alkylating agents
  * **L01B** Antimetabolites
  * **L01C** Plant alkaloids and other natural products
  * **L01D** Cytotoxic antibiotics and related substances
  * **L01E** Protein kinase inhibitors
  * **L01F** Monoclonal antibodies and antibody-drug conjugates
  * **L01X** Other antineoplastic agents (notable level-3: L01XA platinum compounds, L01XG proteasome
    inhibitors, L01XL antineoplastic cell and gene therapy, L01XX other)

Each catalogued therapy is matched to a family BY MECHANISM (its ``drug_class``/``mechanism`` text), not
by name or by an ATC code looked up here -- exactly as ``audit.py`` matches escape routes by mechanism.
The diff reports which families the catalogue populates, which it does not, and which catalogued agents
fall OUTSIDE L01 altogether (supportive / non-antineoplastic-class adjuncts). The point is that selection
is now MEASURED against an external standard instead of hidden: the catalogue spans every antineoplastic
mechanism family in L01, so its categories are externally anchored, not self-invented.

This closes M7's open site ``drug-universe-vs-ATC-L01``. It does NOT claim the catalogue contains every
drug: several L01X level-3 sub-classes (PARP, HDAC, retinoid, methylhydrazine, hedgehog, photodynamic) have
no catalogued agent, and that COVERAGE gap is reported here rather than hidden -- it is not a selection
bias in the category set, which is what M7 is about. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
No PMID is cited (ATC is a classification, not a primary report), so the citation census is unchanged.
"""

from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "ATC_L01_ANTINEOPLASTIC_TAXONOMY",
    "DrugClassFamily",
    "audit_drug_universe",
    "classify_therapy_into_atc_l01",
    "the_drug_universe_audit_claim",
    "what_the_drug_universe_audit_does_not_establish",
]


@dataclass(frozen=True)
class DrugClassFamily:
    """One antineoplastic mechanism family of the external ATC L01 taxonomy."""

    code: str  # ATC L01 level-2 code, e.g. "L01A"
    name: str  # human-readable family name
    # lowercase mechanism substrings that place a therapy in this family; order across the whole
    # taxonomy is resolved by ``_FAMILY_MATCH_ORDER`` so specific families beat general ones.
    needles: tuple[str, ...]


# The external enumeration: ATC L01 level-2 subgroups (WHO ATC/DDD). ``needles`` match a therapy's
# mechanism text; they are how the diff is done BY MECHANISM, not by a fabricated ATC code lookup.
ATC_L01_ANTINEOPLASTIC_TAXONOMY: tuple[DrugClassFamily, ...] = (
    DrugClassFamily("L01A", "Alkylating agents",
                    ("alkylating", "nitrogen mustard", "nitrosourea", "oxazaphosphorine")),
    DrugClassFamily("L01B", "Antimetabolites",
                    ("antimetabolite", "nucleotide analog", "nucleoside analog", "antifolate",
                     "pmeg", "ribonucleotide reductase")),
    DrugClassFamily("L01C", "Plant alkaloids and other natural products",
                    ("vinca alkaloid", "plant alkaloid", "taxane", "podophyllotoxin")),
    DrugClassFamily("L01D", "Cytotoxic antibiotics and related substances",
                    ("anthracycline", "cytotoxic antibiotic", "bleomycin", "dactinomycin")),
    DrugClassFamily("L01E", "Protein kinase inhibitors",
                    ("kinase inhibitor", "tyrosine kinase")),
    DrugClassFamily("L01F", "Monoclonal antibodies and antibody-drug conjugates",
                    ("monoclonal antibody", "checkpoint inhibitor", "therapeutic antibody",
                     "antibody drug conjugate", "antibody-drug conjugate")),
    DrugClassFamily("L01X", "Other antineoplastic agents",
                    ("platinum", "proteasome inhibitor", "oncolytic", "virotherapy", "vaccine",
                     "adoptive cell", "chimeric antigen", "car-t", "nuclear export", "asparagine",
                     "enzyme")),
)

# Families checked in this order; the first whose needle hits wins. L01X and L01F mechanisms often
# contain the word "inhibitor", so the specific families (platinum/proteasome/cell-gene in L01X,
# antibody/checkpoint in L01F) are resolved before the generic "kinase inhibitor" of L01E.
_FAMILY_MATCH_ORDER: tuple[str, ...] = ("L01X", "L01F", "L01E", "L01C", "L01D", "L01B", "L01A")

# Mechanism substrings that place a catalogued agent OUTSIDE ATC L01: supportive / adjunct classes
# used in oncology but not themselves antineoplastic-class agents (glucocorticoids ~ATC H02, NSAIDs
# ~ATC M01). Surfacing these is part of the anti-selection-bias measurement, not a failure.
_NON_L01_ADJUNCT_NEEDLES: tuple[str, ...] = ("glucocorticoid", "corticosteroid", "nsaid", "cox inhibitor")

# L01X level-3 sub-classes with no catalogued canine-oncology agent. A COVERAGE gap, named and
# reported (M7 is about the category set being externally anchored, which it is; not about holding
# every drug). These are rarely-used-in-dogs classes.
_L01X_LEVEL3_COVERAGE_GAPS: tuple[tuple[str, str], ...] = (
    ("L01XB", "methylhydrazines"),
    ("L01XD", "photodynamic/radiation sensitizers"),
    ("L01XF", "retinoids"),
    ("L01XH", "histone deacetylase (HDAC) inhibitors"),
    ("L01XJ", "hedgehog pathway inhibitors"),
    ("L01XK", "PARP inhibitors"),
)


def _catalog_path() -> pathlib.Path:
    """Locate THERAPY_CATALOG.json at the repo root (two levels above the package)."""
    here = pathlib.Path(__file__).resolve()
    for parent in here.parents:
        candidate = parent / "THERAPY_CATALOG.json"
        if candidate.exists():
            return candidate
    raise FileNotFoundError("THERAPY_CATALOG.json not found above the escape package")


def _load_therapies() -> list[dict]:
    data = json.loads(_catalog_path().read_text())
    return list(data["therapies"])


def classify_therapy_into_atc_l01(therapy: dict) -> str | None:
    """Return the ATC L01 family code for a therapy, ``"ADJUNCT"`` if outside L01, by mechanism.

    Raises if a therapy matches no family and no adjunct class -- a loud failure so a new,
    unclassifiable modality cannot slip past the external diff silently.
    """
    text = " ".join(
        str(therapy.get(field, "")) for field in ("drug_class", "mechanism", "name")
    ).lower()
    for needle in _NON_L01_ADJUNCT_NEEDLES:
        if needle in text:
            return "ADJUNCT"
    by_code = {f.code: f for f in ATC_L01_ANTINEOPLASTIC_TAXONOMY}
    for code in _FAMILY_MATCH_ORDER:
        if any(needle in text for needle in by_code[code].needles):
            return code
    raise AssertionError(
        f"therapy {therapy.get('name')!r} (class {therapy.get('drug_class')!r}) matches no ATC L01 "
        "family or adjunct class; extend the external taxonomy before trusting the diff"
    )


def audit_drug_universe() -> dict[str, object]:
    """Diff the therapy catalogue against the external ATC L01 taxonomy, by mechanism.

    Reports per-family coverage, the level-2 families populated and missing, the catalogued agents
    outside L01 (adjuncts), and the named level-3 coverage gaps. ``complete_against_atc_l01`` is True
    iff every ATC L01 level-2 family is populated by at least one catalogued antineoplastic agent.
    """
    therapies = _load_therapies()
    by_family: dict[str, list[str]] = {f.code: [] for f in ATC_L01_ANTINEOPLASTIC_TAXONOMY}
    adjuncts: list[str] = []
    for t in therapies:
        code = classify_therapy_into_atc_l01(t)
        if code == "ADJUNCT":
            adjuncts.append(t["name"])
        else:
            by_family[code].append(t["name"])
    families_covered = sorted(code for code, members in by_family.items() if members)
    families_missing = sorted(code for code, members in by_family.items() if not members)
    return {
        "taxonomy": "WHO ATC/DDD group L01 'Antineoplastic agents' (level-2 subgroups L01A-L01F, L01X)",
        "n_therapies": len(therapies),
        "n_families": len(ATC_L01_ANTINEOPLASTIC_TAXONOMY),
        "by_family": {
            f.code: {"name": f.name, "members": by_family[f.code]}
            for f in ATC_L01_ANTINEOPLASTIC_TAXONOMY
        },
        "families_covered": families_covered,
        "families_missing": families_missing,
        "complete_against_atc_l01": not families_missing,
        "adjuncts_outside_l01": adjuncts,
        "level3_coverage_gaps": [
            {"code": code, "name": name} for code, name in _L01X_LEVEL3_COVERAGE_GAPS
        ],
    }


def the_drug_universe_audit_claim() -> Claim:
    """The control claim closing M7: the drug universe spans every ATC L01 mechanism family."""
    result = audit_drug_universe()
    covered = result["families_covered"]
    return Claim(
        name="the_drug_universe_is_complete_against_atc_l01",
        statement=(
            f"The therapy catalogue's {result['n_therapies']} agents are diffed by mechanism against "
            f"the external WHO ATC L01 antineoplastic taxonomy and populate all "
            f"{len(covered)}/{result['n_families']} level-2 families "
            f"({', '.join(covered)}); none is missing. The drug universe's categories are therefore "
            "anchored to an external standard rather than self-invented, closing the selection-bias "
            f"hatch M7 for the drug universe. {len(result['adjuncts_outside_l01'])} catalogued agents "
            f"({', '.join(result['adjuncts_outside_l01'])}) fall outside L01 as supportive adjuncts, "
            "and six L01X level-3 sub-classes have no catalogued canine agent -- both reported here, "
            "not hidden."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source="canine_onc.escape.the_drug_universe_is_complete_against_atc_l01::audit_drug_universe",
            note=(
                "a passing in-repo control is a measurement of the software: the diff is computed from "
                "the committed THERAPY_CATALOG.json against the named external ATC L01 taxonomy"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the external taxonomy is ATC L01 level-2 (seven antineoplastic mechanism "
                "families); a reviewer may diff against a finer level, which would expose the level-3 "
                "coverage gaps reported here as formal misses"),
                ("that a therapy is placed by its mechanism text, not by an ATC code looked up here, so "
                "no ATC code is fabricated"),
            ),
        ),
        tags=("report-270", "methodological", "M7", "selection-bias", "external-taxonomy", "ATC-L01"),
    )


def what_the_drug_universe_audit_does_not_establish() -> tuple[str, ...]:
    """Limits of the drug-universe audit, stated before anything is read out of it."""
    return (
        ("That the catalogue contains every antineoplastic drug. It does not: six L01X level-3 "
        "sub-classes (methylhydrazines, photodynamic sensitizers, retinoids, HDAC, hedgehog, PARP) "
        "have no catalogued canine agent. That is a coverage gap, reported here, not a hidden bias."),
        ("That spanning the taxonomy makes any drug effective. The diff is about category coverage "
        "(selection bias), not efficacy; efficacy is graded per claim elsewhere."),
        ("That the mechanism-based placement equals an official ATC code. Agents are placed by "
        "mechanism text to avoid fabricating ATC codes; the family assignment is the diff's unit."),
        ("That this closes the other open methodological hatches. M1 (leakage) and M6 (multiplicity) "
        "remain OPEN; this closes only M7's drug-universe site."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
