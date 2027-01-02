"""L6: the cationising chemistry and the load-bearing bonds are on different molecules.

Report 247. Answers the pivot report 246 opened, and answers it with structure rather than an
assay.

Report 246 refused L6's closure on a molecule-class transfer: PMID 8627316's 111-349x permeability
enhancement was measured on **generic human IgG** and is applied to a **functional blocking
antibody** whose antigen binding after covalent modification was never assayed. It converted the
requirement into one number -- at least 93.47 % retained blocking activity, a 6.53 % tolerance --
and stopped there.

That pivot rests on a propagation choice report 246 did not examine. It treated retained activity
as a linear coefficient on delivered penetration, which is the right model only if modification
INACTIVATES a molecule outright. Cationisation does not inactivate; it converts superficial
carboxyl groups into extended primary amines (PMID 11833458). What that does to a binding interface
is remove whatever each modified carboxylate contributed -- an **affinity shift**, which enters this
arm through ``blocked_fraction_at`` and therefore **saturates**.

:mod:`l6_penetration_threshold` already said so, in ``THE_BLOCKER_WAS_NOT_BINARY``: abolishing
binding "requires modifying a carboxylate inside the contact interface -- a **stoichiometric
question**". It named the question at report 211 and did not count. This module counts.

What the count is
-----------------
The package already owns the contact interface. :mod:`l6_interface_resolution` computed it at a
4.5 A heavy-atom cutoff from three crystal forms of the human CD47-SIRPalpha complex and
identified eight cross-interface ion pairs, each scored on both sides for survival in dog. Split
those eight by **which side carries the carboxylate**:

* **six** are anchored on a **CD47** carboxylate, paired to a SIRPalpha lysine, arginine or
  histidine. Cationising the administered protein cannot touch them: the carboxylate is on the
  target cell, not on the drug;
* **two** are anchored on a **SIRPalpha** carboxylate -- (84, 24) and (130, 57) in UniProt
  numbering -- and are the only ones the chemistry can reach;
* of those two, **(84, 24) does not form against canine CD47 at all**: the package's own
  ``salt_bridge_survival`` records canine CD47 position 24 as isoleucine where human carries
  lysine, and scores the pair LOST.

So against the canine target the administered protein presents **exactly one** cationisation-
vulnerable ion pair out of seven that form: Asp130 to canine Lys57, canine-preserved on the target
side. That is the stoichiometry report 211 asked for.

The engineered agent is the favourable case, not the unfavourable one
---------------------------------------------------------------------
The arm is not wild-type SIRPalpha. It is CV1-hIgG4, an affinity-matured variant. Reading a
deposited complex of a sibling variant from the same directed-evolution campaign -- ``4KJY``,
"Complex of high-affinity SIRPa variant FD6 with CD47", both crystallographic copies -- the
SIRPalpha-side interface carries **one** aspartate or glutamate where wild-type ``2JJS`` carries
three, and makes **one** SIRPalpha-side ion pair where wild type makes two. Affinity maturation
against CD47's acidic face selected basic residues onto the administered side: five of the six
charged interface residues in FD6 are arginine or lysine. The engineered interface is therefore
**less** exposed to carboxyl chemistry than the wild-type interface the package had been reasoning
about, and the bound of one vulnerable pair holds whichever of the two the agent resembles -- wild
type contributes two, one of which canine CD47 refuses.

The worst case needs no modification extent
-------------------------------------------
Report 246's pivot needed the extent of modification, which nothing in the package owns and which
a sweep between invented bounds would have manufactured (report 197's defect class). It is not
needed. Price the **complete** loss of the one reachable bond -- every molecule, every copy -- at
the top of the package's own stipulated per-bridge energy, and the arm still clears. Taking
:mod:`l6_interface_resolution`'s own 0.5-2.0 kcal/mol stipulation and body temperature, one lost
bond degrades the measured canine antagonism constant (2.92 nM, PMID 27856424) by 2.25x to 25.66x,
i.e. to 6.57-74.93 nM. Feeding that through this arm's own dose arithmetic at the 111x delivery
the corner spends, the required dose moves from **15.6710 mg/kg** to **18.5598 mg/kg** against a
tolerated ceiling of **30 mg/kg**: a cost of **2.8887 mg/kg**, leaving **11.4402 mg/kg** spare.
The ceiling is first reached at a total **2.9675 kcal/mol**, which is **1.4838x** the top of the
stipulation for a single bond.

The reason the cost is small is in the arithmetic and not in the stipulation: at 111x delivery the
free-target term is 5.63 nM against an erythrocyte CD47 sink of 747.24 nM, so the dose is sink-
dominated and an affinity shift moves the smaller of two addends.

What this does not do
---------------------
It sets no clearance value and moves no route; see :func:`decide_the_chemistry_reach`. It also
reports the corner that fails: **two** lost bonds at the top of the stipulation (4.0 kcal/mol
total) require 92.69 mg/kg and breach the ceiling. The structures put the second bond outside the
chemistry's reach against canine CD47, but that is a structural inference about one substitution,
not a measurement on the modified molecule, and it is load-bearing.

Credit
------
The interface, the eight ion pairs, their canine survival and the per-bridge energy stipulation are
:mod:`l6_interface_resolution`'s (reports 176-190). The antagonism constant is
:mod:`l6_measured_blockade_constant`'s (report 152, PMID 27856424). The blocked-share requirement,
the erythrocyte sink, the distribution volume and the tolerated ceiling are
:mod:`l6_dose_to_compartment`'s. The 111x delivery and the surviving corner are
:mod:`l6_penetration_threshold`'s (report 211). The molecule-class defect and the pivot are report
246's. New here: the 4KJY census, the carboxylate-side split of the eight pairs, and the dose
arithmetic under complete loss. ``scripts/derive_interface_ion_pairs.py`` regenerates the 4KJY
census from the deposited coordinates.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_dose_to_compartment import (
    CD47_COPIES_SWEEP_PER_CELL,
    ERYTHROCYTE_COUNT_SWEEP_PER_L,
    MOLECULAR_WEIGHT_BRACKET_KDA,
    TOLERATED_DOSE_CEILING_MG_PER_KG,
    VOLUME_SWEEP_ML_PER_KG,
    dose_required_mg_per_kg,
    erythrocyte_cd47_sink_nm,
)
from canine_onc.escape.l6_interface_resolution import (
    CD47_SIRPA_INTERFACE_CUTOFF_ANGSTROM,
    KCAL_PER_SALT_BRIDGE_STIPULATED,
    affinity_shift_from_lost_bridges,
    salt_bridge_survival,
)
from canine_onc.escape.l6_measured_blockade_constant import (
    CANINE_BLOCKADE_IC50_NM,
    required_blocked_fraction,
)
from canine_onc.escape.l6_penetration_threshold import delivered_penetration, the_surviving_corner
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "ACIDIC_ONE_LETTER_CODES",
    "BASIC_ONE_LETTER_CODES",
    "CD47_COMPLEX_FORMS_READ",
    "ENGINEERED_VARIANT_CENSUS",
    "ION_PAIR_DISTANCE_CUTOFF_ANGSTROM",
    "REPORT_246_PROPAGATED_THE_LOSS_THE_WRONG_WAY",
    "THE_AFFINITY_MATURED_INTERFACE_IS_BASIC_ON_THE_ADMINISTERED_SIDE",
    "THE_STOICHIOMETRIC_QUESTION_REPORT_211_NAMED",
    "THE_TWO_BOND_CORNER_IS_REPORTED_NOT_HIDDEN",
    "THE_WORST_CASE_NEEDS_NO_EXTENT",
    "WILD_TYPE_CENSUS",
    "BondReach",
    "blockade_constant_after_losing_nm",
    "chemistry_reach_claim",
    "decide_the_chemistry_reach",
    "dose_after_losing_mg_per_kg",
    "monte_carlo_the_stipulated_bond_energy",
    "report_246s_pivot_is_answered_without_an_extent",
    "the_bonds_the_chemistry_can_reach",
    "the_energy_at_the_dose_ceiling",
    "the_engineered_interface_dropped_two_carboxylates",
    "the_substrate_census",
    "the_two_bond_corner_fails",
    "the_worst_case_corner",
    "what_the_structures_do_not_establish",
]

ACIDIC_ONE_LETTER_CODES: tuple[str, ...] = ("D", "E")
BASIC_ONE_LETTER_CODES: tuple[str, ...] = ("K", "R", "H")

ION_PAIR_DISTANCE_CUTOFF_ANGSTROM: float = 4.0

CD47_COMPLEX_FORMS_READ: tuple[tuple[str, str, int], ...] = (
    ("2JJS", "human CD47 with wild-type human SIRPalpha", 2),
    ("4KJY", "human CD47 with high-affinity SIRPalpha variant FD6", 2),
)

# Census computed at this report from the deposited coordinates, at the interface cutoff
# l6_interface_resolution already uses (4.5 A heavy atom) with ion pairs at 4.0 A between a
# carboxylate oxygen and a basic nitrogen. Chain numbering is the construct's; UniProt numbering is
# the construct number plus 30 for SIRPalpha and plus 18 for CD47, the offsets that reproduce
# l6_interface_resolution's interface position list exactly. Regenerate with
# scripts/derive_interface_ion_pairs.py.
WILD_TYPE_CENSUS: tuple[tuple[str, int], ...] = (
    ("interface residues", 22),
    ("SIRPalpha-side interface carboxylates", 3),
    ("SIRPalpha-side interface basic residues", 6),
    ("ion pairs with the carboxylate on SIRPalpha", 2),
    ("ion pairs with the carboxylate on CD47", 6),
)
ENGINEERED_VARIANT_CENSUS: tuple[tuple[str, int], ...] = (
    ("interface residues", 22),
    ("SIRPalpha-side interface carboxylates", 1),
    ("SIRPalpha-side interface basic residues", 5),
    ("ion pairs with the carboxylate on SIRPalpha", 1),
    ("ion pairs with the carboxylate on CD47", 6),
)

THE_STOICHIOMETRIC_QUESTION_REPORT_211_NAMED: str = (
    "l6_penetration_threshold's THE_BLOCKER_WAS_NOT_BINARY states that abolishing binding "
    "'requires modifying a carboxylate inside the contact interface -- a stoichiometric question'. "
    "Report 211 named it and did not count. The count is two reachable ion pairs in the human "
    "complex and ONE against canine CD47, out of seven that form, because the other six are "
    "anchored on a CD47 carboxylate that cationising the administered protein cannot reach and the "
    "seventh does not form against canine CD47 at all."
)

THE_AFFINITY_MATURED_INTERFACE_IS_BASIC_ON_THE_ADMINISTERED_SIDE: str = (
    "The arm is an affinity-matured SIRPalpha variant, not wild-type SIRPalpha. In both "
    "crystallographic copies of 4KJY -- a sibling variant from the same campaign -- the "
    "SIRPalpha-side interface carries one acidic residue where wild-type 2JJS carries three, and "
    "five of its six charged interface residues are arginine or lysine. Selection for "
    "complementarity to CD47's acidic face put basic residues on the administered side, so the "
    "engineered agent is LESS exposed to carboxyl chemistry than the wild-type protein the package "
    "had been reasoning about. The bound of one vulnerable pair holds either way."
)

REPORT_246_PROPAGATED_THE_LOSS_THE_WRONG_WAY: str = (
    "Report 246 treated retained blocking activity as a linear coefficient on delivered "
    "penetration, which is the model for OUTRIGHT INACTIVATION. Cationisation converts superficial "
    "carboxyl groups to primary amines (PMID 11833458); at a binding interface that is an AFFINITY "
    "SHIFT, which enters this arm through blocked_fraction_at and saturates. Report 246's 93.47 % "
    "threshold is therefore a requirement on the wrong quantity. Its arithmetic stands and its "
    "refusal was correctly grounded in the molecule-class transfer; the propagation is corrected "
    "here, in the favourable direction, which is why this report and not report 246 prices it."
)

THE_WORST_CASE_NEEDS_NO_EXTENT: str = (
    "The extent of modification is not owned and a sweep between invented bounds would have "
    "manufactured it (report 197). It is not needed: price the COMPLETE loss of the one reachable "
    "bond, in every molecule, at the top of l6_interface_resolution's own 0.5-2.0 kcal/mol "
    "stipulation. The required dose moves from 15.6710 to 18.5598 mg/kg against a 30 mg/kg "
    "tolerated ceiling, because at 111x delivery the free-target term is 5.63 nM against a 747.24 "
    "nM erythrocyte CD47 sink and the dose is sink-dominated."
)

THE_TWO_BOND_CORNER_IS_REPORTED_NOT_HIDDEN: str = (
    "Two lost bonds at the top of the stipulation total 4.0 kcal/mol, degrade the constant 658-fold "
    "and require 92.69 mg/kg, which breaches the ceiling. The structures put the second bond "
    "outside the chemistry's reach against canine CD47 -- canine CD47 position 24 is isoleucine "
    "where human carries the lysine the pair needs, which the package's own salt_bridge_survival "
    "already scores LOST -- but that is a structural inference about one substitution in an "
    "unreviewed canine annotation, not a measurement on the modified molecule, and this report "
    "states it as load-bearing."
)


@dataclass(frozen=True)
class BondReach:
    """One cross-interface ion pair, classified by whether the drug's chemistry can reach it."""

    sirpa_position: int
    cd47_position: int
    sirpa_human: str
    cd47_human: str
    cd47_canine: str
    survival_verdict: str

    def __post_init__(self) -> None:
        for field_name in ("sirpa_human", "cd47_human", "cd47_canine"):
            value = getattr(self, field_name)
            if len(value) != 1:
                raise ValueError(
                    f"{field_name} must be a single one-letter code or a gap marker; "
                    f"got {value!r}"
                )

    @property
    def carboxylate_side(self) -> str:
        """Which molecule carries the carboxylate of this ion pair."""
        if self.sirpa_human in ACIDIC_ONE_LETTER_CODES:
            return "SIRPalpha"
        return "CD47"

    @property
    def is_cationisation_substrate(self) -> bool:
        """Cationisation modifies the ADMINISTERED protein, so only SIRPalpha-side pairs."""
        return self.carboxylate_side == "SIRPalpha"

    @property
    def forms_against_canine_cd47(self) -> bool:
        """A SIRPalpha-side pair needs a basic canine partner; a CD47-side pair needs an acidic one."""
        if self.is_cationisation_substrate:
            return self.cd47_canine in BASIC_ONE_LETTER_CODES
        return self.cd47_canine in ACIDIC_ONE_LETTER_CODES

    @property
    def the_chemistry_can_reach_it(self) -> bool:
        """Reachable only if it is a substrate AND it exists against the canine target."""
        return self.is_cationisation_substrate and self.forms_against_canine_cd47


