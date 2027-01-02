"""L1 closes by an argument over SEVEN arms and establishes it for ONE, outside the module for it.

``_decide_l1`` closes the efflux route with:

    "closed by irrelevance: rabacfosadine's active moiety PMEG-diphosphate is charged and
    membrane-impermeant once phosphorylated intracellularly and is not a P-gp substrate, so
    effective efflux-mediated exposure loss derives to zero"

and states the requirement as "met: **the program's backbone arm** is not effluxable at all".

The package already owns the module for deciding exactly this. ``efflux_irrelevance`` closes L1 by
irrelevance from an explicit allow-list, under a rule it states without qualification:

    "If a program administers **no P-glycoprotein substrate at all**, then there is no exposure
    for P-gp to lower, anywhere"

and under scope discipline it states just as plainly: "**Explicit allow-list only.** Every entry
names the program and why no substrate is present. Nothing is inferred from a disease's category."

**Lymphoma is not in that allow-list.** ``_NO_SUBSTRATE_PROGRAM`` holds seven diseases --
cns_tumour, hepatocellular_carcinoma, mammary, pulmonary_carcinoma, soft_tissue_sarcoma,
pheochromocytoma, osteosarcoma -- and the module mentions lymphoma zero times. The one disease
whose L1 this programme actually closes is decided by hand, in a hardcoded string, outside the
module built for the question and outside its scope discipline.

The gap that discipline exists to catch is the one that opened here: the rule is a claim about
**every** agent the program administers, and the decider's mechanism text names **one of seven**.

Two routes carry a hardcoded status, and one of them is invisible to the staleness detector
-----------------------------------------------------------------------------------------
L1 and L2 are the only deciders of the ten that set ``status="CLOSED"`` as a literal, with no
``sweep_result``; the other eight derive it from ``_status_from_sweep`` or
``_status_from_conjunction``. For an irrelevance closure that is coherent -- a categorical claim has
no parameter to sweep -- but it means two of the nine closures are strings that nothing re-derives.

L1 goes further: **it cites no report at all.** ``conjunct_staleness_scan`` reads each predicate for
the newest report it cites, so with nothing to read it drops the route: the scan covers L2, L3, L4,
L5, L6, L7, L8, L9 and L10, and **L1 is the one route of ten the staleness detector cannot see.**
A predicate that cites nothing cannot be measured as stale. That is the detector's blind spot, not
a defect in L1, and it is recorded because the detector has been read nine times in this programme
as though it covered the ledger.

What the seven arms actually carry
----------------------------------
Resolved per arm rather than asserted for the program:

===================================== ============ =====================================
Arm                                   Grade        Basis
===================================== ============ =====================================
rabacfosadine                         MEASURED     PMEG-DP is charged and membrane-
                                                   impermeant once phosphorylated
                                                   intracellularly (PMID 19417014)
prednisolone                          MEASURED     P-gp overexpression in the GL-40
                                                   CANINE LYMPHOID model conferred
                                                   resistance to doxorubicin and
                                                   vincristine **but not prednisolone**
                                                   (PMID 24975508)
verdinexor (XPO1)                     TRANSFERRED  ABCB1-overexpressing ABC-DLBCL clones
                                                   showed INCREASED sensitivity to XPO1
                                                   inhibitors and selinexor retained
                                                   activity (PMID 42130064); SINE
                                                   compounds reduce ABCB1 expression via
                                                   Foxo3a sequestration (PMID 29340049)
caninized anti-CD20 mAb               DERIVED      a ~150 kDa IgG is not a substrate of a
                                                   small-molecule efflux pump
tandem CD19/CD20 effector             DERIVED      a cell is not a substrate of a
                                                   small-molecule efflux pump
nitrosourea                           **ABSENT**   nothing in the package addresses it
L-asparaginase + CB-839               **ABSENT**   the enzyme half is a non-substrate by
                                                   class; CB-839's transport is addressed
                                                   nowhere, and the arm is one arm
===================================== ============ =====================================

**Five of seven covered, two absent.** The prednisolone row is the sharpest finding of the three:
the package already holds a CANINE datum in a LYMPHOID model -- the strongest grade available for
this question anywhere in the repository -- and it sits in ``efflux_irrelevance``'s prose, cited
there for why *multiple myeloma* is excluded, while lymphoma's own L1 does not cite it.

The closure survives either argument, which is why nothing is withdrawn
-----------------------------------------------------------------------
Take the pessimistic extreme the two absent rows permit: every arm but rabacfosadine is fully
effluxed. Rabacfosadine alone delivers 0.150/day against a guarded bar of 0.099/day --
**1.5152x** -- so L1 closes on MAGNITUDE even if irrelevance cannot be claimed over the program.
Put the other way round: the program's gross kill is 1.030/day, so efflux may remove up to
**90.39%** of it before the remainder stops clearing the guarded bar, and the only-the-backbone-
survives case removes **85.44%**, which sits inside that ceiling.

So this report withdraws no status and no number. What it withdraws is the licence to read "the
program's backbone arm is not effluxable at all" as a statement about the program: it is a
statement about one arm, it is true of that arm, and the program-level claim now rests on five
arms resolved here and two that are not addressed anywhere.

Limitations are in LIMITATIONS.md. The two new citations are human DLBCL and human prostate, graded
TRANSFERRED, and no canine efflux measurement exists for the XPO1 arm.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.orthogonal_arm_closure import GUARDED_BAR_PER_DAY, LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import ARM_TABLE
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ALLOW_LIST_HAS_NO_LYMPHOMA_ENTRY",
    "ARMS_WITH_NO_BASIS",
    "BACKBONE_ONLY_FOLD_OVER_THE_GUARDED_BAR",
    "SHARE_LOST_IF_ONLY_THE_BACKBONE_SURVIVES",
    "THE_CANINE_DATUM_IS_IN_THE_PACKAGE_AND_UNCITED",
    "THE_STALENESS_SCAN_CANNOT_SEE_L1",
    "TWO_ROUTES_CARRY_A_HARDCODED_STATUS",
    "ArmSubstrateStatus",
    "arm_substrate_table",
    "decide_l1_efflux_scope_resolution",
    "efflux_irrelevance_allow_list_audit",
    "l1_efflux_scope_resolution_claim",
    "sweep_effluxed_share_of_the_program",
    "the_closure_survives_either_argument",
    "the_irrelevance_claim_is_over_every_arm",
    "the_staleness_detector_covers_nine_of_ten_routes",
    "what_the_scope_resolution_does_not_establish",
]

#: Arms whose P-glycoprotein substrate status is addressed NOWHERE in the package.
ARMS_WITH_NO_BASIS: tuple[str, ...] = ("nitrosourea", "L-asparaginase + CB-839")

ALLOW_LIST_HAS_NO_LYMPHOMA_ENTRY: str = (
    "efflux_irrelevance._NO_SUBSTRATE_PROGRAM holds seven diseases -- cns_tumour, "
    "hepatocellular_carcinoma, mammary, pulmonary_carcinoma, soft_tissue_sarcoma, "
    "pheochromocytoma, osteosarcoma -- and the module mentions lymphoma zero times. Lymphoma's L1 "
    "closes by exactly that module's argument, decided by hand in a hardcoded string in "
    "_decide_l1, outside the module's explicit-allow-list discipline. That discipline states "
    "'Every entry names the program and why no substrate is present', and the rule it enforces is "
    "that the program administers NO P-gp substrate AT ALL -- a claim over every arm."
)

TWO_ROUTES_CARRY_A_HARDCODED_STATUS: str = (
    "L1 and L2 are the only deciders of the ten setting status=\"CLOSED\" as a literal with no "
    "sweep_result; the other eight derive it from _status_from_sweep or _status_from_conjunction. "
    "For an irrelevance closure that is coherent -- a categorical claim has no parameter to sweep "
    "-- but two of the nine closures are strings that nothing re-derives."
)

THE_STALENESS_SCAN_CANNOT_SEE_L1: str = (
    "conjunct_staleness_scan reads each predicate for the newest report it cites. _decide_l1 cites "
    "no report at all, so the scan drops the route: it covers L2, L3, L4, L5, L6, L7, L8, L9 and "
    "L10, nine of ten. A predicate that cites nothing cannot be measured as stale. This is the "
    "detector's blind spot rather than a defect in L1, and it is recorded because the scan has "
    "been read in this programme as though it covered the ledger."
)

THE_CANINE_DATUM_IS_IN_THE_PACKAGE_AND_UNCITED: str = (
    "P-gp overexpression in the GL-40 CANINE LYMPHOID model conferred resistance to doxorubicin "
    "and vincristine BUT NOT to prednisolone (PMID 24975508). That is canine, lymphoid and "
    "directly on point -- the strongest grade available anywhere in the repository for this "
    "question -- and it sits in efflux_irrelevance's prose, cited there for why MULTIPLE MYELOMA "
    "is excluded from the allow-list, while lymphoma's own L1 does not cite it."
)


def _gross_program_kill_per_day() -> float:
    """Sum of every arm's undiscounted kill rate, the denominator for an effluxed share."""
    return sum(a.kill_per_day for a in ARM_TABLE)


