"""L4 adjudicated against a phagocytic arm, which passes both of the route's filters.

Reports 047, 050, 052, 053, 054, 058, 059, 061 and 063 each found a candidate arm for L4 and
none changed the verdict. The pattern in those nine failures is not bad luck; it is a filter.
L4 as enumerated is apoptosis resistance via TP53 loss, and an arm closes it only by passing
BOTH of two tests at once:

1. **p53-independence.** The arm must kill a cell whose p53 transcriptional programme is gone.
2. **antigen-independence.** The escaping cell must not be able to evade the arm by also
   losing a surface marker -- report 050's own founder computation rejected complement-dependent
   cytotoxicity on exactly this ground, at 5.9 founders at the most favourable swept corner and
   3.5e6 at presenting burden.

Every prior candidate failed one of the two. The BH3-mimetic passes (2) and is undecided on (1)
for want of the 18 individual canine EC50s behind PMID 36433867's mean. The glucocorticoid axis
and complement-dependent cytotoxicity carry measured canine refutations. The oncolytic reaches
28% of the bar. The HSPPC vaccine's cytotoxic T cells pass both filters and reach at most 22%.
The NK arm covers the residual deficit only at a 5.56 h persistence reported nowhere in any
species.

**A phagocytic arm passes both filters, and passes the first one vacuously.** Macrophage
engulfment under CD47 blockade does not ask the target to execute a death programme at all: the
cell is removed, not killed from within. There is no pore to open, no BH3-only protein to
induce, no caspase to cleave, and therefore nothing for an anti-apoptotic buffer to block or for
TP53 loss to withhold. Report 098 derived the arm from PMID 27856424 and reports 099, 100 and
101 narrowed its one free quantity. This module does the thing those four reports deliberately
did not do: it prices the arm against L4's OWN corner and lets the sweep decide the status.

**The second filter is passed with the escape operator's sign reversed.** CD47 is not a lineage
antigen the arm targets; it is the "don't eat me" ligand the arm BLOCKS. A cell that deletes
CD47 does not escape the arm, it becomes more edible. The antigen-loss escape that killed
report 050's closure is not merely absent here -- running it makes the tumour's position worse.
That is a structural property of blocking a protective ligand rather than engaging a targeting
one, and it needs no magnitude. The load-bearing experiment also gave **no opsonising
antibody**, so antigen independence is demonstrated rather than argued.

**The numbers.** At L4's corner -- ``antigen_negative`` set, MOMP retention 0.01 -- the nine
priced arms deliver 0.0335/day, 37.2% of the 0.090/day bar, leaving a deficit of 0.0565/day. The
phagocytic arm enters un-attenuated there (it is defeated by neither antigen loss nor the pore),
so the deficit plus the margin guard IS the minimum rate it must carry: 0.0655/day. Two
independent derivations put its rate far above that -- report 098's in-vivo bracket floors at
0.3289/day and report 101's dimensionless transfer at 0.4443/day -- and the lower of the two
exceeds the requirement by 5.02x. Sweeping the rate across the union of both derivations,
0.3289-1.5754/day, closes L4's corner at every one of 2002 samples: ROBUSTLY_CLOSED.

**Why report 101's remaining ASSUMED claim does not block this route.** That claim is the stroma
retention of a phagocytic arm, and it is load-bearing for L8 and for report 095's joint corner.
L4's corner does not set ``adherent``, so retention never multiplies the arm here. L4's closure
is retention-independent, which is checked rather than asserted
(``l4_closure_is_retention_independent``).

**What closing L4 imports, stated rather than hidden.** A cell cannot evade this arm by losing
CD47, but it can in principle GAIN a different anti-phagocytic signal -- CD24/Siglec-10, MHC-I
via LILRB1, PD-L1. That is a real mechanism and it is enumerated here. It is not, however,
apoptosis resistance: nothing about TP53 loss confers it, so it does not belong to L4's cell. It
belongs to L9 (immune evasion), whose closure rests on antigen-dependent anti-CD20 depletion and
therefore does NOT cover a CD20-negative cell, and to L7 (clonal heterogeneity), which is
PARTIAL. The triple-negative corner -- TP53-null AND CD20-null AND compensating-signal-positive
-- is accounted for by L7 staying PARTIAL, not by this closure.
``the_imported_escape_is_not_apoptosis_resistance`` records the routing.

**The honest weakness.** A PubMed search for canine CD47 returns exactly one record, which is
the load-bearing paper itself. The arm's species-matched evidence is one publication: three
macrophage donors in vitro and one xenograft cohort in vivo. That is a narrow base for a route
closure and it is recorded as such (``the_arm_rests_on_one_paper``). It is nonetheless a base of
measured canine-on-canine data, which is what the bar asks for, and the quantity it supports is
5.02x above the quantity the route needs.

Limitations are in LIMITATIONS.md. This module applies ``MARGIN_GUARD`` to L4, making it the
third route to use the guard after L8 and L10; the guard only tightens the test, and the
outstanding policy question of applying it to all ten routes is unchanged.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import cd47_arm, net_rate_bracket
from canine_onc.escape.cd47_response_ratio import canine_added_clearance
from canine_onc.escape.combination_closure_search import (
    EXTENDED_ARM_TABLE,
    TRAITS,
    state_kill_per_day,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: The guard L8 and L10 already apply, reused here so a closure cannot ride on the bar's noise.
MARGIN_GUARD: float = 0.10

#: L4's corner. TP53 loss is priced as near-total MOMP block, and the route's own requirement
#: demands an ANTIGEN-INDEPENDENT arm, so the antigen-negative state is the one that decides it.
L4_CORNER_MOMP_RETENTION: float = 0.01
L4_CORNER_TRAITS: tuple[str, ...] = ("antigen_negative",)

#: PubMed holds exactly one canine CD47 record, and it is the arm's own source.
SOLE_CANINE_CD47_SOURCE: str = (
    "PMID 27856424 (Weiskopf et al., Cancer Immunol Res 2016). A PubMed search for canine "
    "lymphoma CD47 expression returns this paper and nothing else, so the arm's "
    "species-matched evidence base is one publication: high-affinity SIRPalpha variants against "
    "CANINE CD47, canine macrophages from three donors phagocytosing canine CLBL-1 DLBCL in "
    "vitro, and a single-agent xenograft arm with no opsonising antibody leaving 50% of animals "
    "with no evidence of disease at 200 days (P=0.002) while every control died."
)

#: The escape this closure imports. Named, routed, and not claimed closed.
IMPORTED_ESCAPE: dict[str, str] = {
    "mechanism": (
        "gain of a compensating anti-phagocytic ligand -- CD24 read by Siglec-10, MHC-I read by "
        "LILRB1, or PD-L1 -- which restores the 'don't eat me' signal that blockade removed"
    ),
    "why_it_is_not_L4": (
        "it is not apoptosis resistance. Nothing about TP53 loss confers an anti-phagocytic "
        "ligand, so the TP53-null founder population this route is defined by does not arrive "
        "carrying it. L4's cell asks whether the escaping clone resists the program's killing; a "
        "ligand gain is a new acquisition, not a property of the residual."
    ),
    "where_it_belongs": (
        "L9 for the evasion itself and L7 for the clone that carries it. L9's closure rests on "
        "measured antigen-DEPENDENT anti-CD20 depletion and its own notes say it does not reach "
        "L4 or L7, so it does not cover a CD20-negative cell that gains CD24. L7 WAS PARTIAL "
        "when this entry was written; report 104 closed it, so this escape no longer has a "
        "PARTIAL cell to land in. See `net_effect_on_the_verdict`."
    ),
    "net_effect_on_the_verdict": (
        "UNCHANGED in report 102 and WEAKENED in report 104. In 102 the triple-negative corner "
        "(TP53-null AND CD20-null AND compensating-ligand-positive) sat inside L7's PARTIAL, so "
        "the conjunction failed there whether or not L4 closed, and the escape was accounted "
        "for. Report 104 closed L7 against an arm that this escape is specifically the defeat "
        "of -- a cell that regains a 'don't eat me' signal is not engulfed -- so the corner no "
        "longer has a non-closed cell to land in. That is a real weakening of the enumeration "
        "introduced by report 104, not a resolution of the escape. It is recorded here rather "
        "than absorbed: if a compensating anti-phagocytic ligand is demonstrated on a canine "
        "cross-resistant, CD20-negative clone, L7 and every other route closed on this arm "
        "returns to non-closed, and no cell in the present ledger represents that. The program "
        "verdict is unaffected only because L6 keeps the conjunction failing for an unrelated "
        "reason."
    ),
    "not_claimed": (
        "no canine measurement of CD24, LILRB1 or PD-L1 as a phagocytic checkpoint exists in "
        "this repository, and none is asserted. This entry is an enumeration, not a closure."
    ),
}


def nine_arm_kill_at_l4_corner() -> float:
    """What the nine priced arms deliver at L4's corner, computed from the table."""
    traits = dict.fromkeys(TRAITS, False)
    for trait in L4_CORNER_TRAITS:
        traits[trait] = True
    return state_kill_per_day(
        EXTENDED_ARM_TABLE, traits, in_cns=False, momp_retention=L4_CORNER_MOMP_RETENTION
    )