def the_bonds_the_chemistry_can_reach() -> tuple[BondReach, ...]:
    """Every cross-interface ion pair the package owns, classified by carboxylate side."""
    rows: list[BondReach] = []
    for verdict in salt_bridge_survival()["verdicts"]:  # type: ignore[index]
        rows.append(
            BondReach(
                sirpa_position=verdict.sirpa_position,
                cd47_position=verdict.cd47_position,
                sirpa_human=verdict.sirpa_human,
                cd47_human=verdict.cd47_human,
                cd47_canine=verdict.cd47_canine,
                survival_verdict=verdict.verdict,
            )
        )
    return tuple(rows)


def the_substrate_census() -> dict[str, object]:
    """Split the owned ion pairs by carboxylate side and by survival against canine CD47."""
    bonds = the_bonds_the_chemistry_can_reach()
    substrates = tuple(b for b in bonds if b.is_cationisation_substrate)
    reachable = tuple(b for b in bonds if b.the_chemistry_can_reach_it)
    forming = tuple(b for b in bonds if b.forms_against_canine_cd47)
    return {
        "interface_cutoff_angstrom": CD47_SIRPA_INTERFACE_CUTOFF_ANGSTROM,
        "ion_pair_cutoff_angstrom": ION_PAIR_DISTANCE_CUTOFF_ANGSTROM,
        "n_ion_pairs": len(bonds),
        "n_carboxylate_on_cd47": len(bonds) - len(substrates),
        "n_carboxylate_on_sirpa": len(substrates),
        "n_forming_against_canine_cd47": len(forming),
        "n_the_chemistry_can_reach": len(reachable),
        "reachable": tuple((b.sirpa_position, b.cd47_position) for b in reachable),
        "substrate_but_absent_in_dog": tuple(
            (b.sirpa_position, b.cd47_position)
            for b in substrates
            if not b.forms_against_canine_cd47
        ),
        "why_the_six_are_out_of_reach": (
            "their carboxylate is on CD47, i.e. on the target cell; cationisation modifies the "
            "administered protein"
        ),
    }


