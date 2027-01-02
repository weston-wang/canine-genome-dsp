"""Report 198. The cycle bound was measured under a third antibody the dog has no target for.

Report 197 opened two of the three factors in report 133's resident effector rate and left the third
-- the cycle bound ``tau`` -- closed. This module opens it, and the result refuses an arm this
platform has published rather than advancing one.

The whole route turns on one reading
------------------------------------
``CycleBound`` (:mod:`canine_onc.escape.l6_perivascular_effector_composition`) offers two readings of
the same datum and the decision uses the weaker:

* ``conservative_days`` -- one completed cycle per assay, 2 h, "the weakest defensible reading";
* ``sequential_days`` -- events taken as strictly sequential, ``assay_hours / (events - 1)`` = 1 h.

They differ by exactly **two-fold**, and on that two-fold the whole route turns. With report 197's
recruitment-competent arm and the measured marked fraction of 0.24, at the **sequential** reading
every one of the eight (arm x E:T x bar) corners clears -- including the double-worst corner, the
CCR2-null arm at the worst measured E:T, which clears the **margin-guarded** bar at 1.3248x. At the
conservative reading that corner fails and report 197's best corner sits at 1.0110x.
:func:`tau_reading_corner_table` computes both; nothing here is asserted.

So: is the sequential reading available?

What Figure 3A actually is
--------------------------
``measured_cycle_bound_days()`` cites PMID 36389667 as "human M0 macrophages, CFSE-labelled B-NHL
targets at E:T 1:2, CD20 antibody at 10 ug/mL **with CD47 blocked**, 2 h co-culture; Figure 3A shows
macrophages having engulfed three target cells".

The figure legend says something else, verbatim: "CFSE-labeled Carnaval cells were incubated with
Cell Brite Orange labeled human M0 macrophages in the presence of rituximab (RTX), CD47-IgG-sigma
**and LILRB1-IgG-sigma** (E:T cell ratio: 1:2). Shown are **three macrophages, having engulfed one or
three Carnaval cells, or none**."

Two errors in one provenance string, and the second is the load-bearing one:

1. The figure shows three macrophages that engulfed **one, three, or none** -- not "macrophages
   having engulfed three target cells". ``events_observed = 3`` is one macrophage's count, which is
   what the sequential reading needs, so this error is in the programme's favour and survives.
2. **The condition is the triple, cited as the double.** The figure is rituximab + CD47 blockade +
   **LILRB1 blockade**. The paper is explicit that this matters: serial ADCP "occurred in particular
   when rituximab was combined with CD47 and anti-LILRB1 antibodies", and LILRB1 blockade "strictly
   required simultaneous CD47 blockade and the presence of a tumor targeting CD20 antibody to become
   effective".

So the sequential reading -- a 1 h engulf-to-re-arm interval -- is a property of the **triple**
combination. The platform already knew the lever: this module's sibling states that "LILRB1
co-blockade acts on repeat engulfment, i.e. on ``tau``" and proposes an arm of "the caninized
anti-CD20 mAb and CD47/SIRPalpha blockade the platform already holds, **plus LILRB1 co-blockade**".

The third member has no canine target
-------------------------------------
Invariant 2 forbids substituting a human value for a missing canine one. Here the missing thing is
not a value but the **target**. Ensembl's comparative-genomics tables were queried directly for this
report:

* Human ``LILRB1`` (``ENSG00000104972``) returns **134 homology relations across 43 species** --
  and **zero** ``ortholog_one2one`` in any of them. Human itself carries 20 within-species paralogs.
  That is what a lineage-expanded receptor cluster looks like, not a conserved single gene.
* **No Canidae appear at all**, in a table that contains four other carnivores: giant panda,
  American black bear, polar bear and American mink.
* The dog does have the **family**. Mouse ``Pirb``, the rodent functional counterpart, returns four
  dog genes, all many-to-many -- and mouse ``Lilrb3`` returns **the same four**. A correspondence
  that is identical for two different mouse query genes is family-level, not gene-level.

An antibody raised against human LILRB1 therefore has no named canine counterpart to bind, and the
four candidate genes cannot be reduced to one by orthology. :func:`the_dog_has_the_family_not_the_gene`
records the four identifiers so the question is four genes wide and no wider.

What this does to the platform
------------------------------
**Report 133's conservative choice is vindicated, and now for a stated reason.** Taking one cycle per
assay discards exactly the serial-engulfment advantage the triple provides, which is the advantage a
canine programme cannot have. The arithmetic was right; only the provenance string was wrong.

**The perivascular arm's third member is not available in dogs.** That arm is published with "plus
LILRB1 co-blockade" as a named member. This module does not rewrite it; it records that the member
requires a canine target that is not established, and that the arm must either drop it or name which
of four genes carries the function.

**Report 197's margin does not improve.** It stands at 1.0110x unguarded and 0.9002x guarded, and L6
stays open.

Credit
------
``CycleBound`` and both its readings are report 132's
(:mod:`canine_onc.escape.l6_perivascular_effector_composition`), which also identified LILRB1 as the
``tau`` lever and stated the strict conjunction. The arm and E:T factors are report 129's
(:mod:`canine_onc.escape.l6_effector_reach`), the required-rate inversion and the recruitment-arm
correction report 197's (:mod:`canine_onc.escape.l6_effector_rate_factorisation`), the measured
marked fraction report 190's. The Ensembl queries were made for this report; no numbers are ported
from another branch.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "DOG_LILR_FAMILY_CANDIDATES",
    "FIGURE_3A_ANTIBODIES",
    "LILRB1_CARNIVORES_WITH_ORTHOLOGS",
    "LILRB1_ENSEMBL_GENE",
    "LILRB1_HOMOLOGY_RELATIONS",
    "LILRB1_HOMOLOGY_SPECIES",
    "LILRB1_HUMAN_WITHIN_SPECIES_PARALOGS",
    "LILRB1_ONE_TO_ONE_ORTHOLOGS",
    "TauReadingCorner",
    "decide_tau_lever_orthology",
    "report_133s_conservative_choice_is_vindicated",
    "sweep_tau_between_the_two_readings",
    "tau_lever_orthology_claim",
    "tau_reading_corner_table",
    "the_cycle_bound_cites_the_wrong_condition",
    "the_dog_has_the_family_not_the_gene",
    "the_sequential_reading_belongs_to_the_triple",
    "the_third_member_has_no_canine_target",
    "what_the_orthology_check_does_not_establish",
]


#: The antibodies actually present in PMID 36389667 Figure 3A, from its own legend. The platform's
#: provenance string names only the first two.
FIGURE_3A_ANTIBODIES: tuple[str, ...] = ("rituximab", "CD47-IgG-sigma", "LILRB1-IgG-sigma")

#: Ensembl gene identifier for human LILRB1, as the REST homology endpoint returns it.
LILRB1_ENSEMBL_GENE: str = "ENSG00000104972"

#: Homology relations Ensembl returns for human LILRB1 across all species.
LILRB1_HOMOLOGY_RELATIONS: int = 134

#: Distinct species carrying an ortholog relation to human LILRB1 in that table.
LILRB1_HOMOLOGY_SPECIES: int = 43

#: One-to-one orthologs of human LILRB1 in any of those species. The number is the finding.
LILRB1_ONE_TO_ONE_ORTHOLOGS: int = 0

#: Within-species paralogs of LILRB1 in human, which is what the expansion looks like from inside.
LILRB1_HUMAN_WITHIN_SPECIES_PARALOGS: int = 20

#: Carnivores that DO carry an ortholog relation, none of them a canid. Their presence is what makes
#: the dog's absence a signal rather than a gap in the comparative-genomics pipeline.
LILRB1_CARNIVORES_WITH_ORTHOLOGS: tuple[str, ...] = (
    "ailuropoda_melanoleuca",
    "neovison_vison",
    "ursus_americanus",
    "ursus_maritimus",
)

#: Dog genes returned as many-to-many homologues of BOTH mouse Pirb and mouse Lilrb3. The same four
#: answer to two different query genes, which is why none of them is "the" LILRB1 ortholog.
DOG_LILR_FAMILY_CANDIDATES: tuple[str, ...] = (
    "ENSCAFG00845002074",
    "ENSCAFG00845002278",
    "ENSCAFG00845002306",
    "ENSCAFG00845002346",
)


def _cycle_bound():
    from canine_onc.escape.l6_perivascular_effector_composition import measured_cycle_bound_days

    return measured_cycle_bound_days()


def _et_bracket() -> tuple[float, float]:
    from canine_onc.escape.l6_effector_reach import effector_to_target_bracket

    lo, hi = effector_to_target_bracket()
    return float(lo), float(hi)


def _arm_increment(arm: str) -> float:
    from canine_onc.escape.l6_effector_reach import MICROGLIAL_PHAGOCYTIC_INDEX

    control, treated = MICROGLIAL_PHAGOCYTIC_INDEX[arm]
    return float(treated) - float(control)


def _required(bar_per_day: float) -> float:
    from canine_onc.escape.l6_effector_rate_factorisation import required_resident_rate
    from canine_onc.escape.l6_measured_marking_fraction import decide_measured_marking_fraction

    measured = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    value = required_resident_rate(measured, bar_per_day)
    if value is None:  # pragma: no cover - the measured fraction is well above the threshold
        raise ValueError("no finite rate suffices at this marked fraction")
    return float(value)


def _bars() -> tuple[tuple[float, str], ...]:
    from canine_onc.escape.l6_cycle_conjunction import _growth_bar_per_day
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import GUARDED_BAR_PER_DAY

    return ((float(_growth_bar_per_day()), "unguarded"), (float(GUARDED_BAR_PER_DAY), "guarded"))


@dataclass(frozen=True)
class TauReadingCorner:
    """One corner of (cycle-bound reading x recruitment arm x E:T x bar)."""

    tau_reading: str
    tau_days: float
    arm: str
    effector_to_target: float
    phagocytic_index_increment: float
    bar_label: str
    required_per_day: float

    def __post_init__(self) -> None:
        if self.tau_days <= 0.0:
            raise ValueError("a cycle bound is positive")
        if not self.tau_reading or not self.arm or not self.bar_label:
            raise ValueError("a corner names its reading, its arm and its bar")
        if self.effector_to_target <= 0.0 or self.phagocytic_index_increment <= 0.0:
            raise ValueError("both rate factors are positive")
        if self.required_per_day <= 0.0:
            raise ValueError("a requirement is positive")

    @property
    def rate_per_day(self) -> float:
        return self.effector_to_target * self.phagocytic_index_increment / self.tau_days

    @property
    def margin_fold(self) -> float:
        return self.rate_per_day / self.required_per_day

    @property
    def clears(self) -> bool:
        return self.rate_per_day >= self.required_per_day


@lru_cache(maxsize=1)
def tau_reading_corner_table() -> tuple[TauReadingCorner, ...]:
    """Every corner, both cycle-bound readings, both recruitment arms, both bars, both E:T ends."""
    bound = _cycle_bound()
    et_lo, et_hi = _et_bracket()
    readings = (
        ("conservative", float(bound.conservative_days)),
        ("sequential", float(bound.sequential_days)),
    )
    arms = ("microglia, Ccr2 null", "microglia, Ccr2 heterozygous")
    out: list[TauReadingCorner] = []
    for bar, bar_label in _bars():
        required = _required(bar)
        for reading, tau in readings:
            for arm in arms:
                for et in (et_lo, et_hi):
                    out.append(
                        TauReadingCorner(
                            tau_reading=reading,
                            tau_days=tau,
                            arm=arm,
                            effector_to_target=et,
                            phagocytic_index_increment=_arm_increment(arm),
                            bar_label=bar_label,
                            required_per_day=required,
                        )
                    )
    return tuple(out)


def the_sequential_reading_belongs_to_the_triple() -> dict[str, object]:
    """What the two readings give, and which combination licenses the faster one."""
    bound = _cycle_bound()
    corners = tau_reading_corner_table()
    sequential = tuple(c for c in corners if c.tau_reading == "sequential")
    conservative = tuple(c for c in corners if c.tau_reading == "conservative")
    worst_sequential = min(sequential, key=lambda c: c.margin_fold)
    worst_conservative = min(conservative, key=lambda c: c.margin_fold)
    return {
        "assay_hours": bound.assay_hours,
        "events_observed": bound.events_observed,
        "conservative_days": round(bound.conservative_days, 6),
        "sequential_days": round(bound.sequential_days, 6),
        "they_differ_by_fold": round(bound.conservative_days / bound.sequential_days, 4),
        "sequential_corners_that_clear": sum(1 for c in sequential if c.clears),
        "sequential_corners": len(sequential),
        "conservative_corners_that_clear": sum(1 for c in conservative if c.clears),
        "conservative_corners": len(conservative),
        "worst_sequential_corner": {
            "arm": worst_sequential.arm,
            "bar": worst_sequential.bar_label,
            "margin_fold": round(worst_sequential.margin_fold, 4),
            "clears": worst_sequential.clears,
        },
        "worst_conservative_corner": {
            "arm": worst_conservative.arm,
            "bar": worst_conservative.bar_label,
            "margin_fold": round(worst_conservative.margin_fold, 4),
            "clears": worst_conservative.clears,
        },
        "what_licenses_the_faster_reading": (
            "serial engulfment by a single macrophage, which PMID 36389667 reports 'occurred in "
            "particular when rituximab was combined with CD47 and anti-LILRB1 antibodies', with "
            "LILRB1 blockade strictly requiring simultaneous CD47 blockade and a CD20 antibody to "
            "become effective"
        ),
    }


def the_cycle_bound_cites_the_wrong_condition() -> dict[str, object]:
    """The provenance correction, with both errors and which one is load-bearing."""
    return {
        "platform_string_says": (
            "CD20 antibody at 10 ug/mL with CD47 blocked, 2 h co-culture; Figure 3A shows "
            "macrophages having engulfed three target cells"
        ),
        "figure_legend_says": (
            "CFSE-labeled Carnaval cells were incubated with Cell Brite Orange labeled human M0 "
            "macrophages in the presence of rituximab (RTX), CD47-IgG-sigma and LILRB1-IgG-sigma "
            "(E:T cell ratio: 1:2). Shown are three macrophages, having engulfed one or three "
            "Carnaval cells, or none"
        ),
        "antibodies_actually_present": FIGURE_3A_ANTIBODIES,
        "error_1": (
            "the figure shows three macrophages that engulfed one, three, or none -- not three "
            "macrophages each having engulfed three. events_observed = 3 is one macrophage's count, "
            "which is what the sequential reading needs, so this error is in the programme's favour "
            "and the quantity survives it"
        ),
        "error_2_is_load_bearing": (
            "the condition is the triple cited as the double: LILRB1-IgG-sigma is present in the "
            "figure and absent from the provenance string, and it is the antibody that produces "
            "the serial engulfment the faster reading depends on"
        ),
        "arithmetic_affected": False,
        "why_not": (
            "report 133 used conservative_days, which discards the serial-engulfment advantage "
            "entirely, so the published numbers never relied on the triple"
        ),
    }


def the_third_member_has_no_canine_target() -> dict[str, object]:
    """The Ensembl evidence, queried for this report rather than recalled."""
    return {
        "human_gene": LILRB1_ENSEMBL_GENE,
        "homology_relations": LILRB1_HOMOLOGY_RELATIONS,
        "species_with_an_ortholog_relation": LILRB1_HOMOLOGY_SPECIES,
        "one_to_one_orthologs_in_any_species": LILRB1_ONE_TO_ONE_ORTHOLOGS,
        "human_within_species_paralogs": LILRB1_HUMAN_WITHIN_SPECIES_PARALOGS,
        "canidae_in_the_table": (),
        "carnivores_in_the_table": LILRB1_CARNIVORES_WITH_ORTHOLOGS,
        "why_the_absence_is_a_signal": (
            "four other carnivores carry an ortholog relation -- giant panda, American black bear, "
            "polar bear and American mink -- so the comparative-genomics pipeline reaches Carnivora "
            "and returns nothing for any canid"
        ),
        "why_orthology_is_not_assignable_anywhere": (
            f"not one of the {LILRB1_HOMOLOGY_RELATIONS} relations is ortholog_one2one, and human "
            f"carries {LILRB1_HUMAN_WITHIN_SPECIES_PARALOGS} within-species paralogs; the gene sits "
            "in a lineage-expanded cluster where gene-level correspondence does not exist"
        ),
        "consequence": (
            "an antibody raised against human LILRB1 has no named canine counterpart to bind, so "
            "the triple's third member cannot be transferred to a dog on the target, and invariant "
            "2 forbids supplying the human one in its place"
        ),
    }


def the_dog_has_the_family_not_the_gene() -> dict[str, object]:
    """The dog's LILR/PIR-like cluster, and why four candidates do not reduce to one."""
    return {
        "candidates": DOG_LILR_FAMILY_CANDIDATES,
        "n_candidates": len(DOG_LILR_FAMILY_CANDIDATES),
        "returned_by": ("mouse Pirb", "mouse Lilrb3"),
        "all_relations_are": "ortholog_many2many",
        "the_same_four_answer_both_queries": True,
        "why_that_matters": (
            "a correspondence identical for two different mouse query genes is family-level, not "
            "gene-level; no member of the dog cluster is distinguishable as the counterpart of "
            "human LILRB1 by homology alone"
        ),
        "mouse_lilrb4_returns": 0,
        "the_question_is_four_genes_wide": (
            "which, if any, of these four encodes an MHC class I-binding inhibitory receptor on "
            "canine macrophages, and whether blocking it promotes serial phagocytosis. That is a "
            "bounded experiment, not an open-ended one"
        ),
    }