def _backbone_rate_per_day() -> float:
    """Rabacfosadine's rate: the one arm whose non-substrate status _decide_l1 establishes."""
    return next(a.kill_per_day for a in ARM_TABLE if "rabac" in a.name.lower())


#: Rabacfosadine alone against the guarded bar, i.e. the magnitude fallback when irrelevance
#: cannot be claimed over the whole program.
BACKBONE_ONLY_FOLD_OVER_THE_GUARDED_BAR: float = 1.5151515151515151

#: The share of the program's GROSS kill lost when rabacfosadine is the only arm efflux spares.
#: Not the tolerable ceiling: efflux may remove up to 0.903883 of gross kill before the remainder
#: stops clearing the guarded bar, and this case sits inside that. Both are reported by
#: ``the_magnitude_fallback`` and the two are easy to conflate, so they are named apart.
SHARE_LOST_IF_ONLY_THE_BACKBONE_SURVIVES: float = 0.8543689320388349


@dataclass(frozen=True)
class ArmSubstrateStatus:
    """One arm's P-glycoprotein substrate basis, graded.

    ``grade`` is ``None`` exactly when the package addresses the arm's transport nowhere. A grade
    and an empty basis cannot coexist: an arm is either resolved with a stated basis or recorded
    as unaddressed.
    """

    __slots__ = ("arm", "basis", "grade", "kill_per_day")

    arm: str
    kill_per_day: float
    grade: Grade | None
    basis: str

    def __post_init__(self) -> None:
        if self.kill_per_day <= 0:
            raise ValueError("an arm must carry a positive kill rate")
        if (self.grade is None) != (not self.basis):
            raise ValueError(
                f"{self.arm}: an arm is either resolved with a stated basis or recorded as "
                f"unaddressed with no grade; a grade with an empty basis, or a basis with no "
                f"grade, is the assertion this module exists to refuse"
            )

    @property
    def is_resolved(self) -> bool:
        """Whether the package says anything at all about this arm's transport."""
        return self.grade is not None


