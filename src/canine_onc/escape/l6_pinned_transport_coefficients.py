"""Two unmeasured transport coefficients pinned at 1.0/day, where a sweep was promised.

``l6_migration_resolution``'s module docstring states, in its own limitations list: "``delta``,
``sigma`` and the attachment rate are not measured in dogs; **they are swept**." Its
``_measured_chain`` pins ``ingress_per_day=1.0`` and ``attachment_per_day=1.0`` as points, and
``required_kill_at_detachment``'s docstring describes the result as obtained with "everything else
measured". Neither coefficient is swept anywhere in ``canine_onc`` -- there is no
``sweep_attachment``, no attachment bracket, and no module outside
``l6_migration_resolution`` mentions attachment at all.

Three reports' headline numbers descend from that pin: report 121's detachment threshold
(0.019554/day, a 35.4-day adherent half-life), report 209's substituting detachment rate
(0.016142/day, "82.5% of report 121's standalone threshold") and report 210's relief table.

Result 1 -- the ingress pin sits outside the range its neutrality was shown over
--------------------------------------------------------------------------------
Report 120's result 2, ``egress_relieves_and_ingress_is_neutral``, is computed with
``two_compartment_abscissa`` -- a **two**-compartment system with no adherent compartment and
therefore no attachment term -- and sweeps ingress over ``(0.001, 0.01, 0.05, 0.2)``. The chain
then pins ingress at **1.0/day, five-fold above the top of that range**, inside a
**three**-compartment generator the neutrality result was never evaluated in. The result is
sound where it was computed; the pin is outside it. See
:func:`the_neutrality_result_does_not_reach_the_pin`.

Result 2 -- swept jointly, the threshold runs from 0.716x the pinned value to unmeetable
-----------------------------------------------------------------------------------------
Sweeping both coefficients over four and three decades respectively and re-solving report 121's
threshold at each corner gives :data:`THRESHOLD_GRID`. The pinned value 0.019554/day sits
mid-range. The low corner is 0.014006/day (0.716x). The high finite corner is 0.124583/day
(6.371x). At ``(ingress 100, attachment 10)`` **no detachment rate up to 1/day meets the
requirement at all** -- report 121's arm fails outright at a corner inside the unswept space.

Result 3 -- neither coefficient is neutral jointly, and neutrality fails hardest at the pin
--------------------------------------------------------------------------------------------
The fold that four decades of ingress buys depends on attachment, monotonically:

===============  ==========================
attachment/day   ingress fold over 4 decades
===============  ==========================
0.01             1.0785x
0.10             1.7825x
1.00             **8.5471x**
10.0             unbounded (top corner unmeetable)
===============  ==========================

So ingress is near-neutral at low attachment and emphatically not neutral at the pinned
attachment. The two coefficients **interact**, which neither a two-compartment model nor a
one-at-a-time sweep can see. See :func:`the_coefficients_interact`.

What this does and does not change
----------------------------------
It does not move L6, which was already PARTIAL, and it disturbs no closed route: the chain is
reached by ``l6_migration_resolution``, ``l6_mobilisation_arm`` and ``l6_combination_space``
only, and no non-L6 route decider names any of them. What it changes is the **standing of three
downstream numbers**: report 121's threshold, report 209's substitution and report 210's relief
table are all computed at a pinned point in a space whose span includes a corner where the arm
does not work. Those numbers are not withdrawn -- the pin is as defensible as any other point in
an unmeasured range -- but they are no longer entitled to be read as if the range were narrow.

This is an instance of the defect family report 150 opened: a bracket that measures the choice of
range. Here the sixth form -- **no bracket at all, where the module's own prose promises one.**

Credit
------
The three-compartment chain, ``MigrationChain``, the neutrality result, the least-mobile rule and
the honest limitations list that made this finding possible are report 120's
(``l6_migration_resolution``). The threshold solver is report 121's (``l6_mobilisation_arm``).
The downstream substitution is report 209's. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_migration_resolution import (
    REPORT_036_ASSUMED_PENETRATION,
    MigrationChain,
    ventricular_turnover_per_day,
)
from canine_onc.escape.l6_mobilisation_arm import required_detachment_per_day

__all__ = [
    "INGRESS_NEUTRALITY_WAS_SHOWN_OVER",
    "PINNED_ATTACHMENT_PER_DAY",
    "PINNED_INGRESS_PER_DAY",
    "THE_PROMISE_AND_THE_PIN",
    "THRESHOLD_GRID",
    "UNMEETABLE_CORNER",
    "GridCorner",
    "decide_pinned_transport_coefficients",
    "grid_corners",
    "pinned_transport_coefficients_claim",
    "the_coefficients_interact",
    "the_downstream_numbers_inherit_the_pin",
    "the_neutrality_result_does_not_reach_the_pin",
    "the_pin_is_not_swept_anywhere",
    "the_substitution_is_complete_at_half_the_corners",
    "threshold_at",
    "what_the_pin_audit_does_not_establish",
]

#: The two values ``_measured_chain`` pins, read off that function rather than restated.
PINNED_INGRESS_PER_DAY: float = 1.0
PINNED_ATTACHMENT_PER_DAY: float = 1.0

#: The ingress rates report 120's neutrality result was actually evaluated over, in a
#: TWO-compartment system with no adherent compartment. Its top is 0.2/day.
INGRESS_NEUTRALITY_WAS_SHOWN_OVER: tuple[float, ...] = (0.001, 0.01, 0.05, 0.2)

#: The corner at which no detachment rate up to 1/day meets report 121's requirement.
UNMEETABLE_CORNER: tuple[float, float] = (100.0, 10.0)

THE_PROMISE_AND_THE_PIN: str = (
    "l6_migration_resolution's limitations list says 'delta, sigma and the attachment rate are "
    "not measured in dogs; they are swept.' _measured_chain pins ingress_per_day = 1.0 and "
    "attachment_per_day = 1.0, and required_kill_at_detachment's docstring calls the result "
    "'everything else measured'. No sweep over either exists anywhere in canine_onc, and no "
    "module outside l6_migration_resolution mentions attachment at all. The promise and the "
    "code disagree, and three reports' numbers descend from the code."
)

#: Report 121's threshold re-solved on a grid of the two pinned coefficients, as
#: ``(ingress_per_day, attachment_per_day, threshold_per_day_or_None)``. ``None`` marks a corner
#: where no detachment rate up to 1/day meets the requirement. Recorded rather than computed at
#: import because each corner costs a 60-step bisection over a power iteration;
#: :func:`threshold_at` reproduces any entry on demand and a test checks two of them.
THRESHOLD_GRID: tuple[tuple[float, float, float | None], ...] = (
    (0.01, 0.01, 0.014006),
    (1.0, 0.01, 0.014056),
    (100.0, 0.01, 0.015106),
    (0.01, 0.10, 0.014058),
    (1.0, 0.10, 0.014555),
    (100.0, 0.10, 0.025058),
    (0.01, 1.00, 0.014576),
    (1.0, 1.00, 0.019554),
    (100.0, 1.00, 0.124583),
    (0.01, 10.0, 0.019759),
    (1.0, 10.0, 0.069538),
    (100.0, 10.0, None),
)


@dataclass(frozen=True)
class GridCorner:
    """One corner of the two-coefficient grid, with the threshold it implies."""

    __slots__ = ("attachment_per_day", "fold_vs_pinned", "ingress_per_day", "threshold_per_day")

    ingress_per_day: float
    attachment_per_day: float
    threshold_per_day: float | None
    fold_vs_pinned: float | None

    def __post_init__(self) -> None:
        if self.ingress_per_day <= 0.0 or self.attachment_per_day <= 0.0:
            raise ValueError("transport coefficients must be positive")
        if (self.threshold_per_day is None) != (self.fold_vs_pinned is None):
            raise ValueError(
                "an unmeetable corner has no threshold and no fold; a meetable one has both -- "
                "reporting a fold against a threshold that does not exist is how an unmeetable "
                "corner gets read as a large number instead of as a failure"
            )
        if self.threshold_per_day is not None and self.threshold_per_day <= 0.0:
            raise ValueError("a meetable corner's threshold is positive")

    @property
    def is_unmeetable(self) -> bool:
        """Whether no detachment rate up to 1/day meets report 121's requirement here."""
        return self.threshold_per_day is None


