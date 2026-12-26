"""L6: the priming-arm residue, rewritten from a measurement gap into a modelling target.

Report 257. Report 256 named the priming arm's residue as an absent measurement -- "the programme
lacks a measured actin-throughput convertibility titration". That framing is wrong for an entirely
computational programme: the residue is not a measurement we are waiting for, it is a quantity to be
*modelled*. This report rewrites it as the modelling target it is and carries the model one step
further.

The target quantity
-------------------
Report 255 showed the three attribution branches are one continuum in the split ``p`` -- the fraction
of the trained metabolic-capacity increase that lands on the myosin-execution stage, ``1 - p`` on the
basal actin-polymerisation stage. The route clears the governing stratum when ``p`` is below the
per-row threshold ``p*``. Equivalently, it clears when the **actin stage absorbs at least**
``1 - p*`` **of the capacity increase**. So the modelling target is one number per governing row: the
minimum actin-convertibility portion that clears. Read live from report 255's thresholds, the three
fast governing rows (<= 1.0 d, where report 250 places the realised induction) clear when the actin
stage absorbs at least ~0.29, ~0.33 and ~0.42 of the increase.

The model: both stages convert through the same biosynthetic channel
--------------------------------------------------------------------
Report 169 *measured* that the myosin stage is convertible -- a trained enhancement raises myosin-II
execution throughput (NMM IIA abundance titration; blebbistatin ATPase). The mechanism it measured is
biosynthetic: trained immunity is a broad metabolic/epigenetic reprogramming (PMID 34740960) that
raises the abundance of the rate-limiting machinery. The basal actin stage is rate-limited by the
abundance of its own machinery (G-actin monomer pool, Arp2/3 nucleators; reports 252, 254), which is
supplied by the *same* biosynthetic channel. A reprogramming that raises one abundance pool is not
stage-selective for the other: there is no mechanism by which trained biosynthetic capacity would
raise NMM IIA abundance while leaving the G-actin / Arp2/3 pool untouched. So the model's expectation
is that the actin stage converts too, with a portion of order one-half, not of order zero.

Why this does not close the route
---------------------------------
The clearing portions are low (~0.29-0.42 for the fast rows) and the modelled expectation (~0.5) is
above them -- the natural expectation clears. But the model fixes the *existence* and *channel* of
actin convertibility, not its *magnitude relative to myosin*. Pinning ``p`` below ``p*`` needs the
stage-specific trained proteome -- how much a unit of trained capacity raises G-actin / Arp2/3
abundance versus NMM IIA abundance -- which is neither measured nor derivable from the polymer physics
of reports 252/254 (those fix that actin throughput *responds* to its pool, not the training-induced
*size* of the response). A myosin-selective trained proteome (``p`` above ``p*``) remains admissible,
so the model cannot exclude the failing region. Absent that, assigning ``p ~ 0.5`` would be an
assumption, and ``ClosureLedger`` refuses sub-bar closure. L6 stays PARTIAL; the programme stays NOT
DURABLE; no clearance value is set.

This is the honest terminal shape: the residue is a modelling target with a concrete, low threshold
and a favourable natural expectation, held open only by the un-pinned magnitude of a quantity whose
existence the model already establishes. Reported as a modelling target, not a measurement gap.

Credit: report 255 (``l6_the_split_continuum_is_priced``) for the continuum and the thresholds, read
live; reports 252, 254 for the actin-stage flux response; report 169/166 for the measured myosin
channel (PMID 34740960, 18332220). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.l6_the_split_continuum_is_priced import the_clearing_threshold_per_row

__all__ = [
    "BOTH_STAGES_CONVERT_THROUGH_ONE_BIOSYNTHETIC_CHANNEL",
    "THE_CLEARING_CONDITION_IS_A_LOW_ACTIN_PORTION",
    "THE_RESIDUE_IS_A_MODELLING_TARGET_NOT_A_MEASUREMENT_GAP",
    "ConvertibilityTarget",
    "both_stages_convert_through_one_channel",
    "convertibility_claim",
    "decide_the_convertibility_target",
    "the_actin_portion_to_clear",
    "the_clearing_actin_portions_per_fast_row",
    "the_natural_expectation_exceeds_the_low_portion",
    "what_this_modelling_does_not_establish",
]


# The realised induction is sub-day (report 250), so the governing rows are the fast ones.
_FAST_ROW_INDUCTIONS: tuple[float, ...] = (0.25, 0.5, 1.0)

# A plain mechanistic expectation, not a pinned value: a broad biosynthetic reprogramming raises both
# machinery pools, so neither stage's portion is near zero -- order one-half each.
_NATURAL_PORTION_EXPECTATION: float = 0.5


THE_RESIDUE_IS_A_MODELLING_TARGET_NOT_A_MEASUREMENT_GAP: str = (
    "Report 256 named the priming-arm residue as an absent measurement. For an entirely computational "
    "programme that framing is wrong: the residue is a quantity to be modelled -- the portion of the "
    "trained metabolic-capacity increase that the basal actin stage absorbs (1 - p on report 255's "
    "continuum). It is a modelling target with a concrete clearing threshold, not a measurement we are "
    "waiting on."
)

BOTH_STAGES_CONVERT_THROUGH_ONE_BIOSYNTHETIC_CHANNEL: str = (
    "Report 169 measured that the myosin stage converts through a biosynthetic channel (NMM IIA "
    "abundance). The basal actin stage is rate-limited by its own machinery abundance (G-actin pool, "
    "Arp2/3 nucleators; reports 252, 254), supplied by the same channel. A broad trained-immunity "
    "reprogramming (PMID 34740960) is not stage-selective, so the model expects the actin stage to "
    "convert too -- a portion of order one-half, not of order zero."
)

THE_CLEARING_CONDITION_IS_A_LOW_ACTIN_PORTION: str = (
    "The route clears a governing row when the actin stage absorbs at least 1 - p* of the capacity "
    "increase. For the three fast governing rows (<= 1.0 d) the thresholds are low (~0.29, ~0.33, "
    "~0.42), and the model's natural expectation (~0.5) is above them. The natural expectation clears; "
    "the magnitude is not pinned, so the failing region is not excluded."
)


@dataclass(frozen=True)
class ConvertibilityTarget:
    """One governing row's clearing condition, expressed as an actin-convertibility portion."""

    induction_days: float
    requirement: float
    myosin_portion_ceiling: float  # p* read live from report 255
    actin_portion_to_clear: float  # 1 - p*

    def __post_init__(self) -> None:
        if not 0.0 < self.induction_days:
            raise ValueError("induction_days must be positive")
        if not 0.0 <= self.actin_portion_to_clear <= 1.0:
            raise ValueError("actin_portion_to_clear must lie in [0, 1]")
        expected = 1.0 - self.myosin_portion_ceiling
        if abs(expected - self.actin_portion_to_clear) > 1e-9:
            raise ValueError("actin_portion_to_clear must equal 1 - myosin_portion_ceiling")