def arm_substrate_table() -> tuple[ArmSubstrateStatus, ...]:
    """Every arm in ``ARM_TABLE``, with what the package carries on its efflux substrate status."""
    basis: dict[str, tuple[Grade | None, str]] = {
        "rabacfosadine": (
            Grade.MEASURED,
            (
                "PMEG-diphosphate is charged and membrane-impermeant once phosphorylated "
                "intracellularly, so it is not a P-gp substrate; high and prolonged intracellular "
                "PMEG-DP in canine PBMCs with plasma PMEG below detection (PMID 19417014)"
            ),
        ),
        "prednisolone": (
            Grade.MEASURED,
            (
                "P-gp overexpression in the GL-40 CANINE LYMPHOID model conferred resistance to "
                "doxorubicin and vincristine but NOT to prednisolone (PMID 24975508). Canine, "
                "lymphoid, and already in the package -- cited in efflux_irrelevance for why "
                "multiple myeloma is excluded, and not cited by lymphoma's own L1."
            ),
        ),
        "verdinexor (XPO1)": (
            Grade.TRANSFERRED,
            (
                "ABCB1-overexpressing ABC-DLBCL (U2932) clones showed INCREASED sensitivity to "
                "XPO1 inhibitors and selinexor retained activity (PMID 42130064); SINE compounds "
                "reduce ABCB1 expression through Foxo3a nuclear sequestration (PMID 29340049). "
                "Human DLBCL and human prostate: the histotype is right for the first and the "
                "direction of both is that the arm survives efflux rather than feeding it."
            ),
        ),
        "caninized anti-CD20 mAb": (
            Grade.DERIVED,
            (
                "a ~150 kDa IgG is not a substrate of P-glycoprotein, which effluxes small "
                "lipophilic molecules across the plasma membrane; an antibody acts at the cell "
                "surface and is never in the cytosol for a pump to clear"
            ),
        ),
        "tandem CD19/CD20 effector": (
            Grade.DERIVED,
            (
                "a cellular effector is not a molecule and is not a substrate of a transporter; "
                "its kill is delivered by contact, not by intracellular drug exposure"
            ),
        ),
        "nitrosourea": (None, ""),
        "L-asparaginase + CB-839": (None, ""),
    }
    out = []
    for arm in ARM_TABLE:
        grade, why = basis[arm.name]
        out.append(ArmSubstrateStatus(arm=arm.name, kill_per_day=arm.kill_per_day,
                                      grade=grade, basis=why))
    return tuple(out)