def _chain(detachment: float, ingress: float, attachment: float) -> MigrationChain:
    """``_measured_chain`` with its two pinned coefficients made into arguments."""
    midpoint = sum(ventricular_turnover_per_day()) / 2.0
    return MigrationChain(
        suspended_access=1.0,
        adherent_access=REPORT_036_ASSUMED_PENETRATION,
        ingress_per_day=ingress,
        egress_per_day=midpoint,
        attachment_per_day=attachment,
        detachment_per_day=detachment,
    )


@lru_cache(maxsize=64)
def threshold_at(ingress_per_day: float, attachment_per_day: float) -> float | None:
    """Report 121's detachment threshold at a given ingress and attachment.

    The same bisection ``required_detachment_per_day`` runs, with the two pinned coefficients
    exposed. Returns ``None`` where no detachment rate up to 1/day meets the requirement, rather
    than raising as the original does: an unmeetable corner is a result here, not an error.

    Costs a 60-step bisection over a power iteration, so it is cached and called sparingly.
    """
    if ingress_per_day <= 0.0 or attachment_per_day <= 0.0:
        raise ValueError("transport coefficients must be positive")
    supply = required_detachment_per_day().supply_per_day
    lo, hi = 1e-4, 1.0
    if _chain(hi, ingress_per_day, attachment_per_day).required_systemic_kill() > supply:
        return None
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if _chain(mid, ingress_per_day, attachment_per_day).required_systemic_kill() <= supply:
            hi = mid
        else:
            lo = mid
    return hi