def the_engineered_interface_dropped_two_carboxylates() -> dict[str, object]:
    """The 4KJY census beside the 2JJS census, both read at this report."""
    wild = dict(WILD_TYPE_CENSUS)
    engineered = dict(ENGINEERED_VARIANT_CENSUS)
    key = "SIRPalpha-side interface carboxylates"
    pair_key = "ion pairs with the carboxylate on SIRPalpha"
    return {
        "forms_read": CD47_COMPLEX_FORMS_READ,
        "wild_type": WILD_TYPE_CENSUS,
        "engineered_variant": ENGINEERED_VARIANT_CENSUS,
        "carboxylates_dropped": wild[key] - engineered[key],
        "reachable_pairs_dropped": wild[pair_key] - engineered[pair_key],
        "engineered_is_the_favourable_case": engineered[pair_key] <= wild[pair_key],
        "note": (
            "both crystallographic copies of each form agree; the engineered variant is a sibling "
            "of the administered agent from the same campaign, not the agent itself, which is "
            "declared as a transfer on the claim"
        ),
    }


def blockade_constant_after_losing_nm(energy_kcal: float) -> float:
    """The measured canine antagonism constant, degraded by a total interface energy loss."""
    if energy_kcal < 0.0:
        raise ValueError("an energy loss is not negative")
    return CANINE_BLOCKADE_IC50_NM * affinity_shift_from_lost_bridges(1.0, energy_kcal)