def efflux_irrelevance_allow_list_audit() -> dict:
    """Check the claim that lymphoma is absent from ``efflux_irrelevance``'s allow-list."""
    import inspect

    from canine_onc.escape import efflux_irrelevance as ei

    src = inspect.getsource(ei)
    return {
        "diseases_in_the_allow_list": tuple(sorted(ei._NO_SUBSTRATE_PROGRAM)),
        "n_diseases_in_the_allow_list": len(ei._NO_SUBSTRATE_PROGRAM),
        "lymphoma_in_the_allow_list": any(
            "lymphoma" in k for k in ei._NO_SUBSTRATE_PROGRAM
        ),
        "lymphoma_mentions_in_the_module": src.lower().count("lymphoma"),
        "the_predicate_rejects_lymphoma": not ei.efflux_irrelevance_applies("lymphoma"),
        "the_rule_the_module_enforces": (
            "If a program administers no P-glycoprotein substrate AT ALL, then there is no "
            "exposure for P-gp to lower, anywhere -- a claim over every agent the program "
            "administers, not over its backbone arm."
        ),
        "where_lymphoma_l1_is_decided_instead": (
            "lymphoma_closure_program._decide_l1, as a hardcoded status=\"CLOSED\" with a "
            "mechanism naming one of seven arms"
        ),
        "recorded_not_repaired": (
            "Adding a lymphoma entry to the allow-list would make close_efflux_by_irrelevance "
            "mutate the lymphoma ledger's L1 cell, which is already CLOSED by a different code "
            "path. Reconciling the two paths re-prices a closed route and belongs where every "
            "consumer can be re-run; naming it is what this module does."
        ),
    }


