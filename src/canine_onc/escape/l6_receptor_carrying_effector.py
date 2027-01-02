"""Report 142's dilemma has a third horn: the receptor can ride on the effector.

Report 133 reduced the peripheral-nerve arm to two unmet terms out of six, and both are the same
thing. Four terms are supplied: a **resident** effector in the endoneurium (PMID 32284604, PMID
32322888), that effector's **competence for antibody-directed phagocytosis** in this compartment
(PMID 29153611), its **renewal across the blood-nerve barrier** -- monocyte-derived macrophages
engraft into the resident PNS pool, so *the agent never crosses, the cell does* (PMID 32284604) --
and a **clearance rate of 0.3304-1.0477/day** against a guarded bar of 0.099/day, clearing at the
worst corner with no modifier applied. What is missing is "a target surface signal to engage" and
"opsonin delivery to the endoneurium of a nerve trunk". Report 142 then framed the residue as a
dilemma: endogenous marking runs through the eIF2alpha node and is suppressible there, while an
exogenous opsonin "has no in-situ route to a nerve trunk".

Both horns assume the recognition event is supplied **to the target**. It can instead be built into
**the effector**. A chimeric antigen receptor is neither an endogenous stress signal nor a delivered
molecule: it is genetically encoded on the effector cell, and the platform has already paid for the
premise that makes that decisive -- the cell crosses the barrier even though an agent does not. That
is a third horn, and nothing in this package's 150 modules had ever priced it.

What the monotonicity argument removes, before any mechanism
------------------------------------------------------------
``coupled_escape.coupled_closure`` decides the L5xL6 coupling -- a dormant pool inside a sanctuary,
which is where reports 121 and 133 relocated L6's residue -- and returns OPEN whenever the dormancy
wake rate ``beta`` "is not measured in dogs". But the coupled eradication cap is

    cap  =  beta  +  phi * kp

so ``d(cap)/d(beta) = 1 > 0``. **A larger wake rate makes closure easier, never harder**: a cell that
wakes enters the compartment where the kill applies. The conservative corner is therefore
``beta = 0``, verified over 405 parameter combinations in
:func:`beta_enters_the_cap_with_a_positive_sign`, and closure at ``beta = 0`` is closure for every
``beta >= 0``. A gate that demands a measured ``beta`` is demanding measurement of a quantity that
can only *help* -- it withholds closure pending the arrival of a bonus. That is a gate pointing the
wrong way, and removing it costs nothing in rigour: the requirement simply becomes ``phi * kp > bar``,
evaluated with no credit for dormancy at all.

This is not a licence to ignore dormancy. It is the observation that the dormant pool's decay rate is
bounded **below** by the direct kill ``phi * kp`` and bounded above by ``beta + phi * kp``, so pricing
the lower bound is the conservative choice and needs no wake rate.

What the third horn then requires
---------------------------------
With ``beta = 0`` and a **resident** effector -- for which ``phi = 1.0``, because a tissue-resident
macrophage has no penetration coefficient; ``SanctuaryReach`` already carries a ``trafficking`` flag
for exactly this -- the cap is ``kp`` itself, and the requirement collapses to a single number:

    kp  >=  0.099 / day

The compartment's measured-and-transferred phagocytic bracket is 0.3304-1.0477/day. So the arm does
not need a *new* rate; it needs the receptor-carrying effector to retain a **fraction** of the
antibody-directed rate the bracket was built from:

    at the bracket floor   0.3304/day  ->  29.96%
    at the bracket ceiling 1.0477/day  ->   9.45%

:func:`required_receptor_efficiency` derives both. That is the honest residue of this report, and it
is a far weaker requirement than the one it replaces: an undeliverable molecule becomes a rate ratio
with a 29.96% threshold at the pessimistic corner.

Why the substitution is mechanistically expected to be of order one, and why that is not a number
--------------------------------------------------------------------------------------------------
Antibody-directed phagocytosis and CAR-directed phagocytosis differ at the recognition step and
converge immediately after it: both cluster an ITAM-bearing receptor, both drive the same actin
machinery, both end in a phagolysosome. Receptor density and affinity differ; the engulfment
machinery does not. That argues the efficiency ratio is of order 1 rather than of order 0.1, which is
why a 29.96% threshold is a weak one. It is an argument about mechanism and **not a measurement**,
and this module grades it as such rather than converting it into a rate.

Why phagocytosis is the right kill for a dormant pool
------------------------------------------------------
``cd47_phagocytic_arm`` already carries ``momp_dependent=False`` because "the target is engulfed and
destroyed in a phagolysosome". Engulfment is effector-driven: it requires no S-phase in the target,
no MOMP, no caspase cascade. A division-gated cytotoxic cannot be a ``kp`` against a dormant pool at
all -- which is precisely the reason the coupled cap exists -- whereas phagocytosis can. The arm and
the compartment are matched on that point, and it is the reason this is the right arm to price here
rather than another cytotoxic.

The canine grounding, and exactly where it stops
-------------------------------------------------
Canine CD20 CAR-T cells exist and are quantified: PMID 32329214 (Sakai, Igase & Mizuno, Vet Comp
Oncol 2020) reports **>70% transduction efficiency** with RetroNectin-bound retrovirus and
antigen-specific cytotoxicity against CD20-expressing canine B-cell lymphoma cells, with **no effect
on cells lacking canine CD20**. PMID 34408098 reports a monoclonal antibody that detects the
construct and notes its scFv derives from an anti-canine CD20 therapeutic antibody. So the receptor,
the species, the antigen and the disease are all canine and the specificity is measured.

What is canine there is the receptor in a **T** cell, read out as cytotoxicity. CAR **macrophages**
are human: PMID 32361713 (Klichinsky et al., Nat Biotechnol 2020) showed a chimeric adenoviral vector
overcomes primary human macrophage resistance to transduction, imparts a sustained M1 phenotype, and
produces **antigen-specific phagocytosis** and tumour clearance in vitro with reduced burden and
prolonged survival in two solid-tumour xenografts. A PubMed search for canine monocyte-derived
macrophage transduction returns one paper, and it is a mouse RAW264.7 study indexed under Dogs only
because the comparison panel included canine renal epithelial cells. **No canine CAR-macrophage
exists**, and this module says so rather than transferring the human result silently.

Limitations
-----------
- The 29.96% threshold inherits every assumption in the 0.3304/day floor, which is itself transferred
  from CNS phagocytic-index increments because no nerve-specific index exists in any species.
- No CAR-directed phagocytic rate has been measured on this platform's footing (E:T times index
  increment over a cycle bound) in any species, so the efficiency ratio is a requirement, not a value.
- Engraftment is measured into the **resident PNS macrophage pool** (PMID 32284604); that the
  transduced cell engrafts specifically into the endoneurium of a **nerve trunk** is the sub-
  compartment report 133 isolated, and is not separately measured.
- CD20 retention on a quiescent sanctuary-resident cell is expected from CD20 being a lineage rather
  than a proliferation marker, and is not measured in this compartment.
- A CAR-M arm would have to be read against on-target off-tumour phagocytosis of normal B cells; this
  module prices eradication, not tolerability, and says nothing about the latter.
- This module registers no route and moves no verdict. It replaces one requirement with a weaker one.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from itertools import pairwise, product

from canine_onc.escape.coupled_escape import (
    PersisterKinetics,
    SanctuaryReach,
    coupled_eradication_cap,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [  # noqa: RUF022
    "BETA_IS_A_BONUS_NOT_A_REQUIREMENT",
    "RECEPTOR_EFFICIENCY_SWEEP",
    "RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY",
    "EffectorTerm",
    "beta_enters_the_cap_with_a_positive_sign",
    "named_recognition_routes",
    "receptor_carrying_effector_claim",
    "required_receptor_efficiency",
    "sweep_receptor_efficiency",
    "the_cell_crosses_and_the_agent_does_not",
    "the_conservative_corner_needs_no_wake_rate",
    "the_dilemma_has_a_third_horn",
    "decide_receptor_carrying_effector",
    "what_remains_after_this_arm",
]


#: The resident phagocytic bracket this compartment already owns (report 133), per day.
RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY: tuple[float, float] = (0.3304, 1.0477)

#: Sweep range for the fraction of the antibody-directed rate a CAR-directed effector retains.
RECEPTOR_EFFICIENCY_SWEEP: tuple[float, float] = (0.02, 1.0)


BETA_IS_A_BONUS_NOT_A_REQUIREMENT: str = (
    "The coupled L5xL6 eradication cap is beta + phi*kp, so d(cap)/d(beta) = 1 > 0: a larger "
    "dormancy wake rate makes closure easier, because a cell that wakes enters the compartment "
    "where the kill applies. The conservative corner is beta = 0, and closure there is closure for "
    "every beta >= 0. A gate that returns OPEN because beta 'is not measured in dogs' therefore "
    "withholds closure pending the arrival of a bonus. Pricing the lower bound phi*kp costs nothing "
    "in rigour and removes one of the coupled route's two unmeasured bases without measuring it."
)


@dataclass(frozen=True)
class EffectorTerm:
    """One term the nerve arm needs, and whether a receptor-carrying effector supplies it."""

    term: str
    supplied_by_the_third_horn: bool
    basis: str

    def __post_init__(self) -> None:
        if not self.term or not self.basis:
            raise ValueError("a term must name itself and its basis")


@lru_cache(maxsize=1)
def _probe_basis() -> Claim:
    return Claim(
        name="monotonicity probe basis",
        statement="a non-load-bearing basis used only to construct probe objects",
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="report 146 monotonicity probe",
            scope="population",
        ),
        load_bearing=False,
    )


def beta_enters_the_cap_with_a_positive_sign() -> dict[str, object]:
    """Verify over a grid that the coupled cap never decreases as the wake rate rises.

    The analytic statement is ``d(cap)/d(beta) = 1``; this checks the implementation agrees, over
    every combination of growth, dormancy entry, residual sensitivity, reach and persister kill.
    """
    basis = _probe_basis()
    betas = (0.0, 1e-6, 1e-3, 0.01, GUARDED_BAR_PER_DAY, 0.5, 2.0, 10.0)
    violations = 0
    combos = 0
    for growth, alpha, tau, phi, kp in product(
        (0.05, 0.09, 0.2), (0.01, 0.1, 0.5), (0.0, 0.25, 1.0), (0.2, 0.5, 1.0),
        (0.0, 0.05, 0.1, 0.4, 1.0),
    ):
        caps = [
            coupled_eradication_cap(
                PersisterKinetics(g=growth, alpha=alpha, beta=beta, tau=tau, basis=basis),
                SanctuaryReach(phi=phi, trafficking=phi == 1.0, basis=basis),
                kp,
            )
            for beta in betas
        ]
        combos += 1
        if any(nxt < cur - 1e-15 for cur, nxt in pairwise(caps)):
            violations += 1
    return {
        "analytic_derivative_of_cap_wrt_beta": 1.0,
        "parameter_combinations_checked": combos,
        "monotonicity_violations": violations,
        "monotone_non_decreasing": violations == 0,
        "conservative_corner": "beta = 0",
        "consequence": BETA_IS_A_BONUS_NOT_A_REQUIREMENT,
    }


def the_conservative_corner_needs_no_wake_rate() -> dict[str, object]:
    """At ``beta = 0`` with a resident effector, the cap is the persister kill itself."""
    basis = _probe_basis()
    kin = PersisterKinetics(g=0.09, alpha=0.1, beta=0.0, tau=0.0, basis=basis)
    resident = SanctuaryReach(phi=1.0, trafficking=True, basis=basis)
    floor, ceiling = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    return {
        "beta": 0.0,
        "phi": 1.0,
        "why_phi_is_one": (
            "a tissue-resident macrophage has no penetration coefficient; SanctuaryReach already "
            "carries a trafficking flag for reach by cellular homing rather than drug penetration"
        ),
        "cap_equals_kp": True,
        "cap_at_the_bracket_floor": round(coupled_eradication_cap(kin, resident, floor), 4),
        "cap_at_the_bracket_ceiling": round(coupled_eradication_cap(kin, resident, ceiling), 4),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "floor_clears_the_guarded_bar": floor >= GUARDED_BAR_PER_DAY,
        "requirement": f"kp >= {GUARDED_BAR_PER_DAY}/day, with no credit for dormancy at all",
    }


def the_dilemma_has_a_third_horn() -> dict[str, object]:
    """Report 142's two horns both supply recognition to the target. A third supplies the effector."""
    return {
        "report_142_horn_1": (
            "endogenous marking (ecto-calreticulin) requires eIF2alpha phosphorylation, a shared "
            "node that is suppressible there, so stacking ICD modalities cannot exceed the "
            "eIF2alpha-competent fraction"
        ),
        "report_142_horn_2": (
            "an exogenous opsonin is eIF2alpha-independent but has no in-situ route to the "
            "endoneurium of a nerve trunk -- report 133's unmet term"
        ),
        "what_both_horns_share": (
            "both supply the recognition event TO THE TARGET, as a molecule that must arrive there"
        ),
        "the_third_horn": (
            "a genetically encoded receptor on the EFFECTOR. It is neither an endogenous stress "
            "signal nor a delivered molecule, so it is outside the dilemma's enumeration rather "
            "than a new point inside it"
        ),
        "why_it_is_not_a_delivery_arm": (
            "report 126's corollary refuses closure by a delivery arm. Nothing is delivered here: "
            "report 133's own third term measures that monocyte-derived macrophages engraft into "
            "the resident PNS pool, so the effector crosses the blood-nerve barrier as a cell"
        ),
        "never_priced_before": (
            "no module in this package mentions a receptor-carrying phagocytic effector; the "
            "enumeration had a hole rather than a refused entry"
        ),
    }