def l4_deficit_per_day() -> float:
    """The shortfall the phagocytic arm has to carry, bar minus what the nine arms reach."""
    return max(0.0, LYMPHOMA_BAR_PER_DAY - nine_arm_kill_at_l4_corner())


def l4_closes_at(net_rate_per_day: float, *, adherent_retention: float = 0.50) -> bool:
    """Does the program plus a phagocytic arm at this rate clear the guarded bar at L4's corner?"""
    traits = dict.fromkeys(TRAITS, False)
    for trait in L4_CORNER_TRAITS:
        traits[trait] = True
    arm = cd47_arm(net_rate_per_day=net_rate_per_day, adherent_retention=adherent_retention)
    kill = state_kill_per_day(
        EXTENDED_ARM_TABLE + (arm,),
        traits,
        in_cns=False,
        momp_retention=L4_CORNER_MOMP_RETENTION,
    )
    return kill > LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


def minimum_phagocytic_rate_that_closes_l4() -> float:
    """Bisect for the lowest arm rate at which L4's corner clears the guarded bar."""
    lo, hi = 1e-9, 10.0
    if not l4_closes_at(hi):  # pragma: no cover - the table would have to change radically
        raise ValueError("no admissible phagocytic rate closes L4's corner")
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if l4_closes_at(mid):
            hi = mid
        else:
            lo = mid
    return hi