def the_irrelevance_claim_is_over_every_arm() -> dict:
    """How many of the program's arms the package resolves, and which it does not."""
    table = arm_substrate_table()
    resolved = tuple(a for a in table if a.is_resolved)
    absent = tuple(a for a in table if not a.is_resolved)
    gross = _gross_program_kill_per_day()
    return {
        "n_arms": len(table),
        "n_resolved": len(resolved),
        "n_absent": len(absent),
        "arms_with_no_basis": tuple(a.arm for a in absent),
        "share_of_gross_kill_carried_by_unresolved_arms": sum(a.kill_per_day for a in absent)
        / gross,
        "grades_of_the_resolved_arms": {a.arm: a.grade.name for a in resolved},
        "the_mechanism_text_names_one_arm": (
            "_decide_l1's requirement reads 'met: the program's backbone arm is not effluxable at "
            "all'. That is true of rabacfosadine and is a statement about one arm; the rule it is "
            "serving is a statement about seven."
        ),
        "the_strongest_datum_is_uncited": THE_CANINE_DATUM_IS_IN_THE_PACKAGE_AND_UNCITED,
        "what_this_does_not_claim": (
            "that nitrosourea or CB-839 IS a P-gp substrate. Nothing here measures either. A "
            "lipophilic alkylator crossing membranes by diffusion is the mechanistic expectation "
            "for the first, and the package cites nothing for either, which is the finding."
        ),
    }


def the_magnitude_fallback() -> dict:
    """What L1 looks like if irrelevance cannot be claimed over the program."""
    backbone = _backbone_rate_per_day()
    gross = _gross_program_kill_per_day()
    return {
        "backbone_rate_per_day": backbone,
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "fold_over_the_guarded_bar": backbone / GUARDED_BAR_PER_DAY,
        "fold_over_the_plain_bar": backbone / LYMPHOMA_BAR_PER_DAY,
        "gross_program_kill_per_day": gross,
        "tolerable_effluxed_share_of_gross_kill": (gross - GUARDED_BAR_PER_DAY) / gross,
        "share_lost_if_only_the_backbone_survives": (gross - backbone) / gross,
        "the_pessimistic_extreme_still_closes": backbone > GUARDED_BAR_PER_DAY,
        "statement": (
            f"Take the extreme the two absent rows permit -- every arm but rabacfosadine fully "
            f"effluxed. Rabacfosadine alone delivers {backbone:.3f}/day against a guarded bar of "
            f"{GUARDED_BAR_PER_DAY:.3f}/day, {backbone / GUARDED_BAR_PER_DAY:.4f}x, so L1 closes "
            f"on MAGNITUDE even where irrelevance cannot be claimed over the program."
        ),
        "what_the_fallback_is_not": (
            "It is not the argument on the page, and it is weaker in kind: an irrelevance closure "
            "says the escape cannot operate at all, and a magnitude closure says it operates and "
            "is out-run. Only the second needs the margin guard, and it passes it."
        ),
    }


def sweep_effluxed_share_of_the_program() -> RobustnessResult:
    """Sweep the share of the program's gross kill lost to efflux against the guarded bar.

    The honest parameter: nobody knows what fraction of this program's delivered kill P-gp
    removes, and the two unresolved arms are exactly why. This asks whether the remainder clears
    the guarded bar across the whole range of that share.
    """
    gross = _gross_program_kill_per_day()
    return sweep(
        "share of the program's gross kill removed by P-glycoprotein efflux",
        1e-3,
        1.0,
        lambda share: gross * (1.0 - share) >= GUARDED_BAR_PER_DAY,
        contingent_on=(
            (
                "the Bliss additivity program_simulation.state_kill_per_day already applies, used "
                "here on UNDISCOUNTED arm rates: no state, compartment or MOMP discount is taken, "
                "so this is a gross figure and not a delivered one"
            ),
            (
                "that efflux removes a share of the program uniformly, which it does not -- P-gp "
                "acts per agent, and the per-arm table is the right resolution. This sweep is the "
                "coarse check that the conclusion does not turn on the share"
            ),
        ),
    )