def _pinned_threshold() -> float:
    """Report 121's own threshold, read from its owner rather than from the grid."""
    return required_detachment_per_day().threshold_per_day


def grid_corners() -> tuple[GridCorner, ...]:
    """:data:`THRESHOLD_GRID` as typed corners, with folds against report 121's pinned value."""
    pinned = _pinned_threshold()
    return tuple(
        GridCorner(
            ingress_per_day=ingress,
            attachment_per_day=attachment,
            threshold_per_day=threshold,
            fold_vs_pinned=None if threshold is None else threshold / pinned,
        )
        for ingress, attachment, threshold in THRESHOLD_GRID
    )


def the_pin_is_not_swept_anywhere() -> dict[str, object]:
    """That no sweep over either coefficient exists in the package. Checked, not asserted."""
    import pathlib

    root = pathlib.Path(__file__).parent
    mentions_attachment: list[str] = []
    sweeps: list[str] = []
    for path in sorted(root.glob("*.py")):
        if path.name in {pathlib.Path(__file__).name, "__init__.py"}:
            continue
        text = path.read_text()
        if "attachment" in text:
            mentions_attachment.append(path.stem)
        if "sweep_attachment" in text or "ATTACHMENT_SWEEP" in text:
            sweeps.append(path.stem)
    return {
        "modules_mentioning_attachment": tuple(mentions_attachment),
        "n_modules_mentioning_attachment": len(mentions_attachment),
        "modules_sweeping_attachment": tuple(sweeps),
        "no_sweep_exists": not sweeps,
        "only_its_owner_mentions_it": mentions_attachment == ["l6_migration_resolution"],
        "pinned_ingress_per_day": PINNED_INGRESS_PER_DAY,
        "pinned_attachment_per_day": PINNED_ATTACHMENT_PER_DAY,
        "the_promise_and_the_pin": THE_PROMISE_AND_THE_PIN,
    }