def _sink_nm() -> float:
    return erythrocyte_cd47_sink_nm(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[1], CD47_COPIES_SWEEP_PER_CELL[1]
    )


def dose_after_losing_mg_per_kg(energy_kcal: float) -> float:
    """Dose required at the corner's 111x delivery after losing ``energy_kcal`` of interface energy.

    Every input but the energy is imported from its owner at its demanding corner: the blocked
    share from :mod:`l6_measured_blockade_constant`, the sink, molecular weight, volume and ceiling
    from :mod:`l6_dose_to_compartment`, the delivery from :mod:`l6_penetration_threshold`.
    """
    blocked = required_blocked_fraction()
    constant = blockade_constant_after_losing_nm(energy_kcal)
    compartment_nm = constant * blocked / (1.0 - blocked)
    reach = delivered_penetration(float(the_surviving_corner()["multiplier"]))
    total_nm = compartment_nm / reach + _sink_nm()
    return dose_required_mg_per_kg(
        total_nm, MOLECULAR_WEIGHT_BRACKET_KDA()[1], VOLUME_SWEEP_ML_PER_KG[1]
    )


def the_energy_at_the_dose_ceiling(*, iterations: int = 300) -> float:
    """Total interface energy loss at which the tolerated dose ceiling is first reached."""
    low, high = 0.0, 60.0
    for _ in range(iterations):
        mid = 0.5 * (low + high)
        if dose_after_losing_mg_per_kg(mid) <= TOLERATED_DOSE_CEILING_MG_PER_KG:
            low = mid
        else:
            high = mid
    return low