def the_actin_portion_to_clear(induction_days: float) -> ConvertibilityTarget:
    """The minimum actin-convertibility portion that clears one governing row (read live from 255)."""
    for outcome in the_clearing_threshold_per_row():
        if abs(outcome.induction_days - induction_days) < 1e-9:
            return ConvertibilityTarget(
                induction_days=outcome.induction_days,
                requirement=outcome.requirement,
                myosin_portion_ceiling=outcome.p_star,
                actin_portion_to_clear=1.0 - outcome.p_star,
            )
    raise ValueError(f"no governing row at induction_days={induction_days}")


def the_clearing_actin_portions_per_fast_row() -> tuple[ConvertibilityTarget, ...]:
    """The clearing actin-portions for the three fast governing rows (<= 1.0 d)."""
    return tuple(the_actin_portion_to_clear(d) for d in _FAST_ROW_INDUCTIONS)


def both_stages_convert_through_one_channel() -> dict[str, object]:
    """The mechanistic model: myosin (measured) and actin (modelled) share one biosynthetic channel."""
    return {
        "myosin_channel": "measured (report 169): NMM IIA abundance; blebbistatin ATPase",
        "actin_channel": "modelled (reports 252, 254): G-actin pool and Arp2/3 nucleator abundance",
        "shared_channel": "trained-immunity biosynthetic/epigenetic reprogramming (PMID 34740960)",
        "stage_selective": False,
        "model_expectation_is_both_convert": True,
        "what_is_fixed": "the existence and channel of actin convertibility",
        "what_is_not_fixed": "its magnitude relative to myosin (the split p)",
    }