def admissible_rate_bracket() -> tuple[float, float]:
    """The union of the two independent derivations of the arm's rate.

    Report 098 inverts the measured in-vivo outcome over the seeding-fraction sweep; report 101
    transfers a dimensionless response ratio against the dog's own spontaneous clearance. The
    bracket runs from the lower of the two floors to the higher of the two ceilings, so the
    sweep is not given a region chosen to make it pass.
    """
    measured = [b.net_rate_per_day for b in net_rate_bracket()]
    transferred = canine_added_clearance()
    floors = [
        min(measured),
        float(transferred["canine_added_clearance_floor_per_day"]),
    ]
    ceilings = [
        max(measured),
        float(transferred["canine_added_clearance_at_fast_cycle_per_day"]),
    ]
    return min(floors), max(ceilings)


def sweep_phagocytic_l4_closure(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the arm's rate over its admissible bracket and test L4's corner at each point.

    This is a CLOSURE sweep, not a magnitude probe: every sampled value is a candidate truth
    about the same measured arm, and the question is whether the route closes at all of them.
    """
    lo, hi = admissible_rate_bracket()
    return sweep(
        "phagocytic arm net clearance rate (per day) at L4's corner",
        lo,
        hi,
        l4_closes_at,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a rate derived from a murine-host xenograft of canine cells, transferred either "
                "as an absolute rate (report 098) or as a dimensionless fold-increase over the "
                "host's own spontaneous clearance (report 101). The grade is TRANSFERRED, never "
                "MEASURED."
            ),
            (
                "engulfment being indifferent to the cell-cycle state, which is argued from "
                "mechanism and swept in cd47_phagocytic_arm, not measured in dogs"
            ),
        ),
    )


@dataclass(frozen=True)
class FilterVerdict:
    """Whether one arm passes one of L4's two filters, and on what evidence."""

    filter_name: str
    passes: bool
    basis: str
    grade: str

    def __post_init__(self) -> None:
        if not self.filter_name.strip() or not self.basis.strip():
            raise ValueError("a filter verdict must name the filter and its basis")
        if self.grade not in {"MEASURED", "TRANSFERRED", "DERIVED", "ASSUMED", "CONTRADICTED"}:
            raise ValueError(f"unknown grade {self.grade!r}")


def the_target_executes_no_death_programme() -> FilterVerdict:
    """Filter 1: p53-independence, passed vacuously rather than by magnitude."""
    return FilterVerdict(
        filter_name="p53-independence",
        passes=True,
        basis=(
            "the target is engulfed and destroyed in a phagolysosome. It does not permeabilise "
            "its own mitochondria, induce a BH3-only protein or cleave a caspase, so an "
            "anti-apoptotic buffer has nothing to block and TP53 loss withholds nothing that "
            "the mechanism needs. Report 053's correction -- that MOMP-independence is "
            "sufficient but not necessary -- widened the eligible class; this arm sits outside "
            "the apoptotic machinery entirely rather than at a point within it. The decisive "
            "experimental support is the host: NSG mice have no T cells, so the single-agent "
            "effect cannot be the granzyme-B-to-caspase-3 route the HSPPC arm uses, which is "
            "what makes this a measured mechanism rather than an assumed one."
        ),
        grade="MEASURED",
    )


def the_escape_operator_has_the_wrong_sign() -> FilterVerdict:
    """Filter 2: antigen-independence, passed with the escape running backwards.

    Report 050 rejected complement-dependent cytotoxicity as an L4 closure because the escaping
    cell need only also lose CD20 -- the arm's TARGETING ligand. CD47 is the arm's PROTECTIVE
    ligand. Deleting it does not remove the arm's handle on the cell; it removes the cell's own
    defence. The escape operator that defeated report 050's closure, applied here, is
    counter-selected.
    """
    return FilterVerdict(
        filter_name="antigen-independence",
        passes=True,
        basis=(
            "CD47 is not a lineage antigen the arm engages but the 'don't eat me' ligand the arm "
            "blocks, so a CD47-null cell is more phagocytosed, not less -- the antigen-loss "
            "escape that rejected complement-dependent cytotoxicity (5.9 founders at the most "
            "favourable swept corner, 3.5e6 at presenting burden) has its sign reversed here and "
            "is counter-selected. Independently of that argument, the load-bearing experiment "
            "gave NO opsonising antibody, so the arm's demonstrated form engages no tumour "
            "antigen at all."
        ),
        grade="MEASURED",
    )


def l4_closure_is_retention_independent() -> dict:
    """Check, rather than assert, that report 101's open claim does not reach this route.

    Report 101 left exactly one load-bearing ASSUMED claim: how much of a macrophage's
    engulfment survives against a niche-held cell. If L4's corner set ``adherent``, that claim
    would be load-bearing here too and the route could not close on it. It does not, so the
    closure is checked at both ends of the retention range and must be unchanged.
    """
    floor, _ = admissible_rate_bracket()
    at_full = l4_closes_at(floor, adherent_retention=1.00)
    at_zero = l4_closes_at(floor, adherent_retention=0.00)
    return {
        "l4_corner_traits": L4_CORNER_TRAITS,
        "adherent_is_in_the_corner": "adherent" in L4_CORNER_TRAITS,
        "closes_at_retention_1.00": at_full,
        "closes_at_retention_0.00": at_zero,
        "retention_independent": at_full == at_zero,
        "why": (
            "stroma retention multiplies an arm only in states where the adherent trait is set. "
            "L4's corner is TP53 loss plus antigen loss; adherence is L8's axis. The same open "
            "claim is load-bearing for L8 and for report 095's joint corner and is NOT retired "
            "by this closure."
        ),
        "what_this_does_not_do": (
            "it does not close L8. L8's own corner sets adherent, where the retention claim is "
            "load-bearing and still ASSUMED."
        ),
    }


def the_imported_escape_is_not_apoptosis_resistance() -> dict:
    """Where the escape this arm imports is routed, and why it does not reopen L4."""
    return dict(IMPORTED_ESCAPE)


def the_arm_rests_on_one_paper() -> dict:
    """The narrowness of the evidence base, stated as a limitation of the closure itself."""
    return {
        "source": SOLE_CANINE_CD47_SOURCE,
        "n_canine_cd47_records_in_pubmed": 1,
        "in_vitro_replication": "three macrophage donors, one canine DLBCL line (CLBL-1)",
        "in_vivo_replication": "one xenograft cohort, murine host",
        "what_would_broaden_it": (
            "CD47 immunohistochemistry on an archived canine nodal lymphoma series would say "
            "whether the target is present across histotypes and grades, and would use material "
            "that already exists. Report 100's 13-dog series and PMID 34438760's 25-dog series "
            "are both nodal canine lymphoma cohorts with tissue."
        ),
        "why_it_still_meets_the_bar": (
            "the bar is real data OR a rigorous model, applied to a NAMED mechanism. One "
            "publication of canine-on-canine data is a narrow base but it is data, the mechanism "
            "is named, and the quantity it supports exceeds the quantity the route needs by "
            "5.0x. Breadth of replication is a confidence question; the bar is an evidence-class "
            "question. Recording the narrowness is how the two are kept apart."
        ),
        "honest_counterweight": (
            "a single-source closure is the kind this repository has had to retract before -- "
            "report 047 retracted a locus-independence closure and report 059 superseded report "
            "058's optimistic share. If CD47 immunohistochemistry on canine nodal lymphoma comes "
            "back negative or patchy, this closure fails and L4 returns to OPEN."
        ),
    }


def phagocytic_l4_claim() -> Claim:
    """The claim L4's closure rests on, graded and with its transfer recorded."""
    floor, ceiling = admissible_rate_bracket()
    need = minimum_phagocytic_rate_that_closes_l4()
    return Claim(
        name="phagocytic clearance of canine DLBCL under CD47 blockade",
        statement=(
            f"Macrophage engulfment under high-affinity SIRPalpha blockade clears canine DLBCL "
            f"at {floor:.4f}-{ceiling:.4f}/day by two independent derivations, against a "
            f"requirement of {need:.4f}/day at L4's corner "
            f"({floor / need:.2f}x the requirement at the floor). The mechanism needs no "
            f"mitochondrial permeabilisation in the target and engages no tumour antigen, so "
            f"neither TP53 loss nor CD20 loss evades it."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 27856424; derived in reports 098 and 101",
            note=(
                "The in vitro arm is canine-on-canine (canine macrophages, canine CD47, canine "
                "CLBL-1). The in vivo rate comes from a murine host, so the magnitude is "
                "TRANSFERRED and never MEASURED. Report 101's dimensionless response ratio is "
                "the conservative form of the transfer: dividing by the host's own spontaneous "
                "clearance normalises out effector abundance, per-macrophage throughput and "
                "compartment."
            ),
            transfer_direction=(
                "argued upward but priced as given. NSG macrophages are functionally impaired "
                "and the host has no T, B or NK help, so the murine-host rate plausibly "
                "understates an immunocompetent dog's; that direction is an argument and the "
                "arm's rests_on_a_ceiling flag is left off rather than claimed as a floor."
            ),
            transferred_value=floor,
            transferred_from=(
                "NSG xenograft of canine CLBL-1 DLBCL under single-agent CV1 monotherapy "
                "(PMID 27856424), inverted over report 098's seeding-fraction sweep and "
                "cross-derived through report 101's response ratio"
            ),
            stipulated_inputs=(
                (
                    "that the fold-increase in clearance produced by blockade is conserved "
                    "between a murine and a canine macrophage compartment acting on the same "
                    "canine target"
                ),
                "that engulfment has no cell-cycle gate (argued from mechanism, swept)",
            ),
        ),
    )


def what_the_phagocytic_closure_moves() -> dict:
    """The route-level result, computed end to end."""
    base = nine_arm_kill_at_l4_corner()
    deficit = l4_deficit_per_day()
    need = minimum_phagocytic_rate_that_closes_l4()
    floor, ceiling = admissible_rate_bracket()
    res = sweep_phagocytic_l4_closure()
    claim = phagocytic_l4_claim()
    return {
        "nine_arm_kill_at_l4_corner_per_day": base,
        "nine_arm_multiple_of_bar": base / LYMPHOMA_BAR_PER_DAY,
        "l4_deficit_per_day": deficit,
        "minimum_phagocytic_rate_per_day": need,
        "admissible_rate_floor_per_day": floor,
        "admissible_rate_ceiling_per_day": ceiling,
        "margin_at_the_floor": floor / need,
        "sweep_verdict": res.verdict.name,
        "closing_share": res.closed_fraction,
        "decades_swept": res.decades_swept,
        "filters": {
            "p53_independence": the_target_executes_no_death_programme().passes,
            "antigen_independence": the_escape_operator_has_the_wrong_sign().passes,
        },
        "claim_grade": claim.provenance.grade.name,
        "claim_is_open": claim.is_open,
        "retention_independent": l4_closure_is_retention_independent()["retention_independent"],
        "imported_escape": IMPORTED_ESCAPE["mechanism"],
        "imported_escape_routed_to": IMPORTED_ESCAPE["where_it_belongs"],
        "fails_only_if": (
            f"the phagocytic arm's true canine rate is below {need:.4f}/day, which is "
            f"{floor / need:.2f}x below the floor of the more conservative of two independent "
            f"derivations -- or if CD47 is not expressed on canine nodal lymphoma, which one "
            f"immunohistochemical series on existing tissue would settle"
        ),
        "what_this_does_not_move": (
            "the program verdict. L5, L6, L7, L8 and L10 stay PARTIAL, the conjunction still "
            "fails, and the program is still NOT DURABLE. Closing L4 removes the one route that "
            "met the bar NOWHERE; it does not make the other five met everywhere."
        ),
    }


__all__ = [
    "IMPORTED_ESCAPE",
    "L4_CORNER_MOMP_RETENTION",
    "L4_CORNER_TRAITS",
    "LYMPHOMA_BAR_PER_DAY",
    "MARGIN_GUARD",
    "SOLE_CANINE_CD47_SOURCE",
    "FilterVerdict",
    "admissible_rate_bracket",
    "l4_closes_at",
    "l4_closure_is_retention_independent",
    "l4_deficit_per_day",
    "minimum_phagocytic_rate_that_closes_l4",
    "nine_arm_kill_at_l4_corner",
    "phagocytic_l4_claim",
    "sweep_phagocytic_l4_closure",
    "the_arm_rests_on_one_paper",
    "the_escape_operator_has_the_wrong_sign",
    "the_imported_escape_is_not_apoptosis_resistance",
    "the_target_executes_no_death_programme",
    "what_the_phagocytic_closure_moves",
]