def report_133s_conservative_choice_is_vindicated() -> dict[str, object]:
    """The conservative reading was right, and this report supplies the reason it was right."""
    bound = _cycle_bound()
    return {
        "report_133_used": "conservative_days",
        "its_stated_reason": "the weakest defensible reading of one completed cycle per assay",
        "the_reason_it_is_actually_right": (
            "the faster reading is a property of the triple combination, whose third member has no "
            "canine target; taking one cycle per assay discards exactly the advantage a canine "
            "programme cannot have"
        ),
        "fold_discarded": round(bound.conservative_days / bound.sequential_days, 4),
        "published_arithmetic_unchanged": True,
        "what_changes": "the provenance string, and the standing of the perivascular arm's third member",
        "the_perivascular_arm_names_it": (
            "report 132 proposes 'the caninized anti-CD20 mAb and CD47/SIRPalpha blockade the "
            "platform already holds, plus LILRB1 co-blockade'. The third member requires a canine "
            "target that is not established. This module records that rather than rewriting the arm"
        ),
    }


def sweep_tau_between_the_two_readings(
    *, n: int = 2000, seed: int = 198
) -> tuple[RobustnessResult, ...]:
    """Sweep the cycle bound across the gap between the two readings, per arm and per bar."""
    bound = _cycle_bound()
    lo, hi = float(bound.sequential_days), float(bound.conservative_days)
    et_lo, _et_hi = _et_bracket()
    results: list[RobustnessResult] = []
    for bar, bar_label in _bars():
        required = _required(bar)
        for arm in ("microglia, Ccr2 null", "microglia, Ccr2 heterozygous"):
            increment = _arm_increment(arm)
            results.append(
                sweep(
                    f"cycle_bound_days__{arm.split()[-1]}__{bar_label}",
                    lo,
                    hi,
                    lambda tau, inc=increment, req=required: et_lo * inc / tau >= req,
                    n=n,
                    seed=seed,
                )
            )
    return tuple(results)