def the_natural_expectation_exceeds_the_low_portion() -> dict[str, object]:
    """The natural expectation (~0.5) clears the fast rows, but the magnitude is not pinned."""
    rows = the_clearing_actin_portions_per_fast_row()
    worst_clearing_portion = max(r.actin_portion_to_clear for r in rows)
    return {
        "fast_row_clearing_portions": tuple(round(r.actin_portion_to_clear, 4) for r in rows),
        "worst_fast_row_clearing_portion": worst_clearing_portion,
        "natural_expectation": _NATURAL_PORTION_EXPECTATION,
        "natural_expectation_clears_all_fast_rows": (
            _NATURAL_PORTION_EXPECTATION >= worst_clearing_portion
        ),
        "magnitude_is_pinned": False,
        "failing_region_excluded": False,
    }


def convertibility_claim() -> Claim:
    """The claim: the residue is a modelling target with a low threshold and an unpinned magnitude."""
    return Claim(
        name="the actin-convertibility portion is a modelling target, favourable but unpinned",
        statement=(
            "The priming-arm residue is a modelling target, not a measurement gap: the portion of the "
            "trained capacity increase the basal actin stage absorbs (1 - p on report 255's "
            "continuum). The route clears a governing row when that portion is at least 1 - p*; the "
            "three fast governing rows clear at low portions (~0.29, ~0.33, ~0.42). The model places "
            "both stages on one biosynthetic channel (myosin measured, actin modelled from reports "
            "252/254), so the natural expectation is a portion of order one-half, which clears. The "
            "model fixes the existence and channel of actin convertibility, not its magnitude relative "
            "to myosin, so a myosin-selective trained proteome (p above p*) is not excluded. The route "
            "does not move and no clearance value is set."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 257 from l6_the_split_continuum_is_priced thresholds (report 255), "
                "read live; the actin-stage flux response of reports 252/254; and report 169's "
                "measured myosin biosynthetic channel (PMID 34740960, 18332220)"
            ),
            note=(
                "A rewrite of report 256's residue as a modelling target with a concrete threshold. "
                "No new measurement, no new numeric bound, no clearance value."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the trained enhancement distributes between the myosin and basal stages in a "
                "single split p, so the clearing condition is one portion per governing row"),
                ("that trained-immunity reprogramming raises machinery abundance through one "
                "biosynthetic channel that is not stage-selective, which fixes the existence but not "
                "the magnitude of actin convertibility"),
            ),
        ),
        tags=("report-257", "L6", "lymphoma", "modelling-target", "negative-result"),
    )


def what_this_modelling_does_not_establish() -> tuple[str, ...]:
    """The limits of this rewrite, stated before anything is read out of it."""
    return (
        ("That L6 is closed. The model fixes that the actin stage converts and through which channel, "
        "not the magnitude of its convertibility relative to myosin. The split p is not pinned below "
        "p*, so the failing region is not excluded and no clearance value is set."),
        ("That the natural expectation (~0.5) is a derived value. It is a plain mechanistic "
        "expectation from a non-stage-selective biosynthetic channel, not a titration; it is not "
        "entitled to stand in for the stage-specific trained proteome."),
        ("That the actin-stage flux response of reports 252/254 pins the magnitude. Those fix that "
        "actin throughput responds to its machinery pool, not the training-induced size of that "
        "response, which is the quantity p depends on."),
        ("That no figure is canine. Report 255's thresholds are transferred shares and kinetics "
        "(reports 165/169); the biosynthetic channel is transferred trained-immunity reprogramming. "
        "The governing stratum's canine proteome is unmeasured."),
        ("That naming the modelling target schedules a measurement. This is an entirely computational "
        "programme; the target is named to make the terminal shape legible, not to be assayed."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_convertibility_target() -> dict[str, object]:
    """The decision: residue rewritten as a modelling target; route stays PARTIAL, unmoved."""
    binding = binding_subcompartment()
    expectation = the_natural_expectation_exceeds_the_low_portion()
    return {
        "residue_is_a_modelling_target": True,
        "clearing_condition": THE_CLEARING_CONDITION_IS_A_LOW_ACTIN_PORTION,
        "natural_expectation_clears_all_fast_rows": (
            expectation["natural_expectation_clears_all_fast_rows"]
        ),
        "magnitude_is_pinned": expectation["magnitude_is_pinned"],
        "failing_region_excluded": expectation["failing_region_excluded"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "cleared_systemically": binding.cleared_systemically,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
    }