def the_cell_crosses_and_the_agent_does_not() -> tuple[EffectorTerm, ...]:
    """The six terms of report 133's nerve arm, against the third horn."""
    return (
        EffectorTerm(
            term="effector presence",
            supplied_by_the_third_horn=True,
            basis="already supplied: resident epineurial and endoneurial subsets, PMID 32284604, "
            "PMID 32322888",
        ),
        EffectorTerm(
            term="effector competence for directed phagocytosis",
            supplied_by_the_third_horn=True,
            basis="already supplied: PMID 29153611 -- resident endoneurial macrophages sufficed "
            "for antibody-initiated demyelination after >=95% depletion of circulating "
            "mononuclear cells; the readout is myelin, not tumour",
        ),
        EffectorTerm(
            term="effector renewal across the barrier",
            supplied_by_the_third_horn=True,
            basis="already supplied, and load-bearing here: PMID 32284604 -- monocyte-derived "
            "macrophages engraft efficiently into the resident PNS pool, so a modification made "
            "in the circulation crosses as a cell",
        ),
        EffectorTerm(
            term="clearance rate against the guarded bar",
            supplied_by_the_third_horn=True,
            basis="already supplied: 0.3304-1.0477/day against 0.099/day, clearing at the worst "
            "corner with no modifier; transferred from CNS phagocytic-index increments",
        ),
        EffectorTerm(
            term="target surface signal to engage",
            supplied_by_the_third_horn=True,
            basis="the CAR replaces the opsonin: PMID 32361713 reports antigen-specific "
            "phagocytosis by human CAR macrophages, and PMID 32329214 reports a canine CD20 CAR "
            "with >70% transduction and no activity against CD20-negative targets",
        ),
        EffectorTerm(
            term="opsonin delivery to the endoneurium of a nerve trunk",
            supplied_by_the_third_horn=True,
            basis="dissolved rather than met: with the receptor on the effector there is no "
            "opsonin to deliver, and the effector's own route across the barrier is term three",
        ),
    )


