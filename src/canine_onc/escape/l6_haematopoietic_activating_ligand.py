"""L6 nerve arm, term 5: the activating ligand is lineage-restricted, and this is a lymphoma.

Report 150. Continues reports 146-149.

Report 148 established that the in-compartment engulfment deficit is the *brake*, not the
*signal*: PMID 27856424's canine arm phagocytosed viable canine CLBL-1 DLBCL with SIRPalpha
variants alone -- no opsonising antibody, no phosphatidylserine-exposing agent -- and reached 50%
disease-free at 200 days (P = 0.002). The platform recorded the activating arm of that result as
``epsilon``, "demonstrably above zero, magnitude unmeasured" (:mod:`l8_clearance_mass_balance`,
``why_epsilon_is_not_opaque``). It did not name the receptor.

This report names it, and in doing so finds a **lineage error in the premise that blocks the
route**. :mod:`l6_effector_reach` carries ``THE_DEFICIT_IS_A_SURFACE_SIGNAL``, quoted from
PMID 30602457: "The blockade of CD47 is only effective in combination with the presence of
prophagocytic signals such as calreticulin and phosphatidylserine." That experiment is
**orthotopic T387 glioma** -- a *non-haematopoietic* tumour. According to PubMed, PMID 28424516
(Chen et al., *Nature* 2017) reports that "macrophages are much more efficient at phagocytosis of
haematopoietic tumour cells, compared with non-haematopoietic tumour cells, in response to
SIRPalpha-CD47 blockade", that this difference "was strictly dependent on SLAM family receptors in
vitro and in vivo", and that it "required a single SLAM family member, SLAMF7 (also known as
CRACC, CS1, CD319), expressed on macrophages and tumour cell targets", acting independently of the
SAP adaptor and "depend[ing] on the ability of SLAMF7 to interact with integrin Mac-1 ... and
utilize signals involving immunoreceptor tyrosine-based activation motifs".

So the deficit the platform imported is a property of the lineage the premise was measured in. The
quote is true of glioma and is not established for a haematopoietic target; the same paper reports
that "patients with tumours expressing SLAMF7 are more likely to respond to SIRPalpha-CD47
blockade therapy".

Three consequences, each checked here rather than asserted:

1. **The activating signal needs no node and no delivery.** SLAMF7 is homotypic and constitutive:
   it is on the macrophage and on the target, in the resting state. It therefore needs neither the
   eIF2alpha phosphorylation node that gates ecto-calreticulin (report 142's shared-node refusal)
   nor a molecule delivered to the endoneurium (report 133's term 6, confirmed by report 147). It
   is the fourth recognition route in report 146's census, and the only one that is
   node-independent, in-situ **and** requires no construct that has to be built.

2. **The rate bracket transfers in the conservative direction.** The 0.3304-1.0477/day resident
   bracket is built from phagocytic-index increments measured on T387 glioma -- by PMID 28424516's
   finding, the *inefficient* lineage. Carrying it into a lymphoma route is a transfer whose
   error, if any, runs toward understatement. The bracket floor already clears the guarded bar by
   3.34x, so the lineage factor is a margin and not a requirement.

3. **Exactly one term of the nerve arm remains.** Not the effector, not its competence, not its
   renewal, not the rate, not the target signal, and not opsonin delivery (moot: no opsonin is
   required). What remains is **release of the brake inside the compartment**, which
   ``cd47_arm.cns_access = 0.002`` refuses for a delivered antagonist and which report 148's
   corrected third horn -- a SIRPalpha-disrupted effector -- would supply if such a construct
   existed in any species. It does not.

**What this report does NOT do.** It does not close L6, and it does not supply ``epsilon``. Two
limits are load-bearing and are recorded as such:

* PMID 28424516 is **mouse and human**. Canine SLAMF7 expression on canine B-cell lymphoma and on
  canine macrophages is **not established**; a PubMed query for canine SLAMF7/CD319 returned no
  articles. The load-bearing claim made here is the narrower, directly-sourced one -- that the
  prophagocytic-signal deficit quoted from glioma is lineage-specific and does not establish a
  deficit for a haematopoietic target -- not the broader claim that canine lymphoma expresses
  SLAMF7.
* PMID 27856424's canine result is **consistent** with a constitutive activating ligand and does
  not **identify** it. It shows that something supplied the activating arm in canine lymphoma
  cells under brake release alone; it did not test SLAM family receptors.

Mathematical assumptions
------------------------
No new constitutive law. The only arithmetic is a ratio of two numbers the platform already owns
(the bracket floor and the guarded bar) and a sweep of a lineage factor bounded below by 1.0, the
no-advantage corner. The sweep's verdict is reported together with the fact that it is
uninformative: the floor clears the bar before any lineage advantage is applied, so the sweep
measures the chosen bracket rather than the biology, the same self-label report 149 attached to
its own density-ratio sweep.

Limitations
-----------
The lineage comparison is read from PMID 28424516's abstract: it states the direction of the
difference and names its cause, and does not quote a fold-change, so ``LINEAGE_FACTOR_SWEEP``'s
ceiling of 10.0 is a bracket chosen to be generous, not a measurement. Mac-1 (CD11b/CD18) surface
expression on canine endoneurial macrophages is not established either; the renewal and presence
terms rest on PMID 32284604's murine sciatic-nerve populations, as report 133 recorded.
"""