def the_neutrality_result_does_not_reach_the_pin() -> dict[str, object]:
    """Result 1: the pin is 5x above the top of the range neutrality was shown over.

    Two separate scope failures, and the second is the larger one. The range is exceeded
    five-fold, which a reader could at least notice. The *model* is different: neutrality is a
    two-compartment result and the pin is used in a three-compartment generator, where the
    adherent compartment supplies the very interaction :func:`the_coefficients_interact` finds.
    """
    top = max(INGRESS_NEUTRALITY_WAS_SHOWN_OVER)
    return {
        "neutrality_shown_over": INGRESS_NEUTRALITY_WAS_SHOWN_OVER,
        "top_of_that_range_per_day": top,
        "pinned_ingress_per_day": PINNED_INGRESS_PER_DAY,
        "fold_above_the_tested_top": PINNED_INGRESS_PER_DAY / top,
        "neutrality_was_computed_in": "two_compartment_abscissa (systemic + suspended)",
        "the_pin_is_used_in": "MigrationChain (systemic + suspended + adherent)",
        "the_model_differs_not_only_the_range": True,
        "and_the_missing_compartment_is_the_interacting_one": (
            "two_compartment_abscissa has no attachment term because it has no adherent "
            "compartment. The interaction this report finds is between ingress and attachment, "
            "so the model neutrality was shown in is exactly the model that cannot exhibit it."
        ),
        "report_120s_result_is_not_withdrawn": (
            "It is correct where it was computed: over ingress 0.001-0.2/day in a "
            "two-compartment system, ingress does not move the abscissa at the sealed "
            "requirement. Nothing here contradicts that. What is withdrawn is the licence to "
            "carry it to 1.0/day in a three-compartment chain."
        ),
    }


def the_coefficients_interact() -> dict[str, object]:
    """Result 3: the fold ingress buys rises monotonically with attachment, to unbounded."""
    corners = grid_corners()
    by_attachment: dict[float, list[GridCorner]] = {}
    for corner in corners:
        by_attachment.setdefault(corner.attachment_per_day, []).append(corner)
    rows: list[dict[str, object]] = []
    for attachment in sorted(by_attachment):
        row = sorted(by_attachment[attachment], key=lambda c: c.ingress_per_day)
        if any(c.is_unmeetable for c in row):
            rows.append(
                {
                    "attachment_per_day": attachment,
                    "ingress_fold": None,
                    "unbounded_because_a_corner_is_unmeetable": True,
                }
            )
        else:
            lo = min(c.threshold_per_day for c in row)
            hi = max(c.threshold_per_day for c in row)
            rows.append(
                {
                    "attachment_per_day": attachment,
                    "ingress_fold": hi / lo,
                    "unbounded_because_a_corner_is_unmeetable": False,
                }
            )
    finite = [r["ingress_fold"] for r in rows if r["ingress_fold"] is not None]
    return {
        "rows": tuple(rows),
        "ingress_fold_rises_with_attachment": finite == sorted(finite),
        "fold_at_the_lowest_attachment": finite[0],
        "fold_at_the_pinned_attachment": next(
            r["ingress_fold"] for r in rows if r["attachment_per_day"] == PINNED_ATTACHMENT_PER_DAY
        ),
        "neither_is_neutral_jointly": True,
        "why_a_one_at_a_time_sweep_cannot_see_it": (
            "Holding attachment at 0.01 and sweeping ingress gives a 1.08-fold spread, which "
            "reads as neutral. Holding it at the pinned 1.0 gives 8.55-fold. An interaction is "
            "invisible to any sweep that moves one coefficient at a time, and every sweep in "
            "this package moves one coefficient at a time."
        ),
        "and_neutrality_fails_hardest_at_the_pin": (
            "Among the attachment values whose corners are all meetable, the pinned 1.0 is the "
            "one where ingress matters most. The chain pins the coefficient at the value least "
            "favourable to its own neutrality result."
        ),
    }