def the_worst_case_corner() -> dict[str, object]:
    """Complete loss of the one reachable bond at the top of the stipulated per-bond energy."""
    top = KCAL_PER_SALT_BRIDGE_STIPULATED[1]
    bottom = KCAL_PER_SALT_BRIDGE_STIPULATED[0]
    intact = dose_after_losing_mg_per_kg(0.0)
    worst = dose_after_losing_mg_per_kg(top)
    gentle = dose_after_losing_mg_per_kg(bottom)
    ceiling_at = the_energy_at_the_dose_ceiling()
    return {
        "n_bonds_the_chemistry_can_reach": int(
            the_substrate_census()["n_the_chemistry_can_reach"]  # type: ignore[arg-type]
        ),
        "stipulated_bond_energy_kcal": KCAL_PER_SALT_BRIDGE_STIPULATED,
        "constant_intact_nm": CANINE_BLOCKADE_IC50_NM,
        "constant_at_the_gentle_end_nm": blockade_constant_after_losing_nm(bottom),
        "constant_at_the_top_nm": blockade_constant_after_losing_nm(top),
        "dose_intact_mg_per_kg": intact,
        "dose_at_the_gentle_end_mg_per_kg": gentle,
        "dose_at_the_top_mg_per_kg": worst,
        "tolerated_ceiling_mg_per_kg": TOLERATED_DOSE_CEILING_MG_PER_KG,
        "cost_of_the_loss_mg_per_kg": worst - intact,
        "spare_under_the_ceiling_mg_per_kg": TOLERATED_DOSE_CEILING_MG_PER_KG - worst,
        "energy_at_the_ceiling_kcal": ceiling_at,
        "headroom_over_the_stipulation": ceiling_at / top,
        "complete_loss_clears_the_ceiling": worst <= TOLERATED_DOSE_CEILING_MG_PER_KG,
        "no_modification_extent_is_used": True,
    }


