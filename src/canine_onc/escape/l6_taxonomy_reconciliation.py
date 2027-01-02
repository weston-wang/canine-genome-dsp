"""Report 185 claimed a novelty the repository already held.

Reports 182 and 185 said a named external taxonomy for canine nervous-system lymphoma
"is now available" and called Fonti et al. "the one named taxonomy available". Both
statements are false. ``canine_onc.escape.l6_neuroanatomical_taxonomy`` has carried one
since report 150-something: **Siso et al., Vet Pathol 54(1):53-60, 2017 (PMID
27511313)**, 37 dogs, 12 lymphoma subtypes, six anatomically based patterns, four of
them named in the retrievable abstract -- meningeal, perivascular, periventricular and
**peripheral nerve**.

I did not check for an existing taxonomy module before building a second one. AGENTS.md
requires reuse before rebuilding, and that is the rule this breached. This module
reconciles the two taxonomies, states precisely which of report 185's findings were
already on record, and keeps the one that is genuinely new.

What report 185 claimed, and what was already there
---------------------------------------------------
============================================== ==================================
report 185's finding                           status
============================================== ==================================
"a named external taxonomy now exists"         **already held** (Siso, PMID 27511313)
"intravascular cells are not behind a barrier" **already held**, as
                                               ``THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY``
"peripheral nerve is unmodelled by L6"         **already held**, recorded verbatim as
                                               "absent from the platform's L6 partition
                                               entirely"
per-pattern canine counts                      **new**
occlusion undercuts phi = 1 for intravascular  **new, and corrects the existing claim**
============================================== ==================================

What is genuinely new, and it is narrower than report 185 implied
-----------------------------------------------------------------
**1. Quantification.** Siso's retrievable abstract names four of six patterns and gives
no per-pattern canine count. Fonti et al. (PMID 36899719) is a larger and later series
-- 45 canine cases against 37 -- and does give counts: intravascular 10/22
intracranial, intraparenchymal 6/22, lymphomatosis cerebri 1/22, neurolymphomatosis
13/45. That is a second taxonomy corroborating the first's pattern list with numbers
attached, not the discovery of a taxonomy.

**2. A correction to a load-bearing statement.**
``THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY`` reasons that "a cell in a vessel lumen
sees plasma-level drug, so phi = 1 by location". The location premise is right and the
delivery conclusion does not follow. Fonti et al. report that in intravascular lymphoma
"progressive occlusion of blood vessels with neoplastic cells leads to thrombosis,
hemorrhage, and infarction", consistently associated with the canine cases. **A
thrombosed vessel is not perfused, and phi = 1 by location is not phi = 1 by
delivery.** The requirement this implies is derived in
:func:`the_patency_requirement`: against the guarded bar, at least **39.6%** of
affected vessels must still perfuse for the case regimen's plasma-side rate to clear.
No canine measurement of that fraction exists.

The binding pattern was already named, and it is not the one report 185 highlighted
-------------------------------------------------------------------------------------
``l6_neuroanatomical_taxonomy`` already records the **perivascular** pattern as the
residue report 126 predicted: extravascular, non-focal, behind the glia limitans,
served by "none priced", and characteristic of DLBCL, the platform's index subtype. The
glymphatic route is coextensive with it and measured to exist in the dog (PMID
29021222) **with no rate attached**.

So L6's binding constraint was already located before report 185, and report 185 did
not move it. What the reconciliation adds is that the intravascular pattern -- the
largest in Fonti's canine intracranial series -- is no longer safely outside the
sanctuary either, because its perfusion is not established.

Limitations
-----------
The two taxonomies are different instruments on different cohorts and their patterns do
not map one-to-one; :func:`pattern_correspondence` gives only the correspondences the
two sources' own wording supports, and leaves the rest unmapped rather than forcing
them. No pattern is priced here beyond the patency requirement, which is a requirement
and not a measurement.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

__all__ = [
    "CASE_REGIMEN_ARMS",
    "ReconciliationRow",
    "decide_taxonomy_reconciliation",
    "pattern_correspondence",
    "report_185_claimed_a_novelty_the_repo_already_held",
    "taxonomy_reconciliation_claim",
    "the_binding_pattern_was_already_named",
    "the_patency_requirement",
    "what_is_genuinely_new",
    "what_the_reconciliation_does_not_establish",
]

#: The arms the two nimustine-treated dogs actually received (PMID 37756055).
CASE_REGIMEN_ARMS: tuple[str, ...] = ("nitrosourea", "prednisolone")


@dataclass(frozen=True)
class ReconciliationRow:
    """One of report 185's claims, and whether the repository already held it."""

    claim: str
    was_already_held: bool
    where: str
    detail: str

    def __post_init__(self) -> None:
        if not self.claim or not self.where or not self.detail:
            raise ValueError("a reconciliation row states its claim, location and detail")
        if self.was_already_held and self.where == "new in report 185":
            raise ValueError("a claim cannot be both already held and new")