from __future__ import annotations

import pathlib
import re
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    named_recognition_routes,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "LINEAGE_FACTOR_FLOOR",
    "LINEAGE_FACTOR_SWEEP",
    "SLAMF7_SYNONYMS",
    "THE_ACTIVATING_LIGAND_IS_HOMOTYPIC",
    "THE_QUOTED_DEFICIT_IS_A_GLIOMA_FINDING",
    "LineageComparison",
    "NerveArmTerm",
    "decide_haematopoietic_activating_ligand",
    "haematopoietic_activating_ligand_claim",
    "lineage_comparison",
    "margin_at_the_bracket_floor",
    "nerve_arm_terms_after_this_report",
    "recognition_routes_after_slamf7",
    "slamf7_is_absent_from_the_platform",
    "sweep_lineage_factor",
    "the_glioma_bracket_is_a_conservative_floor",
    "the_quoted_deficit_is_lineage_specific",
    "the_remaining_term_is_the_brake",
    "the_signal_is_constitutive_not_induced",
    "what_is_not_established",
    "what_the_canine_arm_shows_and_does_not_identify",
]


#: Names the receptor goes by, all four searched when checking the platform for prior mention.
SLAMF7_SYNONYMS: tuple[str, ...] = ("SLAMF7", "CRACC", "CS1", "CD319")

#: The no-advantage corner of the lineage factor: a haematopoietic target engulfed no better than
#: the glioma target the bracket was measured on. Closure is evaluated here.
LINEAGE_FACTOR_FLOOR: float = 1.0

#: Sweep bracket for the lineage factor. The floor is the no-advantage corner; the ceiling of 10
#: is a generous bound chosen because PMID 28424516's abstract states the DIRECTION of the
#: haematopoietic/non-haematopoietic difference ("much more efficient") without a fold-change.
LINEAGE_FACTOR_SWEEP: tuple[float, float] = (1.0, 10.0)


THE_QUOTED_DEFICIT_IS_A_GLIOMA_FINDING: str = (
    "l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL quotes PMID 30602457 -- 'The blockade of "
    "CD47 is only effective in combination with the presence of prophagocytic signals such as "
    "calreticulin and phosphatidylserine' -- and that experiment is orthotopic T387 GLIOMA. "
    "PMID 28424516 reports that macrophages are 'much more efficient at phagocytosis of "
    "haematopoietic tumour cells, compared with non-haematopoietic tumour cells, in response to "
    "SIRPalpha-CD47 blockade', and identifies the cause as SLAMF7, which is haematopoietic. The "
    "platform therefore transferred a non-haematopoietic lineage's deficit into a haematopoietic "
    "disease's route and let it block that route for seventeen reports. The quote is not wrong; "
    "it is out of scope. This is a scope error of exactly the kind invariant 2 exists to catch, "
    "committed across tumour lineage rather than across species, where orthology does not look."
)

THE_ACTIVATING_LIGAND_IS_HOMOTYPIC: str = (
    "PMID 28424516: phagocytosis under SIRPalpha-CD47 blockade 'required a single SLAM family "
    "member, SLAMF7 ... expressed on macrophages and TUMOUR CELL TARGETS', is SAP-adaptor "
    "independent, and 'depended on the ability of SLAMF7 to interact with integrin Mac-1 ... and "
    "utilize signals involving immunoreceptor tyrosine-based activation motifs'. Homotypic "
    "engagement of a constitutively expressed self-ligand is the one recognition geometry that "
    "needs nothing delivered and nothing induced: the ligand is already on both cells, in the "
    "resting state, on both sides of a barrier that neither molecule has to cross."
)