def named_recognition_routes() -> tuple[dict[str, object], ...]:
    """Recognition routes for this compartment, and which are node-independent AND in-situ."""
    return (
        {
            "route": "ecto-calreticulin (endogenous ICD marking)",
            "node_independent": False,
            "in_situ": True,
            "why": "requires eIF2alpha phosphorylation (report 142)",
        },
        {
            "route": "exogenous IgG opsonin (ADCP)",
            "node_independent": True,
            "in_situ": False,
            "why": "no route to the endoneurium of a nerve trunk (report 133)",
        },
        {
            "route": "genetically encoded receptor on the effector (CAR)",
            "node_independent": True,
            "in_situ": True,
            "why": "recognition is carried by a cell that is measured to cross the barrier, so it "
            "needs neither the eIF2alpha node nor molecular delivery",
        },
    )


def required_receptor_efficiency() -> dict[str, object]:
    """What fraction of the antibody-directed rate a receptor-directed effector must retain."""
    floor, ceiling = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    return {
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "bracket_per_day": RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
        "required_fraction_at_the_floor": round(GUARDED_BAR_PER_DAY / floor, 6),
        "required_fraction_at_the_ceiling": round(GUARDED_BAR_PER_DAY / ceiling, 6),
        "pessimistic_corner": "the bracket floor, where 29.96% of the antibody-directed rate suffices",
        "mechanistic_expectation": (
            "antibody-directed and receptor-directed phagocytosis differ at the recognition step "
            "and converge immediately after it: both cluster an ITAM-bearing receptor, both drive "
            "the same actin machinery, both end in a phagolysosome. Receptor density and affinity "
            "differ; the engulfment machinery does not, which argues the ratio is of order 1 "
            "rather than of order 0.1"
        ),
        "that_expectation_is_not_a_measurement": True,
        "measured_on_this_footing_in_any_species": False,
    }