def the_two_bond_corner_fails() -> dict[str, object]:
    """The corner this report does not clear, stated rather than omitted."""
    top = KCAL_PER_SALT_BRIDGE_STIPULATED[1]
    two = dose_after_losing_mg_per_kg(2.0 * top)
    return {
        "n_bonds": 2,
        "total_energy_kcal": 2.0 * top,
        "constant_nm": blockade_constant_after_losing_nm(2.0 * top),
        "dose_mg_per_kg": two,
        "tolerated_ceiling_mg_per_kg": TOLERATED_DOSE_CEILING_MG_PER_KG,
        "clears_the_ceiling": two <= TOLERATED_DOSE_CEILING_MG_PER_KG,
        "what_keeps_it_out_of_reach": (
            "canine CD47 position 24 is isoleucine where human carries the lysine the (84, 24) "
            "pair needs; salt_bridge_survival already scores that pair LOST, and the engineered "
            "variant does not present its SIRPalpha glutamate at the interface at all"
        ),
        "this_is_load_bearing": True,
    }


def monte_carlo_the_stipulated_bond_energy(
    *, draws: int = 20000, seed: int = 247
) -> dict[str, object]:
    """Draw the per-bond energy across its stipulated span and count ceiling clearance.

    The span is :mod:`l6_interface_resolution`'s own stipulation, not a bound invented here, and
    the number of reachable bonds is computed rather than drawn. Both the one-bond case (what the
    structures support) and the two-bond case (the adversarial corner) are counted.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    low, high = KCAL_PER_SALT_BRIDGE_STIPULATED
    rng = random.Random(seed)
    one_clear = 0
    two_clear = 0
    worst_one = 0.0
    for _ in range(draws):
        energy = rng.uniform(low, high)
        dose_one = dose_after_losing_mg_per_kg(energy)
        if dose_one <= TOLERATED_DOSE_CEILING_MG_PER_KG:
            one_clear += 1
        worst_one = max(worst_one, dose_one)
        if dose_after_losing_mg_per_kg(2.0 * energy) <= TOLERATED_DOSE_CEILING_MG_PER_KG:
            two_clear += 1
    return {
        "draws": draws,
        "seed": seed,
        "span_kcal": KCAL_PER_SALT_BRIDGE_STIPULATED,
        "one_bond_clearing": one_clear,
        "one_bond_clearing_share_of_draws": one_clear / draws,
        "two_bond_clearing": two_clear,
        "two_bond_clearing_share_of_draws": two_clear / draws,
        "worst_one_bond_dose_mg_per_kg": worst_one,
        "one_bond_clears_everywhere": one_clear == draws,
    }


def report_246s_pivot_is_answered_without_an_extent() -> dict[str, object]:
    """Report 246's pivot, re-posed on the mechanism and answered from structure."""
    worst = the_worst_case_corner()
    census = the_substrate_census()
    return {
        "report_246s_quantity": "retained blocking activity, as a linear coefficient",
        "the_mechanism_quantity": "interface energy lost, entering through blocked_fraction_at",
        "why_the_propagation_differs": REPORT_246_PROPAGATED_THE_LOSS_THE_WRONG_WAY,
        "n_bonds_the_chemistry_can_reach": census["n_the_chemistry_can_reach"],
        "complete_loss_is_priced": True,
        "complete_loss_clears_the_ceiling": worst["complete_loss_clears_the_ceiling"],
        "an_extent_of_modification_was_needed": False,
        "an_assay_was_needed": False,
        "the_two_bond_corner_fails": not bool(the_two_bond_corner_fails()["clears_the_ceiling"]),
    }