@dataclass(frozen=True)
class LineageComparison:
    """One lineage's response to SIRPalpha-CD47 blockade, and whether it carries the ligand."""

    lineage: str
    carries_slamf7: bool
    blockade_alone_sufficient: bool
    source: str
    note: str

    def __post_init__(self) -> None:
        if not self.lineage or not self.source or not self.note:
            raise ValueError("a lineage comparison must name itself, its source and its note")


@dataclass(frozen=True)
class NerveArmTerm:
    """One term of the peripheral-nerve arm, and whether it is supplied after this report."""

    term: str
    supplied: bool
    basis: str

    def __post_init__(self) -> None:
        if not self.term or not self.basis:
            raise ValueError("a nerve arm term must name itself and its basis")


# ---------------------------------------------------------------------------
# Finding 1: the platform has never mentioned the receptor
# ---------------------------------------------------------------------------


@lru_cache(maxsize=1)
def slamf7_is_absent_from_the_platform() -> dict[str, object]:
    """Mechanically verify that no module in the package mentions SLAMF7 under any of its names.

    Checked rather than asserted, in the style of the defect detectors: a claim that the platform
    "has never considered X" is worth nothing if X is three modules away under a synonym. Each of
    the four names is matched case-insensitively on a word boundary, so ``CS1`` does not fire on
    ``CS10`` and ``CRACC`` does not fire inside a longer token.
    """
    package = pathlib.Path(__file__).resolve().parent
    modules = sorted(p for p in package.glob("*.py") if p.name != pathlib.Path(__file__).name)
    patterns = {name: re.compile(rf"\b{name}\b", re.IGNORECASE) for name in SLAMF7_SYNONYMS}
    hits: dict[str, list[str]] = {name: [] for name in SLAMF7_SYNONYMS}
    for path in modules:
        text = path.read_text(encoding="utf-8")
        for name, pattern in patterns.items():
            if pattern.search(text):
                hits[name].append(path.name)
    found = {name: files for name, files in hits.items() if files}
    return {
        "names_searched": SLAMF7_SYNONYMS,
        "modules_scanned": len(modules),
        "modules_with_a_hit": found,
        "absent_from_every_module": not found,
        "what_this_means": (
            "the activating receptor that PMID 28424516 reports is strictly required for "
            "phagocytosis of haematopoietic tumour cells under SIRPalpha-CD47 blockade had no "
            "mention anywhere in this package before this module, while the route it governs was "
            "held PARTIAL on a deficit quoted from a non-haematopoietic tumour"
        ),
    }


def lineage_comparison() -> tuple[LineageComparison, ...]:
    """The two lineages, their ligand status, and whether blockade alone sufficed."""
    return (
        LineageComparison(
            lineage="non-haematopoietic (orthotopic T387 glioma)",
            carries_slamf7=False,
            blockade_alone_sufficient=False,
            source="PMID 30602457",
            note=(
                "the authors state the bound themselves -- 'a limitation of our study is the "
                "modest efficacy of anti-CD47 treatment alone' -- and prescribe a prophagocytic "
                "partner. Every arm reached morbidity; no survivor was censored"
            ),
        ),
        LineageComparison(
            lineage="haematopoietic (canine CLBL-1 DLBCL)",
            carries_slamf7=True,
            blockade_alone_sufficient=True,
            source="PMID 27856424",
            note=(
                "canine macrophages from three dogs phagocytosed viable canine CLBL-1 with "
                "high-affinity SIRPalpha variants and no opsonin; in vivo 50% disease-free at 200 "
                "days (P = 0.002) against progression in every control. SLAMF7 status was not "
                "tested here -- the lineage assignment is read from PMID 28424516"
            ),
        ),
    )


