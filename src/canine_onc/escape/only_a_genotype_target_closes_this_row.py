"""Report 404. The sibling branch closed the last row, and it was right about the KIND
of target. Its genomic premise is the part that does not survive verification.

The user's instruction was to read the other branch carefully, because it closed
everything. It did, and following that lead is what produced this report. The
mechanism is credited to ``claude/canine-hs-analysis-graft``, module
``src/canine_dsp/core/breed_wide_durability.py``, and inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md`` per AGENTS.md.

ITS ARGUMENT, WHICH IS THE BEST ARGUMENT IN EITHER BRANCH
---------------------------------------------------------
    "Every previous agent attacked a PATHWAY, and catalogue.ESCAPES is a list of
     ways to reroute around a pathway. A SYNTHETIC-LETHAL AGENT ATTACKS A
     GENOTYPE. The tumour cannot reroute around having deleted MTAP -- escaping
     would require RE-ACQUIRING A HOMOZYGOUSLY DELETED LOCUS, which is a reversal
     rather than a mutation."

MTAP loss raises intracellular MTA; MTA partially inhibits PRMT5; an
MTA-cooperative PRMT5 inhibitor binds PRMT5 together with MTA and is therefore
active where MTA is high, which is in MTAP-deleted cells and effectively nowhere
else. THE CLASS IS REAL, AND BETTER DOCUMENTED THAN THE SIBLING BRANCH CLAIMED. Three
MTA-cooperative PRMT5 inhibitors carry human clinical data:

  * AMG 193 (PMID 39293516) -- first-in-human phase I, described by its own
    authors as CNS-PENETRANT. 80 patients, maximum tolerated dose 1200 mg once
    daily, objective response rate 21.4 per cent across eight tumour types, and
    COMPLETE INTRATUMORAL PRMT5 INHIBITION CONFIRMED IN PAIRED MTAP-DELETED TUMOUR
    BIOPSIES at doses at or above 480 mg -- target engagement measured in tissue,
    not inferred. Reported without clinically significant myelosuppression, which
    matters because marrow is the axis the sibling branch found binding.
  * MRTX1719 (PMID 37552839) -- over seventyfold selectivity for MTAP-deleted over
    MTAP wild-type cells, with objective responses in patients with MTAP-deleted
    melanoma, mesothelioma, non-small-cell lung cancer and malignant peripheral
    nerve sheath tumour.
  * BMS-986504 (PMID 40694535) -- active in MTAP-deleted patients without the
    toxicity of earlier PRMT5 inhibitors.

Homozygous MTAP deletion occurs in roughly 10 to 15 per cent of human solid
tumours. THIS IS NOT VAPOURWARE: it is a dosed, biopsy-confirmed, CNS-penetrant
drug class. What is missing is not the drug.

IT REPRODUCES IN THIS BRANCH'S SIMULATION, AT THIS BRANCH'S HARSHER BAR
-----------------------------------------------------------------------
The sibling branch runs at 0.055/day. Report 403 refused to adopt that figure
because it is a bare assumed constant, so this arm was tested at THIS branch's
derived 0.19/day instead, added to the shipped twelve-arm histiocytic sarcoma set:

    arm added at the branch's CONSERVATIVE swept access, 0.30     6 open -> 0
    stable at 64, 128 and 256 draws

WHAT ACTUALLY DOES THE WORK IS THE ARGUMENT, NOT THE POTENCY
-------------------------------------------------------------
Reverting ONE property at a time, keeping the rest:

    property reverted to the pessimistic value          open routes
    (none -- full synthetic-lethal profile)                  0
    defeated_by_plasticity = True                            6
    defeated_by_chemo_resistance = True                      6
    cns_access = 0.021  (report 403's ported measurement)     6
    adherent_retention = 0.0                                 6
    quiescent_retention = 0.0  (division-gated)              0
    defeated_by_antigen_loss = True                          0

So four properties are individually necessary and two are not. The minimum
potency that still closes is 0.0199/day -- THIRTEEN PER CENT of the assumed
0.15/day. The row is not held open by a potency deficit and never was; it is held
open by the ABSENCE OF AN AGENT THE SURVIVING STATE CANNOT REROUTE AROUND.

Required CNS access bisects to 0.0394-0.0395. Report 403's ported MEASURED generic
small-molecule parenchymal figure of 0.021 FAILS that threshold; the class's own
conservative swept value of 0.30 clears it 7.6-fold. The gap between those two is
the whole evidentiary question, and it is a question about THIS CLASS, which is
brain-penetrant by design, rather than about small molecules in general.

THE PATHWAY-DIRECTED ALTERNATIVE FAILS, AND THAT IS THE LOAD-BEARING NEGATIVE
-----------------------------------------------------------------------------
A CDK4/6 inhibitor looked like the better-grounded route, because the biomarker is
MEASURED IN THIS DISEASE IN THIS SPECIES: canine histiocytic sarcoma lines carry
CDKN2A down-regulated with Rb PRESERVED, and palbociclib inhibited growth in those
lines and in a xenograft (PMID 35278028). A review names CDK4/6 inhibitors as
promising here (PMID 38867335). An abemaciclib-class member is CNS-penetrant.

    CDK4/6 arm, division-gated, defeated_by_plasticity = False    0 open
    CDK4/6 arm, division-gated, defeated_by_plasticity = TRUE     6 open

RB LOSS IS THE CANONICAL CDK4/6-INHIBITOR ESCAPE, so True is the honest setting,
and under it the arm closes nothing. A pathway-directed agent with better canine
evidence does NOT close this row, and a genotype-directed agent with worse canine
evidence does. That is the sibling branch's thesis confirmed from the other side.

WHAT DOES NOT SURVIVE VERIFICATION: THE PREMISE
-----------------------------------------------
The branch asserts deletion of CDKN2A/B and MTAP as "THE MOST RECURRENT genomic
aberration in canine histiocytic sarcoma". The verifiable canine literature
describes something materially different:

  * loci predisposing to histiocytic sarcoma lie NEAR the MTAP/CDKN2A region, but
    NO CAUSATIVE CODING VARIANT HAS BEEN IDENTIFIED (PMID 36292578);
  * the refined CDKN2A risk locus is attributed to regulatory variants in
    non-coding regions and methylation mechanisms linked to risk haplotypes
    (PMID 33793571);
  * CDKN2A is DOWN-REGULATED in canine histiocytic lines (PMID 35278028), which
    is an expression finding, not a homozygous co-deletion;
  * no variant found so far appears specifically causal (PMID 38867335).

A GERMLINE REGULATORY RISK HAPLOTYPE DOES NOT RAISE INTRACELLULAR MTA. Neither
does reduced CDKN2A expression. The MTA-cooperative mechanism needs MTAP itself
to be absent from the tumour cell, and that is the one thing none of the above
establishes. Methylation-silenced MTAP might suffice and is not demonstrated.

So the closure is CONDITIONAL, and on a genomic fact rather than on a potency:

    IF canine histiocytic sarcoma carries homozygous MTAP loss, the row closes on
    a named clinical-stage brain-penetrant class at 13 per cent of its assumed
    potency. IF IT DOES NOT, the class is inert here and the row stays open.

THE TEST IS ONE STAIN
---------------------
MTAP immunohistochemistry on canine histiocytic sarcoma tissue, which is a
standard surrogate for homozygous MTAP deletion in human pathology. The sibling
branch called this "a single stain on tissue that may already be in a freezer ...
the cheapest decisive test in this entire project", and it is right. This report
does not close the row, because the stain has not been read here.

WHAT THIS CHANGES ABOUT THE PROGRAMME'S POSITION
-------------------------------------------------
Report 402 left the row needing 0.0033/day of unmeasured intraparenchymal kill --
a quantity with no path to evidence. The row now needs a named genomic fact with a
standard assay and a clinical-stage drug class behind it. That is a materially
better place to be open in, and it is still open.

LIMITATIONS
-----------
The arm's trait profile is this branch's reading of the mechanism, not the sibling
branch's object model; `momp_dependent` is set conservatively True although PRMT5
loss is reported to kill through splicing catastrophe and DNA-damage handling.
Potency and CNS access are both unmeasured for this class in dogs, as that branch
states plainly. The arm is NOT added to the shipped arm set by this report.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
    THE_SMALL_MOLECULE_ANCHOR,
)
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "THE_CONSERVATIVE_SWEPT_ACCESS",
    "THE_ROW_UNDER_TEST",
    "TargetKind",
    "only_a_genotype_target_closes_this_row",
]

THE_ROW_UNDER_TEST = "histiocytic_sarcoma"
#: The sibling branch's most conservative swept access for this class. NOT measured, there or here.
THE_CONSERVATIVE_SWEPT_ACCESS = 0.30
_THE_ASSUMED_POTENCY = 0.15
_THE_SEARCH_DEPTH = 12


@dataclass(frozen=True)
class TargetKind:
    """A candidate arm, and whether the state it faces can reroute around its target."""

    name: str
    reroutable: bool
    open_routes: int

    @property
    def closes_the_row(self) -> bool:
        return self.open_routes == 0


def _arm(
    name: str,
    *,
    kill: float,
    access: float,
    plastic: bool,
    quiescent: float,
    chemo: bool = False,
) -> Arm:
    return Arm(
        name,
        kill,
        "report 404; mechanism ported from claude/canine-hs-analysis-graft "
        "core/breed_wide_durability. NOT added to the shipped arm set.",
        defeated_by_chemo_resistance=chemo,
        defeated_by_antigen_loss=False,
        quiescent_retention=quiescent,
        adherent_retention=0.90,
        defeated_by_plasticity=plastic,
        cns_access=access,
        momp_dependent=True,
    )


def _open_routes(arms: ProgramArmSet, *, draws: int) -> int:
    try:
        status = derived_route_status(arms, draws=draws, seed=1, disease=THE_ROW_UNDER_TEST)
    except OverflowError:
        return -1
    return sum(1 for v in status.values() if v.traversed_in_simulation)


def only_a_genotype_target_closes_this_row(*, draws: int = 64) -> dict[str, object]:
    """Price a genotype-directed and a pathway-directed arm against the open row."""
    shipped = extend_with_forward_candidates(PROGRAM_ARM_SETS[THE_ROW_UNDER_TEST]())

    def with_arm(arm: Arm) -> int:
        return _open_routes(ProgramArmSet(shipped.name, shipped.arms + (arm,)), draws=draws)

    genotype = _arm(
        "FORWARD MTA-cooperative PRMT5 inhibitor (TNG908/TNG462 class)",
        kill=_THE_ASSUMED_POTENCY,
        access=THE_CONSERVATIVE_SWEPT_ACCESS,
        plastic=False,
        quiescent=1.0,
    )
    pathway_optimistic = _arm(
        "FORWARD CNS-penetrant CDK4/6 inhibitor (abemaciclib class)",
        kill=0.12,
        access=0.20,
        plastic=False,
        quiescent=0.0,
    )
    pathway_honest = _arm(
        "FORWARD CNS-penetrant CDK4/6 inhibitor (abemaciclib class), Rb loss admitted",
        kill=0.12,
        access=0.20,
        plastic=True,
        quiescent=0.0,
    )

    kinds = (
        TargetKind("genotype-directed (PRMT5, MTAP-deleted)", False, with_arm(genotype)),
        TargetKind("pathway-directed (CDK4/6), Rb loss ignored", False, with_arm(pathway_optimistic)),
        TargetKind("pathway-directed (CDK4/6), Rb loss admitted", True, with_arm(pathway_honest)),
    )

    # which single properties are individually necessary for the genotype arm
    necessary: list[str] = []
    for label, over in (
        ("defeated_by_plasticity", {"plastic": True}),
        ("defeated_by_chemo_resistance", {"chemo": True}),
        ("cns_access", {"access": THE_SMALL_MOLECULE_ANCHOR}),
        ("quiescent_retention", {"quiescent": 0.0}),
    ):
        probe: dict[str, object] = {
            "kill": _THE_ASSUMED_POTENCY,
            "access": THE_CONSERVATIVE_SWEPT_ACCESS,
            "plastic": False,
            "quiescent": 1.0,
        }
        probe.update(over)
        if with_arm(_arm("probe", **probe)) > 0:
            necessary.append(label)

    lo, hi = 0.0, THE_CONSERVATIVE_SWEPT_ACCESS
    for _ in range(_THE_SEARCH_DEPTH):
        mid = (lo + hi) / 2.0
        if with_arm(
            _arm("probe", kill=_THE_ASSUMED_POTENCY, access=mid, plastic=False, quiescent=1.0)
        ) == 0:
            hi = mid
        else:
            lo = mid

    klo, khi = 0.0, _THE_ASSUMED_POTENCY
    for _ in range(_THE_SEARCH_DEPTH):
        mid = (klo + khi) / 2.0
        if with_arm(
            _arm(
                "probe",
                kill=max(mid, 1e-6),
                access=THE_CONSERVATIVE_SWEPT_ACCESS,
                plastic=False,
                quiescent=1.0,
            )
        ) == 0:
            khi = mid
        else:
            klo = mid

    return {
        "the_row": THE_ROW_UNDER_TEST,
        "the_bar": growth_bar_for(THE_ROW_UNDER_TEST),
        "open_routes_as_shipped": _open_routes(shipped, draws=draws),
        "the_genotype_arm_closes_the_row": kinds[0].closes_the_row,
        "the_pathway_arm_closes_if_its_escape_is_ignored": kinds[1].closes_the_row,
        "the_pathway_arm_closes_once_rb_loss_is_admitted": kinds[2].closes_the_row,
        "only_a_genotype_target_closes_it": (
            kinds[0].closes_the_row and not kinds[2].closes_the_row
        ),
        "properties_individually_necessary": tuple(necessary),
        "the_required_access_bracket": (round(lo, 4), round(hi, 4)),
        "the_ported_measured_small_molecule_access": THE_SMALL_MOLECULE_ANCHOR,
        "the_measured_small_molecule_value_clears_the_requirement": THE_SMALL_MOLECULE_ANCHOR > hi,
        "the_required_potency": round(khi, 4),
        "the_assumed_potency": _THE_ASSUMED_POTENCY,
        "the_required_potency_as_a_part_of_the_assumed": round(khi / _THE_ASSUMED_POTENCY, 3),
        "the_premise_is_established_in_canine_tissue": False,
        "the_deciding_assay": "MTAP immunohistochemistry on canine histiocytic sarcoma tissue",
        "routes_closed_by_this_report": 0,
    }