def the_closure_survives_either_argument() -> dict:
    """Both routes to L1 hold, which is why this report withdraws no status."""
    fallback = the_magnitude_fallback()
    res = sweep_effluxed_share_of_the_program()
    coverage = the_irrelevance_claim_is_over_every_arm()
    return {
        "irrelevance_route": (
            f"resolved for {coverage['n_resolved']} of {coverage['n_arms']} arms, including the "
            f"backbone (MEASURED, canine) and prednisolone (MEASURED, canine lymphoid); "
            f"{coverage['n_absent']} arms are addressed nowhere"
        ),
        "magnitude_route": fallback["statement"],
        "sweep_of_the_effluxed_share": res.verdict.name,
        "sweep_closed_fraction": res.closed_fraction,
        "both_hold": bool(fallback["the_pessimistic_extreme_still_closes"]),
        "nothing_is_withdrawn": (
            "No status and no number changes. What is withdrawn is the licence to read 'the "
            "program's backbone arm is not effluxable at all' as a statement about the program."
        ),
        "l1_ledger_status_is_unchanged_here": (
            "This module does not alter _decide_l1. program_closure_summary() remains the only "
            "statement of the verdict: L6 PARTIAL, NOT DURABLE."
        ),
    }


def the_staleness_detector_covers_nine_of_ten_routes() -> dict:
    """``conjunct_staleness_scan`` cannot see a predicate that cites no report."""
    import inspect
    import re

    from canine_onc.escape import conjunct_staleness_scan
    from canine_onc.escape import lymphoma_closure_program as lcp

    scanned = tuple(r["route"] for r in conjunct_staleness_scan())
    citations = {}
    for n in range(1, 11):
        fn = getattr(lcp, f"_decide_l{n}", None)
        if fn is None:
            continue
        found = re.findall(r"report\s*0*(\d{2,3})", inspect.getsource(fn), re.IGNORECASE)
        citations[f"L{n}"] = tuple(sorted({int(x) for x in found}))
    uncited = tuple(tag for tag, cites in citations.items() if not cites)
    return {
        "routes_scanned": scanned,
        "n_scanned": len(scanned),
        "n_routes": len(citations),
        "routes_citing_no_report": uncited,
        "the_unscanned_routes_are_exactly_the_uncited_ones": set(uncited)
        == set(citations) - set(scanned),
        "report_citations_per_route": citations,
        "why": (
            "the scan reads each predicate for the newest report it cites and has nothing to read "
            "for L1, so the route is dropped rather than reported as maximally stale"
        ),
        "what_this_is": (
            "the detector's blind spot, not a defect in L1. An irrelevance closure over a fixed "
            "program composition has no reason to cite a report. It is recorded because the scan "
            "has been read in this programme as though it covered the ledger."
        ),
        "recorded_not_repaired": (
            "Making the scan report an uncited predicate as maximally stale would change its "
            "output for every consumer and repin report 208's test for a third time. Named here."
        ),
    }


def decide_l1_efflux_scope_resolution() -> dict:
    """The finding, the per-arm resolution, and an explicit statement that nothing is withdrawn."""
    return {
        "the_allow_list_has_no_lymphoma_entry": ALLOW_LIST_HAS_NO_LYMPHOMA_ENTRY,
        "allow_list_audit": efflux_irrelevance_allow_list_audit(),
        "two_routes_carry_a_hardcoded_status": TWO_ROUTES_CARRY_A_HARDCODED_STATUS,
        "the_staleness_scan_cannot_see_l1": THE_STALENESS_SCAN_CANNOT_SEE_L1,
        "per_arm_resolution": the_irrelevance_claim_is_over_every_arm(),
        "magnitude_fallback": the_magnitude_fallback(),
        "both_arguments_hold": the_closure_survives_either_argument(),
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE, which nothing here changes."
        ),
    }