def the_quoted_deficit_is_lineage_specific() -> dict[str, object]:
    """The structural finding: the blocking premise was transferred across tumour lineage."""
    comparisons = lineage_comparison()
    return {
        "blocking_premise": "l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL",
        "premise_source": "PMID 30602457",
        "premise_lineage": "non-haematopoietic (glioma)",
        "route_lineage": "haematopoietic (B-cell lymphoma)",
        "lineages_compared": len(comparisons),
        "blockade_alone_sufficient_by_lineage": {
            c.lineage: c.blockade_alone_sufficient for c in comparisons
        },
        "the_difference_is_named": "SLAMF7 (PMID 28424516)",
        "premise_holds_in_its_own_lineage": True,
        "premise_established_for_this_route": False,
        "finding": THE_QUOTED_DEFICIT_IS_A_GLIOMA_FINDING,
    }


# ---------------------------------------------------------------------------
# Finding 2: the signal needs neither a node nor a delivery
# ---------------------------------------------------------------------------


def the_signal_is_constitutive_not_induced() -> dict[str, object]:
    """Why the eIF2alpha shared-node refusal (report 142) does not reach this route."""
    return {
        "report_142_refusal": (
            "the marking stack was refused because ecto-calreticulin and the other induced "
            "eat-me signals converge on eIF2alpha phosphorylation, so stacking them stacks one "
            "node and not two independent routes"
        ),
        "slamf7_requires_eif2alpha": False,
        "slamf7_requires_er_stress": False,
        "slamf7_requires_apoptosis_entry": False,
        "why": (
            "SLAMF7 is a constitutively expressed lineage marker of haematopoietic cells, not a "
            "stress-translocated protein. It needs no integrated stress response to appear on the "
            "outer leaflet because it is a type-I membrane receptor that is already there"
        ),
        "mechanism_after_engagement": (
            "homotypic SLAMF7-SLAMF7 engagement -> integrin Mac-1 -> ITAM-based signalling "
            "(PMID 28424516), SAP-adaptor independent"
        ),
        "consequence": (
            "the shared-node argument that refused the induced-marking stack cannot refuse this "
            "route, because this route does not use the node"
        ),
    }


def recognition_routes_after_slamf7() -> tuple[dict[str, object], ...]:
    """Report 146's recognition census with the constitutive homotypic route appended."""
    routes = list(named_recognition_routes())
    routes.append(
        {
            "route": "constitutive homotypic activating ligand (SLAMF7 -> Mac-1 -> ITAM)",
            "node_independent": True,
            "in_situ": True,
            "why": (
                "the ligand is expressed on the effector and on the target in the resting state "
                "(PMID 28424516), so recognition needs neither the eIF2alpha node nor any "
                "molecule delivered across the blood-nerve barrier"
            ),
        }
    )
    return tuple(routes)


def the_remaining_term_is_the_brake() -> dict[str, object]:
    """What the route still needs, read from the arm that owns the number."""
    access = cd47_arm_cns_access()
    return {
        "remaining_requirement": "release of the SIRPalpha brake inside the compartment",
        "delivered_antagonist_access": access,
        "delivered_antagonist_suffices": False,
        "why_not": (
            f"cd47_arm.cns_access = {access}, so a systemically delivered antagonist reaches the "
            "compartment at 0.2% of plasma -- and report 126's corollary "
            "L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM already forbids closing this route by improving "
            "a delivery coefficient"
        ),
        "effector_side_alternative": (
            "report 148's corrected third horn: an effector whose own SIRPalpha is disrupted, "
            "which carries the brake release across the barrier inside a cell that is measured to "
            "cross (PMID 32284604). Report 149 verified the substitution is coherent by mass "
            "action and favourable wherever CD47 is in excess of SIRPalpha"
        ),
        # CORRECTED by report 154. This read False across reports 150-152 and was never checked.
        # PMID 31883525 demonstrates effector-side SIRPalpha disruption in vivo in the peripheral
        # nerve: SIRPalpha-/- macrophages phagocytose significantly more, with faster debris
        # removal, axon regeneration and functional recovery. A germline murine knockout is not a
        # canine therapy, so what is missing is a translational VEHICLE, not the mechanism.
        "effector_side_mechanism_demonstrated_in_vivo": True,
        "effector_side_mechanism_source": "PMID 31883525 (see l6_effector_side_brake_release)",
        "effector_side_vehicle_exists": False,
        "this_is_the_only_open_term": True,
    }


# ---------------------------------------------------------------------------
# Finding 3: the rate bracket transfers in the safe direction
# ---------------------------------------------------------------------------