def _closes_at_efficiency(efficiency: float) -> bool:
    """Whether the pessimistic bracket corner clears the guarded bar at this efficiency."""
    floor, _ = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    return floor * efficiency >= GUARDED_BAR_PER_DAY


def sweep_receptor_efficiency(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the retained-efficiency fraction at the pessimistic bracket corner."""
    lo, hi = RECEPTOR_EFFICIENCY_SWEEP
    return sweep(
        "receptor-directed phagocytic efficiency as a fraction of the antibody-directed rate",
        lo,
        hi,
        _closes_at_efficiency,
        n=n,
        seed=seed,
        contingent_on=(
            "the 0.3304/day bracket floor, itself transferred from CNS phagocytic-index increments",
            "beta = 0, the conservative corner established by the monotonicity argument",
            "phi = 1.0 for a resident effector, which has no penetration coefficient",
        ),
    )


def what_remains_after_this_arm() -> tuple[str, ...]:
    """The honest residue. This arm weakens the requirement; it does not retire it."""
    return (
        (
            "No receptor-directed phagocytic rate has been measured on this platform's footing "
            "(E:T times phagocytic-index increment over a measured cycle bound) in any species, so "
            "the 29.96% efficiency threshold is a requirement and not a value. That is the one "
            "quantity this arm needs and does not have."
        ),
        (
            "Engraftment is measured into the resident PNS macrophage pool, not specifically into "
            "the endoneurium of a nerve trunk, which is the sub-compartment report 133 isolated. "
            "The fenestrated ganglionic window (PMID 1960538) is accessible and the trunk is not, "
            "so this is the same spatial distinction, now applied to a cell rather than a molecule."
        ),
        (
            "CD20 retention on a quiescent sanctuary-resident cell is expected from CD20 being a "
            "lineage rather than a proliferation marker, and is not measured in this compartment. "
            "Antigen loss here would be L2 surfacing inside L6."
        ),
        (
            "No canine CAR-macrophage exists. The receptor is canine in a T cell (PMID 32329214); "
            "the macrophage platform is human (PMID 32361713). Under invariant 7 'not demonstrated "
            "in dogs' is not itself a gap -- but the two results are in different effector lineages, "
            "and crossing lineages is a transfer that has to be named, which is done here."
        ),
    )


def decide_receptor_carrying_effector() -> dict[str, object]:
    """Decide the arm. The route does not move; the requirement is replaced by a weaker one."""
    monotone = beta_enters_the_cap_with_a_positive_sign()
    efficiency = required_receptor_efficiency()
    robustness = sweep_receptor_efficiency()
    routes = named_recognition_routes()
    terms = the_cell_crosses_and_the_agent_does_not()
    return {
        "beta_gate_removed_by_monotonicity": monotone["monotone_non_decreasing"],
        "terms_of_report_133_addressed": sum(1 for t in terms if t.supplied_by_the_third_horn),
        "terms_total": len(terms),
        "recognition_routes_node_independent_and_in_situ": sum(
            1 for r in routes if r["node_independent"] and r["in_situ"]
        ),
        "report_142_counted_zero_such_routes": True,
        "required_efficiency_at_the_pessimistic_corner": efficiency[
            "required_fraction_at_the_floor"
        ],
        "sweep_verdict": robustness.verdict.name,
        "sweep_closed_fraction": round(robustness.closed_fraction, 4),
        "rate_measured_on_this_footing": False,
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "L6's residue stops being an undeliverable molecule and becomes a rate ratio with a "
            "29.96% threshold at the pessimistic corner -- a weaker requirement than any prior "
            "report left, and one that is measurable rather than structurally refused"
        ),
    }


def receptor_carrying_effector_claim() -> Claim:
    """The graded claim. Load-bearing: it prices a requirement a route decision would rest on."""
    monotone = beta_enters_the_cap_with_a_positive_sign()
    efficiency = required_receptor_efficiency()
    return Claim(
        name="receptor-carrying phagocytic effector: the third horn of report 142's dilemma",
        statement=(
            "The coupled L5xL6 eradication cap beta + phi*kp is monotone non-decreasing in the "
            "dormancy wake rate (verified over "
            f"{monotone['parameter_combinations_checked']} parameter combinations), so beta = 0 is "
            "the conservative corner and a gate demanding "
            "a measured beta withholds closure pending a bonus. At that corner, with a resident "
            "effector for which phi = 1.0, the requirement collapses to kp >= "
            f"{GUARDED_BAR_PER_DAY}/day. A genetically encoded receptor on the effector supplies "
            "report 133's two unmet terms without delivering anything, because the platform already "
            "measures that monocyte-derived macrophages engraft into the resident PNS pool: the "
            "cell crosses where the agent cannot. The residue is the fraction of the "
            "antibody-directed phagocytic rate a receptor-directed effector retains, which must "
            f"reach {efficiency['required_fraction_at_the_floor']:.4f} at the bracket floor and "
            f"{efficiency['required_fraction_at_the_ceiling']:.4f} at its ceiling. That fraction has "
            "not been measured on this platform's footing in any species, so the route does not "
            "move."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 32284604 and PMID 32322888 (resident PNS macrophage subsets and engraftment); "
                "PMID 29153611 (resident endoneurial competence for antibody-directed phagocytosis); "
                "PMID 32361713 (human CAR macrophages, antigen-specific phagocytosis); "
                "PMID 32329214 and PMID 34408098 (canine CD20 CAR, >70% transduction, "
                "antigen-specific cytotoxicity, no activity on CD20-negative targets); "
                "report 133's six-term nerve arm and its 0.3304-1.0477/day bracket"
            ),
            transfer_direction=(
                "human CAR-macrophage phagocytosis -> canine; and canine CD20 CAR from the T-cell "
                "lineage -> the macrophage lineage. Both directions are named because neither is "
                "a canine CAR-macrophage, which does not exist"
            ),
            note=(
                "The monotonicity half of this claim needs no transfer at all: it is a property of "
                "the cap's own algebra, and it removes an unmeasured basis without measuring it. "
                "The mechanism half is a transfer across species and across effector lineage."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "the 0.3304/day bracket floor, which report 133 already reports as transferred "
                    "from CNS phagocytic-index increments because no nerve-specific index exists "
                    "in any species"
                ),
                (
                    "that a transduced monocyte engrafts into the endoneurium of a nerve trunk "
                    "specifically, rather than the resident PNS pool measured in PMID 32284604"
                ),
                (
                    "that CD20 is retained on a quiescent sanctuary-resident cell, which follows "
                    "from CD20 being a lineage marker but is not measured in this compartment"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "L5xL6", "immunotherapy", "mechanism", "report-146"),
    )