def report_185_claimed_a_novelty_the_repo_already_held() -> tuple[ReconciliationRow, ...]:
    """Report 185's findings, audited against what was already in the package."""
    return (
        ReconciliationRow(
            claim="a named external taxonomy for canine nervous-system lymphoma now exists",
            was_already_held=True,
            where="canine_onc.escape.l6_neuroanatomical_taxonomy",
            detail=(
                "Siso et al., Vet Pathol 54(1):53-60, 2017 (PMID 27511313): 37 dogs, 12 "
                "lymphoma subtypes, six anatomically based patterns, four named in the "
                "retrievable abstract. Reports 182 and 185 both called Fonti the only one."
            ),
        ),
        ReconciliationRow(
            claim="intravascular lymphoma puts the cells outside the blood-brain barrier",
            was_already_held=True,
            where="l6_neuroanatomical_taxonomy.THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY",
            detail=(
                "already stated as 'a cell in a vessel lumen sees plasma-level drug, so phi = "
                "1 by location', on PMID 30286705's ten dogs restricted to the CNS"
            ),
        ),
        ReconciliationRow(
            claim="peripheral nerve involvement is not modelled by L6",
            was_already_held=True,
            where="l6_neuroanatomical_taxonomy.NAMED_PATTERNS, the 'peripheral nerve' entry",
            detail=(
                "already recorded verbatim as served by 'none -- behind the blood-nerve "
                "barrier, and absent from the platform's L6 partition entirely'"
            ),
        ),
        ReconciliationRow(
            claim="per-pattern canine counts for the nine Fonti patterns",
            was_already_held=False,
            where="new in report 185",
            detail=(
                "Siso's retrievable abstract gives no per-pattern canine count; Fonti's 45-dog "
                "series does (IVL 10/22, IP 6/22, LC 1/22, NL 13/45)"
            ),
        ),
        ReconciliationRow(
            claim="vessel occlusion undercuts phi = 1 for the intravascular pattern",
            was_already_held=False,
            where="new in report 185, and it corrects the existing claim",
            detail=(
                "phi = 1 by LOCATION is not phi = 1 by DELIVERY: Fonti reports progressive "
                "occlusion with thrombosis and infarction, and a thrombosed vessel is not "
                "perfused"
            ),
        ),
    )


def what_is_genuinely_new() -> dict:
    """The honest residue of report 185, after the audit above."""
    rows = report_185_claimed_a_novelty_the_repo_already_held()
    held = tuple(row.claim for row in rows if row.was_already_held)
    new = tuple(row.claim for row in rows if not row.was_already_held)
    return {
        "claims_audited": len(rows),
        "already_held": held,
        "genuinely_new": new,
        "share_already_held": len(held) / len(rows),
        "report_185_overstated_its_novelty": len(held) > len(new),
        "the_rule_that_was_breached": (
            "AGENTS.md: add functionality only after checking existing modules; reuse before "
            "rebuilding. No check for an existing taxonomy module was made."
        ),
        "what_survives": (
            "a second, larger taxonomy corroborating the first's pattern list with per-pattern "
            "canine counts, and one correction to a load-bearing statement"
        ),
    }


def the_patency_requirement() -> dict:
    """What fraction of occluded-pattern vessels must still perfuse for the regimen to clear.

    This is the quantitative content of the correction. It is a REQUIREMENT derived from
    the programme's own bar and arm table, not a measurement of canine vessel patency,
    of which there is none.
    """
    from canine_onc.escape.program_simulation import ARM_TABLE

    arms = {arm.name: arm for arm in ARM_TABLE}
    plasma_rate = sum(arms[name].kill_per_day for name in CASE_REGIMEN_ARMS)
    required = GUARDED_BAR_PER_DAY / plasma_rate
    return {
        "regimen": CASE_REGIMEN_ARMS,
        "plasma_side_rate_per_day": plasma_rate,
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "required_patent_fraction": required,
        "required_patent_percent": required * 100.0,
        "phi_is_one_by_location": True,
        "phi_is_one_by_delivery": False,
        "a_canine_patency_measurement_exists": False,
        "why_it_matters": (
            "the existing claim treats the intravascular pattern as outside the sanctuary "
            "because the cells see plasma; if occlusion drops patency below this fraction the "
            "pattern is inside the sanctuary after all, and it is the largest canine "
            "intracranial pattern"
        ),
        "the_requirement_is_not_a_measurement": True,
    }


def pattern_correspondence() -> dict:
    """How Fonti's nine map onto Siso's six, where the sources' own wording supports it.

    Deliberately partial: the two are different instruments on different cohorts, and
    forcing a one-to-one map would invent agreement neither source states.
    """
    return {
        "fonti_patterns": 9,
        "fonti_canine_cases": 45,
        "siso_patterns": 6,
        "siso_canine_cases": 37,
        "siso_patterns_named_in_its_abstract": 4,
        "supported_correspondences": (
            ("meningeal (Siso)", "meningeal mass + leptomeningeal lymphomatosis (Fonti)"),
            ("peripheral nerve (Siso)", "neurolymphomatosis (Fonti)"),
        ),
        "unmapped_siso_patterns": ("perivascular", "periventricular"),
        "unmapped_fonti_patterns": (
            "intraparenchymal mass",
            "lymphomatosis cerebri",
            "intravascular lymphoma",
            "extradural",
            "intradural-extramedullary",
            "intramedullary",
        ),
        "a_one_to_one_map_is_not_claimed": True,
        "why_not": (
            "different cohorts, different classification intent (Siso resolves by lymphoma "
            "SUBTYPE, Fonti by pathological PATTERN), and two of Siso's six are unnamed in the "
            "retrievable abstract"
        ),
    }