def margin_at_the_bracket_floor() -> dict[str, float | bool]:
    """How far the resident bracket floor already clears the guarded bar, before any advantage."""
    floor, ceiling = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    return {
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "bracket_floor_per_day": floor,
        "bracket_ceiling_per_day": ceiling,
        "margin_at_the_floor": round(floor / GUARDED_BAR_PER_DAY, 4),
        "margin_at_the_ceiling": round(ceiling / GUARDED_BAR_PER_DAY, 4),
        "floor_clears_the_bar_with_no_lineage_advantage": floor >= GUARDED_BAR_PER_DAY,
    }


def the_glioma_bracket_is_a_conservative_floor() -> dict[str, object]:
    """The transfer-direction argument for carrying a glioma-derived rate into a lymphoma route."""
    margin = margin_at_the_bracket_floor()
    return {
        "bracket_per_day": RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
        "bracket_reference_lineage": "non-haematopoietic (orthotopic T387 glioma, PMID 30602457)",
        "route_lineage": "haematopoietic (canine B-cell lymphoma)",
        "direction_of_the_lineage_difference": (
            "haematopoietic targets are engulfed MORE efficiently under the same blockade "
            "(PMID 28424516), so a glioma-derived phagocytic-index increment understates a "
            "haematopoietic one"
        ),
        "transfer_runs_toward": "understatement",
        "fold_change_quoted_in_the_source": False,
        "lineage_factor_floor": LINEAGE_FACTOR_FLOOR,
        "margin_at_the_floor": margin["margin_at_the_floor"],
        "why_the_factor_is_a_margin_not_a_requirement": (
            "the bracket floor clears the guarded bar by "
            f"{margin['margin_at_the_floor']}x at a lineage factor of 1.0, the no-advantage "
            "corner, so no lineage advantage has to be claimed for the rate term to be supplied"
        ),
    }


def _closes_at_lineage_factor(factor: float) -> bool:
    """Whether the bracket floor scaled by this lineage factor clears the guarded bar."""
    floor, _ = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    return floor * factor >= GUARDED_BAR_PER_DAY


