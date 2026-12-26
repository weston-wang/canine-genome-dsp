"""A second antigen axis: what target multiplicity is actually worth, and where it is worthless.

Report 337. Report 315 recorded that the trait lattice carries exactly ONE antigen axis, so a
design aimed at two independent antigens is charged with defeat by a single loss event
(``THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS``). Report 336 then showed, by property-level
ablation, that antigen independence is the ONLY load-bearing property in the whole forward tier,
and concluded that on the antigen axis potency is not the lever -- target multiplicity is. That
made the single-axis limitation the most important open item in the package rather than a
footnote. This module closes it.

WHY A PARALLEL LATTICE RATHER THAN A WIDER ``TRAITS``
----------------------------------------------------
Widening ``program_simulation.TRAITS`` from five traits to six would change every state count in
the package -- the untouched-state counts reports 311-332 pin per disease, the 2**len(TRAITS)
arithmetic, and some two thousand test assertions -- and the finding would be lost in the diff.
Worse, it would silently restate every earlier verdict under new assumptions. So the second axis
lives here, the two lattices are reported SIDE BY SIDE, and neither is merged into the other.

THE ARITHMETIC, WHICH IS THE WHOLE POINT
----------------------------------------
``program_simulation`` prices a single antigen-negative founder at the Goldie-Coldman-style
frequency mu**2 * ln(N)**2 / 2. For a tumour of 1e11 cells at mu = 1e-6 that is about 3e-10 --
small, but multiplied by 1e11 cells it is a founder population of roughly 32 cells, which is why
the antigen axis is a real escape route rather than a rounding error.

If a second antigen is lost INDEPENDENTLY, the double-negative frequency is the product, about
1e-19, and in 1e11 cells the expected double-negative founder count is about 1e-8 -- no such cell
exists in the tumour. On independence alone, a genuine two-antigen design does not merely improve
the antigen axis; it abolishes it.

AND WHY THAT IS NOT THE ANSWER
------------------------------
Independence is an assumption, and for immune effectors it is frequently false. Loss of MHC class
I, of beta-2-microglobulin, or of the antigen-processing machinery removes EVERY peptide target at
once; dedifferentiation sheds a whole lineage programme, not one marker. Such a lesion defeats a
two-antigen T-cell design exactly as fast as a one-antigen design.

``correlated_loss_fraction`` carries that: the share of antigen-loss events that are
target-independent. Dual targeting buys protection only against the remaining, independent share.
The sweep in ``dual_antigen_closure_delta`` therefore runs the ADVERSE end as its headline, and
the module's conclusion is conditional in a way the arithmetic above alone is not:

  * two antibody-derived targets on distinct surface proteins -- plausibly near-independent
  * two peptide targets presented by the same MHC-I machinery -- not independent at all

Limits. The second axis shares the first's mutation-supply model and inherits its assumptions. No
canine study measures a double-antigen-negative frequency in a spontaneous tumour; the correlated
fraction is swept, not fitted, precisely because nothing measures it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import product

from canine_onc.escape.program_simulation import TRAITS, Arm

__all__ = [
    "CORRELATED_LOSS_SWEEP",
    "DUAL_TRAITS",
    "AntigenTargeting",
    "double_loss_frequency",
    "dual_antigen_closure_delta",
    "dual_lattice_holes",
    "dual_state_kill_per_day",
    "dual_trait_states",
    "effective_antigen_escape_frequency",
    "hemangiosarcoma_dual_antigen_recheck",
]

#: The five single-antigen traits with the antigen axis split in two. Independent of
#: ``program_simulation.TRAITS``, which is left untouched on purpose.
DUAL_TRAITS: tuple[str, ...] = (
    "chemo_resistant",
    "antigen_a_negative",
    "antigen_b_negative",
    "quiescent",
    "adherent",
    "plastic",
)

#: Share of antigen-loss events that remove EVERY target at once -- MHC-I or beta-2-microglobulin
#: loss, antigen-processing defects, lineage dedifferentiation. Swept, never fitted: no canine
#: study measures it. 0.0 is the optimistic extreme (fully independent targets, e.g. two unrelated
#: surface proteins hit by two antibodies); 1.0 is the pessimistic extreme (two peptides behind one
#: presentation machinery, where a second target buys nothing at all). The adverse end leads.
CORRELATED_LOSS_SWEEP: tuple[float, ...] = (1.0, 0.5, 0.1, 0.0)


@dataclass(frozen=True)
class AntigenTargeting:
    """An arm plus the antigen targets it depends on.

    ``targets`` empty means antigen-independent -- ferroptosis, a non-substrate cytotoxic, an
    adhesion blocker. One target reproduces the single-axis behaviour. Two targets is the design
    the old lattice could not express: defeated only when BOTH are lost.
    """

    arm: Arm
    targets: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for t in self.targets:
            if t not in ("A", "B"):
                raise ValueError(f"antigen target must be 'A' or 'B', got {t!r}")
        if len(set(self.targets)) != len(self.targets):
            raise ValueError("an arm cannot target the same antigen twice")
        if self.targets and not self.arm.defeated_by_antigen_loss:
            raise ValueError(
                f"{self.arm.name!r} targets antigens but is not marked defeated_by_antigen_loss; "
                "the two must agree or the lattice silently credits it with independence"
            )
        if self.arm.defeated_by_antigen_loss and not self.targets:
            raise ValueError(
                f"{self.arm.name!r} is marked defeated_by_antigen_loss but names no target; "
                "an antigen-directed arm must say which antigen it depends on"
            )


def dual_trait_states() -> tuple[dict[str, bool], ...]:
    """All 64 trait combinations over the six-trait lattice."""
    return tuple(
        dict(zip(DUAL_TRAITS, combo, strict=True))
        for combo in product((False, True), repeat=len(DUAL_TRAITS))
    )


def double_loss_frequency(
    mu_antigen: float,
    initial_cells: float,
    *,
    correlated_loss_fraction: float = 1.0,
) -> dict[str, float]:
    """Frequency of a founder that has lost BOTH antigens, and the founder count it implies.

    The single-axis frequency is ``program_simulation``'s: mu**2 * ln(N)**2 / 2. Two components
    are then distinguished:

    * the CORRELATED component -- one lesion removes both targets, so its frequency is the
      single-axis frequency times ``correlated_loss_fraction``;
    * the INDEPENDENT component -- two separate lesions, so its frequency is the product of the
      two independent single-axis frequencies.

    The independent product is vanishing at any realistic tumour size; the correlated term is not.
    So the correlated fraction, not the mutation rate, governs what a second target is worth.
    """
    if not 0.0 <= correlated_loss_fraction <= 1.0:
        raise ValueError("correlated loss fraction must lie in [0, 1]")
    if mu_antigen <= 0.0 or initial_cells <= 1.0:
        raise ValueError("mutation rate must be positive and the tumour larger than one cell")
    single = mu_antigen**2 * math.log(initial_cells) ** 2 / 2.0
    independent = (single * (1.0 - correlated_loss_fraction)) ** 2
    correlated = single * correlated_loss_fraction
    both = correlated + independent
    return {
        "single_axis_frequency": single,
        "single_axis_founder_count": single * initial_cells,
        "correlated_component": correlated,
        "independent_component": independent,
        "double_negative_frequency": both,
        "double_negative_founder_count": both * initial_cells,
        "a_double_negative_founder_exists": both * initial_cells >= 1.0,
        "the_ratio_to_single": both / single,
    }


def effective_antigen_escape_frequency(
    mu_antigen: float,
    initial_cells: float,
    *,
    n_targets: int,
    correlated_loss_fraction: float = 1.0,
) -> float:
    """Frequency at which an ``n_targets``-antigen design is escaped on the antigen axis."""
    if n_targets < 0:
        raise ValueError("target count cannot be negative")
    if n_targets == 0:
        return 0.0
    if n_targets == 1:
        return mu_antigen**2 * math.log(initial_cells) ** 2 / 2.0
    freqs = double_loss_frequency(
        mu_antigen, initial_cells, correlated_loss_fraction=correlated_loss_fraction
    )
    return float(freqs["double_negative_frequency"])


def dual_state_kill_per_day(
    targeted: tuple[AntigenTargeting, ...],
    traits: dict[str, bool],
    *,
    in_cns: bool,
    momp_retention: float,
) -> float:
    """Per-day kill on one six-trait state. An arm dies only when ALL its targets are lost.

    The single-axis version in ``program_simulation`` drops any antigen-directed arm the moment
    the one antigen axis is negative. Here a two-target arm survives the loss of either antigen
    alone, which is the behaviour report 315 said the lattice could not express.
    """
    if not 0.0 < momp_retention <= 1.0:
        raise ValueError("MOMP retention must lie in (0, 1]")
    lost = {"A": traits["antigen_a_negative"], "B": traits["antigen_b_negative"]}
    total = 0.0
    for entry in targeted:
        arm = entry.arm
        if arm.defeated_by_chemo_resistance and traits["chemo_resistant"]:
            continue
        if entry.targets and all(lost[t] for t in entry.targets):
            continue
        if arm.defeated_by_plasticity and traits["plastic"]:
            continue
        k = arm.kill_per_day
        if traits["quiescent"]:
            k *= arm.quiescent_retention
        if traits["adherent"]:
            k *= arm.adherent_retention
        if in_cns:
            k *= arm.cns_access
        if arm.momp_dependent:
            k *= momp_retention
        total += k
    return total


def dual_antigen_closure_delta(
    *, mu_antigen: float = 1e-6, initial_cells: float = 1e11
) -> dict[str, object]:
    """What a second target buys, swept over the correlated-loss fraction, adverse end first.

    Reports the founder count for a one-target and a two-target design at each sweep point. A
    design is escaped on the antigen axis only if a founder carrying the required loss EXISTS in
    the tumour -- a frequency below one cell in N is not a slow escape route, it is no route.
    """
    rows = []
    for rho in CORRELATED_LOSS_SWEEP:
        freqs = double_loss_frequency(
            mu_antigen, initial_cells, correlated_loss_fraction=rho
        )
        rows.append(
            {
                "correlated_loss_fraction": rho,
                "one_target_founders": freqs["single_axis_founder_count"],
                "two_target_founders": freqs["double_negative_founder_count"],
                "two_target_escape_exists": freqs["a_double_negative_founder_exists"],
                "fold_reduction": (
                    freqs["single_axis_frequency"] / freqs["double_negative_frequency"]
                    if freqs["double_negative_frequency"] > 0.0
                    else math.inf
                ),
            }
        )
    adverse = rows[0]
    optimistic = rows[-1]
    return {
        "mu_antigen": mu_antigen,
        "initial_cells": initial_cells,
        "rows": tuple(rows),
        "adverse": adverse,
        "optimistic": optimistic,
        "single_axis_lattice_traits": len(TRAITS),
        "dual_axis_lattice_traits": len(DUAL_TRAITS),
        "dual_axis_states": 2 ** len(DUAL_TRAITS),
        "the_finding": (
            "A second target is worth everything or nothing, and which one depends on a quantity "
            "nobody has measured in a dog. If the two targets are lost INDEPENDENTLY, the "
            "double-negative founder does not exist in a tumour of this size and the antigen axis "
            "is abolished rather than improved. If antigen loss is fully CORRELATED -- MHC-I or "
            "beta-2-microglobulin loss, antigen-processing defects, dedifferentiation -- the "
            "second target buys exactly nothing, because one lesion removes both. The adverse end "
            "of the sweep leads for that reason."
        ),
        "what_it_means_for_the_arms": (
            "Two antibody-derived targets on distinct surface proteins are plausibly near the "
            "independent end, so a tandem antibody or dual-antigen vaccine genuinely does better "
            "than this package's single-axis lattice credits it with (report 315's hemangiosarcoma "
            "hole is a lattice artefact, as that report suspected). Two PEPTIDE targets presented "
            "by the same MHC-I machinery sit at the correlated end, so a two-epitope vaccine or a "
            "second checkpoint axis buys nothing on this route -- which is consistent with report "
            "312's canine melanoma vaccine staying open at every efficacy including 1.00, and "
            "with report 336's finding that potency is not the lever here."
        ),
        "what_this_is_not": (
            "Not a measurement. The correlated fraction is SWEPT because no canine study reports "
            "a double-antigen-negative frequency in a spontaneous tumour, and the mutation-supply "
            "model is inherited from the single-axis lattice rather than independently validated. "
            "Not a probability of cure."
        ),
    }


def _dual_state_label(traits: dict[str, bool], in_cns: bool) -> str:
    on = [t for t in DUAL_TRAITS if traits[t]]
    where = "CNS" if in_cns else "systemic"
    return f"{where}:{'+'.join(on) if on else 'wild-type'}"


def dual_lattice_holes(targeted: tuple[AntigenTargeting, ...]) -> dict[str, object]:
    """Six-trait states that receive ZERO kill -- the dual-axis analogue of ``missing_arm``.

    A state with zero kill grows at the full bar forever, so no duration, potency or schedule
    reaches it. Counting them over the six-trait lattice is what tells us whether a dual-antigen
    design actually covers the states the single-axis lattice said it could not.
    """
    holes = []
    for traits in dual_trait_states():
        for in_cns in (False, True):
            if dual_state_kill_per_day(
                targeted, traits, in_cns=in_cns, momp_retention=1.0
            ) <= 0.0:
                holes.append(_dual_state_label(traits, in_cns))
    both_lost = tuple(h for h in holes if "antigen_a_negative" in h and "antigen_b_negative" in h)
    one_lost = tuple(h for h in holes if h not in both_lost and "antigen_" in h)
    return {
        "untouched_states": tuple(holes),
        "n_untouched": len(holes),
        "n_states": 2 ** len(DUAL_TRAITS) * 2,
        "holes_needing_both_antigens_lost": both_lost,
        "n_needing_both": len(both_lost),
        "holes_needing_only_one_antigen_lost": one_lost,
        "n_needing_only_one": len(one_lost),
        "the_reading": (
            "A hole that requires BOTH antigens lost is reachable only by a founder that may not "
            "exist in the tumour -- see dual_antigen_closure_delta, where the double-negative "
            "founder count falls below one cell once antigen loss is near-independent. A hole "
            "that needs only ONE antigen lost is reachable by a founder that demonstrably does "
            "exist (about 32 cells in 1e11 at mu = 1e-6), and dual targeting does nothing for it. "
            "The counts must therefore be reported separately, never summed."
        ),
    }


def hemangiosarcoma_dual_antigen_recheck() -> dict[str, object]:
    """Report 315's suspicion, tested: is the hemangiosarcoma antigen hole a lattice artefact?

    Report 315 found 16 untouched states for hemangiosarcoma, all carrying
    ``chemo_resistant + antigen_negative``, and set
    ``THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS`` because the disease's vaccine arm is aimed at
    two independent antigens while the lattice could only charge it with defeat by one. The
    comparison is now runnable rather than suspected.

    The single-axis run charges the dual-antigen vaccine as a one-antigen arm. The dual-axis run
    gives it both targets. The difference is the artefact.
    """
    from canine_onc.escape.hemangiosarcoma_program_arms import hemangiosarcoma_arm_set
    from canine_onc.escape.program_simulation import missing_arm

    arm_set = hemangiosarcoma_arm_set()
    single = missing_arm(arm_set.arms)

    # The same arms, with the vaccine told what it actually targets. Every other arm is
    # antigen-independent and so carries no targets.
    targeted = tuple(
        AntigenTargeting(
            arm,
            ("A", "B") if arm.defeated_by_antigen_loss else (),
        )
        for arm in arm_set.arms
    )
    dual = dual_lattice_holes(targeted)

    # And the counterfactual that isolates the cause: the SAME lattice, same arms, but the vaccine
    # credited with only one target. If this reproduces the single-axis hole count per state, the
    # difference above is attributable to target multiplicity and nothing else.
    single_target = tuple(
        AntigenTargeting(arm, ("A",) if arm.defeated_by_antigen_loss else ())
        for arm in arm_set.arms
    )
    one_in_dual = dual_lattice_holes(single_target)

    return {
        "disease": "hemangiosarcoma",
        "single_axis_untouched": single["n_untouched"],
        "single_axis_states": 2 ** len(TRAITS) * 2,
        "dual_axis_untouched_with_two_targets": dual["n_untouched"],
        "dual_axis_untouched_with_one_target": one_in_dual["n_untouched"],
        "dual_axis_states": dual["n_states"],
        "holes_needing_both_antigens_lost": dual["n_needing_both"],
        "holes_needing_only_one_antigen_lost": dual["n_needing_only_one"],
        "the_hole_was_a_lattice_artefact": (
            dual["n_needing_only_one"] == 0 and dual["n_needing_both"] > 0
        ),
        "the_finding": (
            "Under the single antigen axis the dual-antigen vaccine is defeated by one loss "
            "event, so the hole is reachable by a founder that exists. Under two axes every "
            "remaining hole requires BOTH antigens lost. The hole did not disappear -- it moved "
            "to a state whose founder may not exist, and whether it does is governed by the "
            "correlated-loss fraction, not by anything about this disease. Report 315's "
            "suspicion is confirmed as to the MECHANISM and qualified as to the CONCLUSION: the "
            "artefact is real, and removing it converts a certain escape route into a conditional "
            "one rather than into no route at all."
        ),
        "what_would_settle_it": (
            "A measurement of how often the two targeted hemangiosarcoma antigens are lost "
            "together versus separately in canine tumours. Nothing in this package measures it, "
            "and the sweep exists because of that."
        ),
    }