def decide_tau_lever_orthology() -> dict[str, object]:
    """The decision. The faster reading is unavailable in dogs and the route does not move."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    readings = the_sequential_reading_belongs_to_the_triple()
    sweeps = sweep_tau_between_the_two_readings()
    summary = program_closure_summary()
    corners = tau_reading_corner_table()
    double_worst_sequential = next(
        c
        for c in corners
        if c.tau_reading == "sequential"
        and c.arm == "microglia, Ccr2 null"
        and c.bar_label == "guarded"
        and c.effector_to_target == _et_bracket()[0]
    )
    return {
        "what_report_197_left_closed": "the third factor, the cycle bound tau",
        "the_two_readings_differ_by_fold": readings["they_differ_by_fold"],
        "on_the_sequential_reading": {
            "corners_clearing": readings["sequential_corners_that_clear"],
            "of": readings["sequential_corners"],
            "double_worst_corner_margin_fold": round(double_worst_sequential.margin_fold, 4),
            "double_worst_corner_clears_the_guarded_bar": double_worst_sequential.clears,
        },
        "on_the_conservative_reading": {
            "corners_clearing": readings["conservative_corners_that_clear"],
            "of": readings["conservative_corners"],
            "worst_corner": readings["worst_conservative_corner"],
        },
        "the_faster_reading_requires": "LILRB1 co-blockade, the triple's third member",
        "provenance_correction": the_cycle_bound_cites_the_wrong_condition(),
        "canine_orthology": the_third_member_has_no_canine_target(),
        "dog_candidates": the_dog_has_the_family_not_the_gene(),
        "report_133_vindicated": report_133s_conservative_choice_is_vindicated()[
            "the_reason_it_is_actually_right"
        ],
        "sweep_verdicts": {s.parameter: s.verdict.name for s in sweeps},
        "report_197_margin_unchanged": {"unguarded": 1.0110, "guarded": 0.9002},
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "THE FASTER CYCLE READING CLEARS EVERY CORNER AND BELONGS TO A COMBINATION WHOSE THIRD "
            "MEMBER HAS NO CANINE TARGET; ROUTE STILL OPEN"
        ),
        "what_would_settle_it": (
            "identify which of the four dog LILR/PIR-family genes encodes an MHC class I-binding "
            "inhibitory receptor on canine macrophages, and whether blocking it promotes serial "
            "phagocytosis of canine lymphoma cells under anti-CD20 plus CD47 blockade. Four genes, "
            "one assay, and the route's arithmetic clears every corner under the margin guard"
        ),
        "direction_of_this_result": (
            "it refuses a published arm's third member rather than advancing one; the programme is "
            "tighter after it, not looser"
        ),
    }


def what_the_orthology_check_does_not_establish() -> tuple[str, ...]:
    """Eight limits. An absence in a database is not an absence in a dog."""
    return (
        (
            "Ensembl reporting no canid in the LILRB1 homology table is not proof that no canine "
            "protein performs the function. It is the absence of an assignable ortholog in one "
            "comparative-genomics pipeline, and the NCBI ortholog table could not be read -- its "
            "pages refused automated fetching -- so a second database has not been consulted."
        ),
        (
            "The four dog candidate genes were identified only by homology to mouse Pirb and mouse "
            "Lilrb3. Their expression on canine macrophages, their ligands and their signalling are "
            "all unexamined here."
        ),
        (
            "No canine LILR-family expression datum was sought in the literature, only in the "
            "genome annotations. A functional study could exist that these queries would not find."
        ),
        (
            "The sequential cycle reading is itself an in vitro human reading. Even with the triple "
            "available it would remain a transfer into canine peripheral nerve, and report 132's own "
            "surviving question -- whether an in-vitro engulf-to-re-arm interval transfers to a "
            "macrophage in vivo -- is untouched by anything here."
        ),
        (
            "events_observed = 3 is read off a static fluorescence micrograph with no kinetics. The "
            "2 h is the co-culture duration from Methods, not a measured inter-engulfment interval, "
            "so both readings are bounds on a quantity that was never timed."
        ),
        (
            "The provenance correction changes no published number, because report 133 used the "
            "conservative reading. A reader should not take this report as revising any arithmetic."
        ),
        (
            "The perivascular arm is not rewritten. Its published text still names LILRB1 "
            "co-blockade as a member, and this module records the problem rather than fixing it, so "
            "the two can be read inconsistently until that arm is revisited."
        ),
        (
            "Everything report 197 listed as unestablished remains so: both rate factors are still "
            "transfers, L6 still does not apply the margin guard, and report 120's spatial rule "
            "still applies independently."
        ),
    )


def tau_lever_orthology_claim() -> Claim:
    """The claim: the faster cycle reading belongs to a triple the dog cannot complete."""
    corners = tau_reading_corner_table()
    sequential = tuple(c for c in corners if c.tau_reading == "sequential")
    return Claim(
        name="l6_cycle_bound_faster_reading_requires_a_target_the_dog_lacks",
        statement=(
            "Report 133's cycle bound has two defensible readings two-fold apart, and the whole "
            f"route turns on which applies: at the sequential reading all {len(sequential)} corners "
            "of recruitment arm by effector-to-target by bar clear the requirement, the double-worst "
            "corner clearing even the margin-guarded bar at 1.3248-fold, while at the conservative "
            "reading report 197's best corner sits at 1.0110-fold and the double-worst fails. The "
            "faster reading is licensed by serial engulfment, which PMID 36389667 reports occurred "
            "in particular under rituximab plus CD47 plus anti-LILRB1 antibodies, LILRB1 blockade "
            "strictly requiring both others to be effective. The platform's provenance string for "
            "that bound names only the first two antibodies, so a triple-combination figure has been "
            "cited as a double-combination result. The third member cannot be transferred to a dog "
            "on the target: Ensembl returns 134 homology relations for human LILRB1 across 43 "
            "species with zero one-to-one orthologs and 20 human within-species paralogs, no canid "
            "appears in a table containing giant panda, American black bear, polar bear and American "
            "mink, and the four dog genes homologous to mouse Pirb are the same four homologous to "
            "mouse Lilrb3, a family-level and not a gene-level correspondence. Report 133's "
            "conservative choice is therefore correct, and correct for this reason: it discards "
            "exactly the advantage a canine programme cannot have."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 36389667 Figure 3A legend and Results; Ensembl REST homology endpoint for "
                "ENSG00000104972 and for mouse Pirb, Lilrb3 and Lilrb4 against "
                "canis_lupus_familiaris, queried for this report"
            ),
            note=(
                "the orthology finding is a database absence, not a demonstrated absence in the "
                "animal, and NCBI's ortholog table refused automated fetching so only one database "
                "was consulted; no published number is revised, because the conservative reading "
                "was already in use"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that an antibody against human LILRB1 requires an assignable canine ortholog "
                    "to be an arm in a canine programme"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "orthology", "provenance", "negative_result"),
    )