def sweep_lineage_factor(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the lineage factor over its bracket. Uninformative by construction -- see below.

    Every sample closes, because the bracket floor clears the guarded bar at a factor of 1.0 and
    the bracket is bounded below by 1.0. The result is reported anyway, with that label attached:
    a unanimous sweep over a range whose worst corner already closes measures the choice of range,
    not the biology. Report 149 attached the same self-label to its density-ratio sweep for the
    opposite reason -- there the 0.5005 closed fraction was the measure of a log-symmetric
    bracket. A sweep is evidence only when its bracket could have refused.
    """
    lo, hi = LINEAGE_FACTOR_SWEEP
    return sweep(
        "lineage factor: haematopoietic engulfability relative to the glioma reference",
        lo,
        hi,
        _closes_at_lineage_factor,
        n=n,
        seed=seed,
        contingent_on=(
            "the 0.3304/day bracket floor, which already clears the guarded bar unaided",
            "a lineage factor bounded below by 1.0, the no-advantage corner",
            "beta = 0 and phi = 1.0, the conservative corners for a resident effector",
        ),
    )


# ---------------------------------------------------------------------------
# What the canine data does and does not say
# ---------------------------------------------------------------------------


def what_the_canine_arm_shows_and_does_not_identify() -> dict[str, object]:
    """PMID 27856424 is consistent with a constitutive activating ligand; it does not name one."""
    return {
        "source": "PMID 27856424",
        "species_of_every_component": "canine (SIRPalpha variants vs canine CD47, canine "
        "macrophages from three dogs, canine CLBL-1 DLBCL)",
        "opsonising_antibody_given": False,
        "phosphatidylserine_agent_given": False,
        "outcome": "50% disease-free at 200 days (P = 0.002); every control progressed",
        "shape": "censored, which is what report 034's rule requires for closure",
        "shows": (
            "something supplied the activating arm of engulfment in canine lymphoma cells under "
            "brake release alone, so epsilon > 0 in this lineage as a matter of observation"
        ),
        "does_not_show": (
            "that the something is SLAMF7. SLAM family receptors were not tested in this work; "
            "the identification is read across from PMID 28424516, which is mouse and human"
        ),
        "slamf7_identified_in_canine_cells": False,
    }


def what_is_not_established() -> tuple[str, ...]:
    """The honest residue. Recorded so the mechanism is not mistaken for a canine measurement."""
    return (
        (
            "Canine SLAMF7 expression is not established on canine B-cell lymphoma or on canine "
            "macrophages. PMID 28424516 is mouse and human. A PubMed query for canine "
            "SLAMF7/CD319 returned no articles, so this is an absence of literature and not a "
            "negative finding -- which is why the load-bearing claim here is the narrower "
            "lineage-scope statement and not a canine expression claim."
        ),
        (
            "No fold-change for the haematopoietic/non-haematopoietic difference is quoted in "
            "PMID 28424516's abstract. The direction is stated; the magnitude is not. "
            "LINEAGE_FACTOR_SWEEP's ceiling of 10.0 is therefore a chosen bracket, and the sweep "
            "over it is labelled uninformative in sweep_lineage_factor's own docstring."
        ),
        (
            "Mac-1 (CD11b/CD18) surface expression on canine endoneurial macrophages is not "
            "established. The presence and renewal terms still rest on PMID 32284604's murine "
            "sciatic-nerve populations, as report 133 recorded."
        ),
        (
            "This report supplies a named mechanism for why epsilon > 0 in a haematopoietic "
            "lineage. It does not supply a value for epsilon. "
            "l8_clearance_mass_balance.required_relative_engulfability still requires 0.0769 at a "
            "16 h cycle and 0.2727 at 48 h, and those requirements are unmet."
        ),
        (
            "L6 remains PARTIAL and the programme remains NOT DURABLE. One term of the nerve arm "
            "is open -- brake release inside the compartment -- and no construct supplying it "
            "exists in any species."
        ),
    )


# ---------------------------------------------------------------------------
# Decision
# ---------------------------------------------------------------------------


def nerve_arm_terms_after_this_report() -> tuple[NerveArmTerm, ...]:
    """Report 133's six-term nerve arm, re-scored after reports 147, 148 and this one."""
    access = cd47_arm_cns_access()
    return (
        NerveArmTerm(
            term="an effector is present in the endoneurium",
            supplied=True,
            basis="PMID 32284604 / PMID 32322888: resident sciatic-nerve macrophage populations",
        ),
        NerveArmTerm(
            term="the effector is competent for receptor-directed phagocytosis",
            supplied=True,
            basis="PMID 29153611 (competence), PMID 28424516 (the activating receptor and its "
            "integrin partner are macrophage-expressed)",
        ),
        NerveArmTerm(
            term="the effector pool renews across the barrier",
            supplied=True,
            basis="PMID 32284604: monocyte-derived engraftment during injury",
        ),
        NerveArmTerm(
            term="the clearance rate clears the bar",
            supplied=True,
            basis=f"bracket floor 0.3304/day vs guarded bar {GUARDED_BAR_PER_DAY}/day, a "
            f"{margin_at_the_bracket_floor()['margin_at_the_floor']}x margin before any lineage "
            "advantage; the glioma reference understates a haematopoietic target (PMID 28424516)",
        ),
        NerveArmTerm(
            term="an activating signal is present on the target surface",
            supplied=True,
            basis="PMID 28424516: SLAMF7 is constitutive, homotypic and haematopoietic-restricted, "
            "so the glioma-derived deficit (PMID 30602457) is out of scope for this lineage; "
            "PMID 27856424's canine arm worked with no opsonin and no PS agent",
        ),
        NerveArmTerm(
            term="an opsonin is delivered to the endoneurium of a nerve trunk",
            supplied=True,
            basis="moot: no opsonin is required. Report 148 established the deficit is the brake, "
            "not the signal; report 147 confirmed the delivery term is genuinely shut but it no "
            "longer gates the arm",
        ),
        NerveArmTerm(
            term="the SIRPalpha brake is released inside the compartment",
            supplied=False,
            basis=f"cd47_arm.cns_access = {access} refuses a delivered antagonist, and report "
            "126's corollary forbids closing L6 by a delivery arm. The effector-side route "
            "(report 148's corrected third horn, verified coherent by report 149) is DEMONSTRATED "
            "in vivo in nerve by PMID 31883525 and lacks a translational vehicle -- report 154 "
            "corrects this module's earlier statement that it had no construct in any species",
        ),
    )


def decide_haematopoietic_activating_ligand() -> dict[str, object]:
    """Decide what this report moved, and what it did not."""
    terms = nerve_arm_terms_after_this_report()
    open_terms = tuple(t.term for t in terms if not t.supplied)
    absence = slamf7_is_absent_from_the_platform()
    routes = recognition_routes_after_slamf7()
    qualifying = tuple(
        r["route"] for r in routes if r["node_independent"] and r["in_situ"]
    )
    return {
        "terms_total": len(terms),
        "terms_supplied": len(terms) - len(open_terms),
        "terms_open": open_terms,
        "exactly_one_term_open": len(open_terms) == 1,
        "recognition_routes_enumerated": len(routes),
        "node_independent_and_in_situ": qualifying,
        "routes_needing_no_construct": (
            "constitutive homotypic activating ligand (SLAMF7 -> Mac-1 -> ITAM)",
        ),
        "slamf7_was_absent_from_the_platform": absence["absent_from_every_module"],
        "route_verdict": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the blocking premise. The in-compartment prophagocytic-signal deficit was quoted "
            "from a non-haematopoietic tumour and is not established for this lineage; the "
            "activating receptor PMID 28424516 reports is constitutive, homotypic and needs "
            "neither the eIF2alpha node nor a delivered molecule. Terms 5 and 6 of the nerve arm "
            "are supplied, and the rate term's transfer is shown to run toward understatement."
        ),
        "what_did_not_move": (
            "epsilon has no value, canine SLAMF7 expression is not established, and brake release "
            "inside the compartment remains the single open term. Report 154 corrects the clause "
            "that stood here: the effector-side mechanism IS demonstrated in vivo in nerve "
            "(PMID 31883525); what it lacks is a translational vehicle."
        ),
    }