def chemistry_reach_claim() -> Claim:
    """The load-bearing claim, with its grade and every transfer declared."""
    return Claim(
        name="the_cationising_chemistry_reaches_one_bond",
        statement=(
            "Cationisation modifies superficial carboxyl groups of the ADMINISTERED protein (PMID "
            "11833458). Of the eight cross-interface ion pairs the package owns at the "
            "CD47-SIRPalpha contact, six are anchored on a CD47 carboxylate and are therefore out "
            "of the chemistry's reach, and of the two anchored on a SIRPalpha carboxylate one does "
            "not form against canine CD47. Pricing the COMPLETE loss of the single reachable bond "
            "at the top of the package's own 0.5-2.0 kcal/mol stipulation moves the required dose "
            "from 15.6710 to 18.5598 mg/kg against a 30 mg/kg tolerated ceiling, so the "
            "requirement report 246 converted into a retained-activity threshold is met without "
            "owning any modification extent. Two lost bonds at the top of the stipulation would "
            "breach the ceiling."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_interface_resolution (PDB 2JJS, 2JJT, 4CMM; eight ion pairs; canine survival; "
                "0.5-2.0 kcal/mol stipulation), PDB 4KJY read at this report, PMID 27856424 "
                "(canine CD47 antagonism IC50 2.92 nM), PMID 11833458 (the chemistry's substrate), "
                "l6_dose_to_compartment (sink, volume, ceiling), l6_penetration_threshold (111x)"
            ),
            note=(
                "the per-bond energy is STIPULATED, not measured; the conclusion survives to "
                "2.9675 kcal/mol, 1.4838x the stipulation's top. Non-interface carboxylates are "
                "modified too and their effect on folding and stability is not modelled."
            ),
            transfer_direction="human structural complex and rat chemistry to the canine target",
            scope="population",
            stipulated_inputs=(
                "per-ion-pair free energy 0.5-2.0 kcal/mol, l6_interface_resolution's own",
                "the administered agent resembles the sibling variant whose complex was read",
                "ion-pair geometry at 4.0 A between a carboxylate oxygen and a basic nitrogen",
            ),
        ),
        load_bearing=True,
        tags=("L6", "blockade", "structure", "report-247"),
    )


def what_the_structures_do_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits."""
    return (
        ("No modified molecule was measured. This prices the loss the structures permit; it does "
        "not report an assay on polyamine-modified CV1-hIgG4."),
        ("The per-ion-pair energy is a stipulation the package already carried, not a measurement. "
        "The conclusion survives a 1.4838x overshoot of its top, and no further."),
        ("The complex read for the engineered interface is a sibling variant from the same "
        "directed-evolution campaign, not the administered agent. The one-bond bound holds for "
        "wild type as well, which is why the transfer is not load-bearing for the count."),
        ("Cationisation modifies non-interface carboxylates too. Folding, stability, aggregation "
        "and immunogenicity after modification are not modelled anywhere in this package."),
        ("The canine residue assignments come from unreviewed automatic annotations, as "
        "l6_interface_resolution already records. The (84, 24) pair's absence in dog rests on one "
        "such assignment and is load-bearing for the two-bond corner."),
        ("The interface carries a third SIRPalpha carboxylate that makes no ion pair in either form "
        "read. It is priced at nothing here. If it contributes non-ionic binding energy the count "
        "is two, which is the corner that fails."),
        ("Nothing here touches delivery. The 111x enhancement is still PMID 8627316's rat figure and "
        "still carries report 246's molecule-class flag on the enhancement itself."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_chemistry_reach() -> dict[str, object]:
    """Report the programme exactly as the ledger returns it, and claim nothing further."""
    summary = program_closure_summary()
    census = the_substrate_census()
    worst = the_worst_case_corner()
    return {
        "program_verdict": summary["verdict"],
        "conjunction_holds": summary["conjunction_holds"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "n_closed": len(summary["closed"]),  # type: ignore[arg-type]
        "n_bonds_the_chemistry_can_reach": census["n_the_chemistry_can_reach"],
        "complete_loss_clears_the_ceiling": worst["complete_loss_clears_the_ceiling"],
        "report_246s_pivot_needed_no_extent": True,
        "report_246_propagation_corrected": True,
        "a_clearance_value_was_set": False,
        "route_moved": False,
        "limits": what_the_structures_do_not_establish(),
    }