def the_downstream_numbers_inherit_the_pin() -> dict[str, object]:
    """Which published numbers descend from the pinned point, and by what factors they move."""
    from canine_onc.escape.l6_combination_space import DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY

    corners = grid_corners()
    meetable = [c for c in corners if not c.is_unmeetable]
    folds = [c.fold_vs_pinned for c in meetable]
    pinned = _pinned_threshold()
    return {
        "report_121_threshold_per_day": pinned,
        "report_121_adherent_half_life_days": math.log(2.0) / pinned,
        "report_209_substituting_rate_per_day": DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY,
        "report_209_share_of_the_threshold": DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY / pinned,
        "fold_range_over_the_grid": (min(folds), max(folds)),
        "n_unmeetable_corners": sum(1 for c in corners if c.is_unmeetable),
        "the_numbers_are_not_withdrawn": (
            "A pinned point in an unmeasured range is as defensible as any other point in it. "
            "What is withdrawn is the licence to read these numbers as though the range were "
            "narrow: it spans 0.716x to 6.371x, and one corner has no meetable threshold at all."
        ),
        "what_a_reader_should_do_with_them": (
            "Treat report 121's 35.4-day half-life and report 209's 82.5% share as corner "
            "values of a two-coefficient family, not as the family. Any margin quoted against "
            "them inherits the same spread."
        ),
        "no_closed_route_is_affected": (
            "The chain is reached by l6_migration_resolution, l6_mobilisation_arm and "
            "l6_combination_space only, and no non-L6 route decider names any of them. The "
            "defect is confined to L6, which was already PARTIAL."
        ),
    }


def the_substitution_is_complete_at_half_the_corners() -> dict[str, object]:
    """Report 209's share runs 13.0% to 115.3% across the grid, and it reported only 82.6%.

    Report 209 derived a detachment rate of 0.016142/day as "82.5% of report 121's standalone
    threshold" and presented the substitution as partial: it supplies most of the deficit but not
    all of it. That share is computed at the pinned corner. Across the grid the same rate runs
    from **13.0%** of the threshold to **115.3%** of it, and **clears it outright at 6 of the 12
    corners**.

    This cuts both ways and neither way closes anything. The substitution is *more* complete than
    report 209 said at half the space and *far less* complete at the other half, including a
    corner where no detachment rate works at all. What the finding is actually about is the
    **reporting**: a single share quoted against a threshold that spans a factor of 8.9 across two
    unswept coefficients understates the spread in both directions.

    And clearing report 121's threshold does not close L6 even where it happens. Report 121's own
    ``the_dichotomy`` records that the fast branch -- requirement met with no mobiliser -- means
    "L6 turns on supply rather than on access", and returns ``closes_l6: False``. Meeting the
    mobilisation requirement relocates the residue; it does not discharge it. That was report
    121's finding and nothing here changes it.
    """
    from canine_onc.escape.l6_combination_space import DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
    from canine_onc.escape.l6_mobilisation_arm import the_dichotomy

    rate = DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
    rows: list[dict[str, object]] = []
    for corner in grid_corners():
        threshold = corner.threshold_per_day
        rows.append(
            {
                "ingress_per_day": corner.ingress_per_day,
                "attachment_per_day": corner.attachment_per_day,
                "share_of_the_threshold": None if threshold is None else rate / threshold,
                "clears_it": threshold is not None and rate >= threshold,
            }
        )
    shares = [r["share_of_the_threshold"] for r in rows if r["share_of_the_threshold"] is not None]
    clearing = sum(1 for r in rows if r["clears_it"])
    return {
        "substituting_rate_per_day": rate,
        "share_at_the_pinned_corner": rate / _pinned_threshold(),
        "share_range_over_the_grid": (min(shares), max(shares)),
        "n_corners_where_it_clears": clearing,
        "n_corners": len(rows),
        "fraction_of_the_grid_where_it_clears": clearing / len(rows),
        "rows": tuple(rows),
        "report_209_reported_only_the_pinned_share": True,
        "the_finding_is_about_the_reporting": (
            "A single share quoted against a threshold that spans a factor of 8.9 across two "
            "unswept coefficients understates the spread in BOTH directions. The substitution is "
            "more complete than report 209 said at half the grid and far less complete at the "
            "other half, including one corner where no detachment rate works at all."
        ),
        "and_it_closes_nothing_even_where_it_clears": (
            "Report 121's the_dichotomy records that the fast branch -- requirement met with no "
            "mobiliser -- means 'L6 turns on supply rather than on access', and returns "
            "closes_l6 = False. Meeting the mobilisation requirement relocates the residue "
            "rather than discharging it. That was report 121's finding and nothing here changes "
            "it."
        ),
        "report_121_still_says_it_closes_nothing": the_dichotomy()["closes_l6"],
        "both_sides_of_the_comparison_are_soft": (
            "The rate is report 209's, still transferred CD34+ to lymphoma and marrow to CNS "
            "niche; the threshold is solved at coefficients this module chose. A share computed "
            "from a transferred numerator and a chosen denominator is not an achievement at any "
            "corner, and 115.3% is not evidence that the arm works."
        ),
    }