@lru_cache(maxsize=1)
def haematopoietic_activating_ligand_claim() -> Claim:
    """The load-bearing claim: the quoted deficit is lineage-specific, not route-establishing."""
    decision = decide_haematopoietic_activating_ligand()
    absence = slamf7_is_absent_from_the_platform()
    return Claim(
        name="the in-compartment prophagocytic-signal deficit is lineage-specific",
        statement=(
            "The premise that blocked L6's in-compartment engulfment arm "
            "(l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL) is quoted from PMID 30602457, "
            "orthotopic T387 glioma -- a non-haematopoietic tumour. PMID 28424516 reports that "
            "macrophages are much more efficient at phagocytosis of haematopoietic than "
            "non-haematopoietic tumour cells under SIRPalpha-CD47 blockade, that the difference "
            "is strictly dependent on SLAM family receptors, and that it requires SLAMF7, "
            "expressed on macrophages and tumour targets and signalling through integrin Mac-1 "
            "and ITAMs independently of SAP. The deficit therefore holds in its own lineage and "
            "is not established for a haematopoietic route. The receptor had no mention in any of "
            f"{absence['modules_scanned']} modules of this package before this one. Terms 5 and 6 "
            f"of the nerve arm are consequently supplied, leaving {len(decision['terms_open'])} "
            "of 7 open: release of the SIRPalpha brake inside the compartment. This claim is "
            "about the SCOPE of a quoted deficit, not about canine SLAMF7 expression, which is "
            "not established."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 28424516 (Chen et al., Nature 2017) for the lineage difference and its "
                "cause; PMID 30602457 for the quoted deficit and its glioma reference; "
                "PMID 27856424 for the canine haematopoietic arm that worked without an opsonin"
            ),
            transfer_direction=(
                "mouse and human haematopoietic tumour cells -> canine B-cell lymphoma, at the "
                "level of LINEAGE ASSIGNMENT rather than of a rate; and glioma -> lymphoma for "
                "the deficit being refused, which is the transfer this claim withdraws"
            ),
            scope="population",
            note=(
                "The narrow form is deliberate. The broad claim -- that canine lymphoma expresses "
                "SLAMF7 and engages canine macrophage Mac-1 -- is NOT made: no canine SLAMF7 "
                "literature exists. What is claimed is that a deficit measured in a "
                "non-haematopoietic tumour does not establish a deficit in a haematopoietic one, "
                "which PMID 28424516 states directly. PMID 27856424's canine result is consistent "
                "with a constitutive activating ligand and does not identify it."
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "report-150", "scope-correction"),
    )