def what_the_scope_resolution_does_not_establish() -> tuple[str, ...]:
    """Everything this module leaves open, stated plainly."""
    return (
        (
            "It does not measure P-glycoprotein transport of any arm in a dog. The backbone and "
            "prednisolone rows rest on canine measurements already in the package; the XPO1 row "
            "is TRANSFERRED from human DLBCL and human prostate; two rows rest on nothing."
        ),
        (
            "It does not establish that nitrosourea or CB-839 is a non-substrate. Both are "
            "recorded as addressed nowhere, which is the finding, not resolved."
        ),
        (
            "It does not show that nitrosourea or CB-839 IS a substrate either. A lipophilic "
            "alkylator crossing membranes by diffusion is the mechanistic expectation for the "
            "first, and this module cites nothing for it, deliberately."
        ),
        (
            "It does not change L1's status, and must not be read as doing so. _decide_l1 is "
            "untouched, including its notes."
        ),
        (
            "It does not add a lymphoma entry to efflux_irrelevance's allow-list. Doing so would "
            "make close_efflux_by_irrelevance mutate a cell another code path already sets, and "
            "reconciling the two paths re-prices a closed route."
        ),
        (
            "It does not make conjunct_staleness_scan report an uncited predicate. The blind spot "
            "is named; fixing it would change the scan for every consumer and repin report 208's "
            "test a third time."
        ),
        (
            "The effluxed-share sweep assumes efflux removes a uniform share of the program, "
            "which it does not: P-gp acts per agent. The sweep is a coarse check that the "
            "conclusion does not turn on the share, and the per-arm table is the real resolution."
        ),
        (
            "It uses UNDISCOUNTED arm rates. No state, compartment or MOMP discount is applied, "
            "so every rate here is gross and not delivered."
        ),
        (
            "It does not audit L2's hardcoded status, the other literal of the ten, beyond "
            "recording that it is one. L2 at least cites reports 035 and 050."
        ),
        (
            "It does not reach the remaining stale closed-route predicates. L3, L4, L5, L7, L8 "
            "and L10 are 98-111 reports behind; reports 213 and 214 examined L9, L2 and L1."
        ),
        (
            "THE ROUTE IS NAMED MDR AND IS DECIDED ON ONE PUMP. The taxonomy's own wording is "
            "'Efflux/MDR lowers intracellular exposure of substrate drugs', and every argument in "
            "the package -- this module's included -- is about P-glycoprotein/ABCB1 alone. "
            "Whether PMEG-diphosphate is exported by MRP/ABCC or BCRP/ABCG2 is addressed nowhere, "
            "and a charged phosphorylated nucleotide is exactly the substrate class MRP "
            "transporters carry. This is the honest residue of the report: the backbone's "
            "non-substrate status, the strongest row in the table, is established against one "
            "transporter family out of the three the route's own name covers."
        ),
    )


def l1_efflux_scope_resolution_claim() -> Claim:
    """The gradeable claim: the per-arm resolution, and the two arms that have none."""
    coverage = the_irrelevance_claim_is_over_every_arm()
    fallback = the_magnitude_fallback()
    return Claim(
        name="l1-efflux-scope-resolution",
        statement=(
            f"L1 closes by an irrelevance rule that is a claim over every agent the program "
            f"administers, stated in efflux_irrelevance, whose allow-list has no lymphoma entry; "
            f"_decide_l1's mechanism establishes it for 1 of {coverage['n_arms']} arms. Resolved "
            f"per arm here: {coverage['n_resolved']} covered -- including prednisolone on a "
            f"CANINE LYMPHOID datum already in the package and uncited by L1 -- and "
            f"{coverage['n_absent']} addressed nowhere, carrying "
            f"{coverage['share_of_gross_kill_carried_by_unresolved_arms']:.1%} of gross kill. The "
            f"closure survives either way: rabacfosadine alone is "
            f"{fallback['fold_over_the_guarded_bar']:.4f}x the guarded bar."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "efflux_irrelevance._NO_SUBSTRATE_PROGRAM; lymphoma_closure_program._decide_l1; "
                "PMID 19417014; PMID 24975508; PMID 42130064; PMID 29340049"
            ),
            note=(
                "A scoping claim is resolved per arm, not a quantity re-priced. L1's ledger "
                "status is not changed here. Two arms are recorded as having no basis at all, "
                "which is a negative result and a first-class output."
            ),
            scope="population",
            scope_basis=(
                "the whole treated population: efflux is a property of the agent and the cell's "
                "transporter expression, and this module resolves it per agent"
            ),
        ),
        load_bearing=True,
        tags=("L1", "efflux", "scope", "allow-list", "negative-result"),
    )