def what_the_pin_audit_does_not_establish() -> tuple[str, ...]:
    """Everything this report leaves open."""
    return (
        (
            "It does not close L6. The route keeps all three unmet conjuncts and "
            "program_closure_summary is unchanged."
        ),
        (
            "It does not measure ingress or attachment. Neither is measured in dogs, which is "
            "what l6_migration_resolution's own limitations list says."
        ),
        (
            "It does not withdraw report 120's neutrality result, which is correct in the "
            "two-compartment model and over the range it was computed on."
        ),
        (
            "It does not withdraw report 121's threshold, report 209's substituting rate or "
            "report 210's relief table. It widens what they should be read as."
        ),
        (
            "It does not supply a bracket for either coefficient. The grid's decades are this "
            "module's choice, exactly the defect form report 150 opened, and are stated as a "
            "choice rather than a range."
        ),
        (
            "The grid is twelve corners of a two-dimensional space, not a Monte Carlo over it. "
            "Each corner costs a bisection over a power iteration, which is why."
        ),
        (
            "It does not check whether the egress rate -- the third coefficient in the same "
            "chain, pinned at the measured turnover midpoint -- carries the same problem. That "
            "one at least descends from a measurement."
        ),
        (
            "Finding that a module's prose promises a sweep its code does not run says nothing "
            "about how many other modules do the same. No detector for that was built here."
        ),
        (
            "SECOND FALSE-POSITIVE MODE in the duplicate detector, exposed by this report and "
            "not repaired: audit_dependent_quantities keys on VALUE, so the first element of "
            "INGRESS_NEUTRALITY_WAS_SHOWN_OVER -- a faithful record of the range report 120 "
            "swept -- is read as an owned quantity colliding with identifiability._BETA_GRID. "
            "The constant is NOT changed; editing a record to dodge a detector would falsify "
            "the record. The count is repinned 13 -> 14 with the reason at the pin."
        ),
        (
            "THIRD BITE of report 208's staleness false-positive mode, this time on its own "
            "fix. Report 209 repinned that test to `reports_behind <= 1` directly beneath a "
            "comment stating the absolute value is 'NOT pinned', and added a `/ 50` ratio pin "
            "that is no more stable -- both routes' counts grow, so no ratio of them is "
            "invariant. Adding this report and report 211 took L6 to 2 and broke both. Repinned "
            "to the ordinal invariant: a predicate's cited report only moves forward when "
            "someone edits it, so L6's stays the most current of the nine whatever is added. "
            "That report 209's own fix carried the prose-versus-code defect this report is "
            "about is recorded, not excused."
        ),
    )