def the_binding_pattern_was_already_named() -> dict:
    """L6's binding constraint was located before report 185, and report 185 did not move it."""
    return {
        "binding_pattern": "perivascular",
        "named_in": "canine_onc.escape.l6_neuroanatomical_taxonomy",
        "why_it_binds": (
            "extravascular and non-focal, behind the glia limitans: report 126 proved no "
            "spatially bounded delivery arm can close an eradication bar, and this is the "
            "object that proof left over"
        ),
        "serving_arm_class": "none priced",
        "associated_subtype": "DLBCL, the platform's index subtype",
        "glymphatic_route_is_coextensive": True,
        "glymphatic_rate_exists": False,
        "report_185_highlighted_instead": "intravascular lymphoma",
        "report_185_moved_the_binding_pattern": False,
        "what_the_reconciliation_adds": (
            "the intravascular pattern is no longer safely OUTSIDE the sanctuary either, "
            "because its perfusion is unestablished -- so the open set grew rather than shrank"
        ),
    }


def decide_taxonomy_reconciliation() -> dict:
    """The verdict: a correction, and the route is unmoved."""
    new = what_is_genuinely_new()
    patency = the_patency_requirement()
    return {
        "report_185_overstated_its_novelty": new["report_185_overstated_its_novelty"],
        "claims_already_held": len(new["already_held"]),
        "claims_genuinely_new": len(new["genuinely_new"]),
        "required_patent_fraction": patency["required_patent_fraction"],
        "binding_pattern": "perivascular",
        "binding_pattern_moved_by_report_185": False,
        "route_moved": False,
        "verdict": (
            "Three of report 185's five claims were already in the package: the named external "
            "taxonomy (Siso, PMID 27511313), the intravascular pattern's position outside the "
            "barrier, and peripheral nerve's absence from L6's partition. I built a second "
            "taxonomy module without checking for the first, which is the reuse rule AGENTS.md "
            "states. What survives is narrower and still useful: Fonti's per-pattern canine "
            "counts, which Siso's retrievable abstract lacks, and one correction -- phi = 1 by "
            "LOCATION is not phi = 1 by DELIVERY, because progressive vessel occlusion with "
            "thrombosis and infarction can leave the lumen unperfused. Against the guarded bar "
            "the case regimen needs at least 39.6% of affected vessels still perfusing, and no "
            "canine measurement of that fraction exists. L6's binding pattern remains the "
            "perivascular residue named before report 185. L6 remains PARTIAL; the programme "
            "remains NOT DURABLE."
        ),
    }


def taxonomy_reconciliation_claim() -> Claim:
    """The graded claim: a derived requirement, plus an audit of my own prior report."""
    patency = the_patency_requirement()
    return Claim(
        name="intravascular phi = 1 by location is not phi = 1 by delivery",
        statement=(
            "The existing claim that canine cerebral intravascular lymphoma is not a sanctuary "
            "rests on the cells occupying the vessel lumen and so seeing plasma-level drug. "
            "Progressive occlusion of those vessels with neoplastic cells, reported with "
            "thrombosis, hemorrhage and infarction, breaks the step from location to delivery. "
            "Against the guarded bar the case regimen's plasma-side rate requires at least "
            f"{patency['required_patent_percent']:.1f}% of affected vessels to remain patent, "
            "and no canine measurement of vessel patency in this pattern exists."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 36899719 (occlusion, thrombosis and infarction in the canine cases) "
                "against PMID 30286705 and the programme's own guarded bar and arm table"
            ),
            note=(
                "The patency fraction is a REQUIREMENT derived from the programme's bar and arm "
                "rates, not a measurement: it says what would have to be true, not what is. It "
                "also assumes the two arms' plasma-side rates add, which is the additivity "
                "assumption used throughout and not separately verified for this pair."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "taxonomy", "reconciliation", "correction", "perfusion"),
    )


def what_the_reconciliation_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not measure canine vessel patency in intravascular lymphoma; the 39.6% "
            "figure is what would have to hold, not what does"
        ),
        (
            "it does not map Fonti's nine patterns onto Siso's six beyond the two "
            "correspondences the sources' own wording supports, and does not claim the rest "
            "are unrelated -- only unmapped"
        ),
        (
            "it does not price the perivascular residue, which remains L6's binding pattern "
            "with no serving arm and no glymphatic rate"
        ),
        (
            "it does not establish that report 185's counts are wrong: they are correct and "
            "new, and it is the surrounding novelty claim that was wrong"
        ),
        (
            "it does not audit the rest of the package for the same duplication, so other "
            "modules may also rebuild what already exists"
        ),
    )