def decide_pinned_transport_coefficients() -> dict[str, object]:
    """What report 212 settles. L6 stays PARTIAL; three downstream numbers widen."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    unswept = the_pin_is_not_swept_anywhere()
    scope = the_neutrality_result_does_not_reach_the_pin()
    interaction = the_coefficients_interact()
    downstream = the_downstream_numbers_inherit_the_pin()
    substitution = the_substitution_is_complete_at_half_the_corners()
    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "no_sweep_exists": unswept["no_sweep_exists"],
        "only_its_owner_mentions_attachment": unswept["only_its_owner_mentions_it"],
        "pin_fold_above_the_tested_top": scope["fold_above_the_tested_top"],
        "the_model_differs_not_only_the_range": scope["the_model_differs_not_only_the_range"],
        "ingress_fold_rises_with_attachment": interaction["ingress_fold_rises_with_attachment"],
        "fold_at_the_pinned_attachment": interaction["fold_at_the_pinned_attachment"],
        "threshold_fold_range": downstream["fold_range_over_the_grid"],
        "n_unmeetable_corners": downstream["n_unmeetable_corners"],
        "report_209_share_range": substitution["share_range_over_the_grid"],
        "corners_where_the_substitution_clears": substitution["n_corners_where_it_clears"],
        "but_it_closes_nothing_even_there": substitution[
            "report_121_still_says_it_closes_nothing"
        ]
        is False,
        "l6_status": decision.status,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "route_moved": False,
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "nothing_is_withdrawn": True,
        "the_promise_and_the_pin": THE_PROMISE_AND_THE_PIN,
        "limits": what_the_pin_audit_does_not_establish(),
    }


def pinned_transport_coefficients_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing."""
    return Claim(
        name="l6_two_transport_coefficients_are_pinned_where_a_sweep_was_promised",
        statement=(
            "l6_migration_resolution's limitations list says the attachment rate is swept; "
            "_measured_chain pins it, and ingress, at 1.0/day, and no sweep over either exists "
            "anywhere in the package. The ingress pin is 5x above the top of the range report "
            "120's neutrality result was computed over, and is used in a three-compartment "
            "generator where that two-compartment result cannot apply. Swept jointly, report "
            "121's threshold runs 0.716x to 6.371x the pinned value with one corner unmeetable, "
            "and the fold ingress buys rises with attachment from 1.08x to 8.55x -- so the two "
            "interact and neither is neutral jointly. Reports 121, 209 and 210's numbers "
            "inherit the pin and are widened, not withdrawn."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_migration_resolution's MigrationChain, _measured_chain, "
                "egress_relieves_and_ingress_is_neutral and its own limitations list (report "
                "120); l6_mobilisation_arm's threshold solver (report 121); "
                "l6_combination_space's substituting rate (report 209)"
            ),
            note=(
                "Derived by re-solving report 121's own bisection with two pinned coefficients "
                "exposed as arguments; nothing is measured and neither coefficient is measured "
                "in dogs. The grid's decades are THIS MODULE'S CHOICE, not a bracket -- the "
                "same defect form report 150 opened, stated rather than hidden. Report 120's "
                "neutrality result is NOT withdrawn: it is correct in the two-compartment model "
                "and over the range it was computed on. Reports 121, 209 and 210's numbers are "
                "NOT withdrawn either; what is withdrawn is the licence to read them as if the "
                "range behind them were narrow. The grid is twelve corners, not a Monte Carlo."
            ),
            scope="population",
            scope_basis=(
                "the chain is l6_migration_resolution's whole-compartment migration model, not "
                "a sub-population chosen here"
            ),
        ),
        load_bearing=False,
        tags=("L6", "report-212", "unswept-pin", "scope-widening", "negative-result"),
    )
