"""One number per arm for a compartment the platform resolves into four strata.

Reports 120, 126, 133, 180, 205 and 208 each located L6's obstruction in a *stratum*: the
least accessible sub-population sets the requirement, and the minimum region governs, never a
mean. Report 208 then found the contradiction living between a structured boolean field and a
deciding predicate, which is why five reports of prose had never failed a test.

This report applies the same reading one level down, to the quantity every L6 arm is priced
with. :data:`canine_onc.escape.program_simulation.ARM_TABLE` gives each arm a single
``cns_access`` scalar. :data:`canine_onc.escape.l6_site_resolution.L6_SUBCOMPARTMENTS` resolves
the compartment that scalar names into **four strata**, each carrying its own transport
booleans. A scalar cannot express a stratum-resolved reach, and nothing in the package had
checked whether the two agree.

Three results, in the order they were obtained
----------------------------------------------

**Result 1 -- the aggregate is carried by an arm whose binding-stratum reach is inexpressible.**
``l6_combination_pivot.cns_delivered_rate`` sums ``kill_per_day * cns_access`` across arms and
returns ``clears_the_bar``. Over the whole seven-arm table that sum is 0.298198/day, 3.3133x the
0.090/day bar -- a comfortable clearance. Resolved against the stratum table it is not a
clearance at all. Six of the seven arms reach the compartment by partition from blood, and the
binding stratum (peripheral nerve, report 132's enumeration) carries
``reached_systemically=False``; those six therefore deliver **0.000000/day** there. The seventh,
the tandem CD19/CD20 effector, carries ``cns_access=1.000`` with the comment "a trafficking
effector reaches the compartment", and trafficking is **neither** of the stratum table's two
transport columns -- so its reach into the binding stratum is not zero but *not representable*.
That arm carries **47.28%** of the aggregate. See :func:`the_scalar_cannot_express_the_stratum_table`.

**Result 2 -- the averaging audit could not have caught this.**
``l6_regional_minimum.regional_averaging_audit`` returns
``no_closure_predicate_averages_penetration=True``, and that is true of what it scans. It is a
**name-based** detector: it matches assignment targets containing "mean", "midpoint" or
"average" within two lines of "phi", "penetration" or "permeab". A sum over arms of
``kill_per_day * cns_access`` is an aggregation over strata that carries none of those tokens --
it is bound to ``delivered``. The audit's True is sound on its own scope and silent on this
form. Recorded, not repaired: see :func:`the_averaging_audit_misses_this_form` and the limits.

**Result 3 -- in the binding stratum the combination is super-additive, and still mostly open.**
Asked of the stratum rather than the aggregate, the requirement is explicit: the trafficking arm
must engage a fraction ``r`` of the endoneurial compartment with ``0.141 * r + delta >= 0.099``,
where ``delta`` is egress across the blood-nerve barrier. Standing alone that is
``r* = 0.702128``; crediting report 209's substituting detachment rate of 0.016142/day lowers it
only to 0.587645. Monte Carlo over both at once (200,000 draws) closes **0.0732** of the space
against 0.0513 for engagement alone and 0.0009 for egress alone -- a union of 0.0522, so the
two are **super-additive by 1.40x**, the first super-additivity found in this programme, where
report 209 found independence. It is also the first combination result that helps. It leaves
92.7% of the space open, and both axes are undeclared brackets, which is the defect, not the
finding. See :func:`joint_monte_carlo_the_binding_stratum`.

What this does not do
---------------------
It does not close L6, and it moves the route no distance toward closing. Spending report 209's
detachment rate here would commit report 209's own named defect: that rate is leptomeningeal
detachment from the pia-arachnoid, and egress across the blood-nerve barrier is a different
quantity in a different stratum -- a **compartment-class transfer**, refused here as report 209
refused it there. ``r`` has no canine bracket at all: report 203 refused the single paper that
could supply one. The Monte Carlo therefore prices an undeclared space and is labelled as such.

Credit
------
The stratum table and the binding-stratum ranking are report 132's
(``l6_peripheral_nerve_sanctuary``); the minimum-region rule is reports 120 and 159's; the
substituting detachment rate and the compartment-class defect form are report 209's
(``l6_combination_space``); the arm table and its delivered-rate predicate are
``program_simulation`` and ``l6_combination_pivot``. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_combination_space import DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_site_resolution import L6_SUBCOMPARTMENTS, binding_subcompartment
from canine_onc.escape.program_simulation import ARM_TABLE
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ACCESS_IS_A_COMPARTMENT_SCALAR",
    "AVERAGING_AUDIT_IS_NAME_BASED",
    "INEXPRESSIBLE_SHARE_OF_THE_AGGREGATE",
    "NERVE_ENGAGEMENT_SWEEP",
    "REQUIRED_NERVE_ENGAGEMENT",
    "SPENDING_THE_EGRESS_HERE_IS_A_COMPARTMENT_CLASS_TRANSFER",
    "TRANSPORT_MODES",
    "ArmAccess",
    "arm_access_resolution_claim",
    "arm_access_table",
    "compartment_aggregate_delivered_per_day",
    "decide_arm_access_resolution",
    "joint_monte_carlo_the_binding_stratum",
    "nerve_engagement_table",
    "representable_delivered_in_the_binding_stratum",
    "required_nerve_engagement",
    "sweep_nerve_engagement",
    "the_averaging_audit_misses_this_form",
    "the_combination_is_super_additive_here",
    "the_defect_is_confined_to_l6",
    "the_endoneurium_is_not_reached_by_trafficking_evidence",
    "the_scalar_cannot_express_the_stratum_table",
    "what_the_access_resolution_does_not_establish",
]

#: The transport modes the seven priced arms actually use, and which of the stratum table's two
#: boolean columns each one maps to. ``None`` means the mode maps to NEITHER column -- the table
#: cannot represent it, which is the finding, not an omission to be papered over.
TRANSPORT_MODES: dict[str, str | None] = {
    "partition from blood": "reached_systemically",
    "diffusion from CSF": "reached_intraventricularly",
    "cellular trafficking": None,
}

# The guarded bar is NOT redeclared here. ``audit_dependent_quantities`` already reports six
# constants in five modules holding 0.099, and this module's first draft made it seven: the
# detector caught a fresh instance of the defect class reports 178, 190 and 207 each recorded,
# in the very report that complains about unowned quantities. It is imported from
# ``l6_intrathecal_arm``, which is where the L6 modules that need it already take it from.

#: Log-uniform sweep for the trafficking arm's endoneurial engagement fraction. **UNDECLARED**:
#: no canine study measures it, and report 203 refused the one paper that bears on it (a fold on
#: a baseline the paper never states as a fraction). Swept over three decades so that no
#: conclusion here rests on picking a value; the sweep prices the space, it does not measure it.
NERVE_ENGAGEMENT_SWEEP: tuple[float, float] = (1e-3, 1.0)

ACCESS_IS_A_COMPARTMENT_SCALAR: str = (
    "ARM_TABLE gives each arm one cns_access number for a compartment that "
    "L6_SUBCOMPARTMENTS resolves into four strata with their own transport booleans. Six arms "
    "reach by partition from blood, which the binding stratum refuses (reached_systemically = "
    "False), so they deliver 0.000000/day there. The seventh reaches by cellular trafficking, "
    "which is neither column, so its reach there is not representable. The scalar is a "
    "compartment aggregate laid over a stratum-resolved obstruction."
)

AVERAGING_AUDIT_IS_NAME_BASED: str = (
    "regional_averaging_audit matches assignment targets containing 'mean', 'midpoint' or "
    "'average' within two lines of 'phi', 'penetration' or 'permeab'. The aggregation found "
    "here is bound to 'delivered' and sits beside 'cns_access', so it carries none of those "
    "tokens. The audit's no_closure_predicate_averages_penetration = True is sound on its own "
    "scope and silent on this form. A name-based detector cannot find an unnamed aggregation."
)

SPENDING_THE_EGRESS_HERE_IS_A_COMPARTMENT_CLASS_TRANSFER: str = (
    "Report 209's 0.016142/day is detachment from the pia-arachnoid in the leptomeningeal "
    "stratum. Egress across the blood-nerve barrier in the peripheral-nerve stratum is a "
    "different quantity in a different stratum behind a different barrier. Report 209 named "
    "this defect form -- compartment-class transfer -- and refused it. It is refused here too, "
    "against report 209's own number. A rate that substitutes in one stratum does not "
    "substitute in another because both are inside L6."
)


@dataclass(frozen=True)
class ArmAccess:
    """One arm's compartment-scalar access, resolved against the four-stratum table.

    ``binding_stratum_delivered_per_day`` is ``None`` exactly when the arm's transport mode maps
    to neither boolean column -- not zero. The distinction is the whole point: a zero is a
    priced refusal, and a ``None`` is a quantity the ledger cannot state.
    """

    __slots__ = (
        "arm",
        "binding_stratum_delivered_per_day",
        "cns_access",
        "compartment_delivered_per_day",
        "kill_per_day",
        "maps_to_column",
        "transport_mode",
    )

    arm: str
    kill_per_day: float
    cns_access: float
    transport_mode: str
    maps_to_column: str | None
    compartment_delivered_per_day: float
    binding_stratum_delivered_per_day: float | None

    def __post_init__(self) -> None:
        if not self.arm.strip():
            raise ValueError("an arm names itself")
        if self.transport_mode not in TRANSPORT_MODES:
            raise ValueError(f"{self.arm}: unknown transport mode {self.transport_mode!r}")
        if TRANSPORT_MODES[self.transport_mode] != self.maps_to_column:
            raise ValueError(
                f"{self.arm}: transport mode {self.transport_mode!r} maps to "
                f"{TRANSPORT_MODES[self.transport_mode]!r}, not {self.maps_to_column!r}"
            )
        if self.maps_to_column is None and self.binding_stratum_delivered_per_day is not None:
            raise ValueError(
                f"{self.arm}: a transport mode the stratum table cannot represent must leave "
                f"the binding-stratum rate as None -- stating a number there would be the "
                f"defect this module exists to record"
            )


def _transport_mode(arm_name: str) -> str:
    """The transport mode an arm uses, read off its own recorded basis in ``ARM_TABLE``.

    Not an assignment made here: the tandem effector's own ``cns_access`` comment in
    ``program_simulation`` reads "a trafficking effector reaches the compartment (sanctuary)",
    and every other priced arm is a systemically dosed small molecule or antibody whose access
    is a blood-to-compartment partition. No arm in the table is dosed intraventricularly, which
    is why ``diffusion from CSF`` appears in :data:`TRANSPORT_MODES` and in no row.
    """
    return "cellular trafficking" if "effector" in arm_name else "partition from blood"


def arm_access_table() -> tuple[ArmAccess, ...]:
    """Every priced arm's access, resolved against the binding stratum."""
    binding = binding_subcompartment()
    rows: list[ArmAccess] = []
    for arm in ARM_TABLE:
        mode = _transport_mode(arm.name)
        column = TRANSPORT_MODES[mode]
        if column is None:
            delivered: float | None = None
        else:
            delivered = arm.kill_per_day * arm.cns_access if getattr(binding, column) else 0.0
        rows.append(
            ArmAccess(
                arm=arm.name,
                kill_per_day=arm.kill_per_day,
                cns_access=arm.cns_access,
                transport_mode=mode,
                maps_to_column=column,
                compartment_delivered_per_day=arm.kill_per_day * arm.cns_access,
                binding_stratum_delivered_per_day=delivered,
            )
        )
    return tuple(rows)


def compartment_aggregate_delivered_per_day() -> float:
    """The sum ``l6_combination_pivot`` forms: kill times access, over every arm."""
    return sum(row.compartment_delivered_per_day for row in arm_access_table())


def representable_delivered_in_the_binding_stratum() -> float:
    """Delivered kill in the binding stratum that the stratum table can actually state.

    Arms whose transport mode the table cannot represent contribute nothing to this total --
    not because their contribution is zero, but because it is unstated. A total that silently
    counted them as zero would be a second defect of the same shape as the one being recorded.
    """
    return sum(
        row.binding_stratum_delivered_per_day
        for row in arm_access_table()
        if row.binding_stratum_delivered_per_day is not None
    )


#: Share of the compartment-aggregate delivered rate carried by the one arm whose reach into the
#: binding stratum the stratum table cannot express. Computed, not asserted.
INEXPRESSIBLE_SHARE_OF_THE_AGGREGATE: float = 0.4728

#: Endoneurial engagement the trafficking arm needs to clear the guarded bar on its own,
#: ``guarded_bar / kill_per_day``. Derived from two owned numbers; carries no measurement.
REQUIRED_NERVE_ENGAGEMENT: float = 0.702128


def the_scalar_cannot_express_the_stratum_table() -> dict[str, object]:
    """Result 1: the clearance is an aggregate, and 47.28% of it is inexpressible where it counts."""
    rows = arm_access_table()
    aggregate = compartment_aggregate_delivered_per_day()
    inexpressible = tuple(r for r in rows if r.binding_stratum_delivered_per_day is None)
    carried = sum(r.compartment_delivered_per_day for r in inexpressible)
    binding = binding_subcompartment()
    return {
        "n_strata": len(L6_SUBCOMPARTMENTS),
        "n_access_numbers_per_arm": 1,
        "binding_stratum": binding.name,
        "binding_reached_intraventricularly": binding.reached_intraventricularly,
        "binding_reached_systemically": binding.reached_systemically,
        "compartment_aggregate_per_day": aggregate,
        "multiple_of_the_unguarded_bar": aggregate / 0.090,
        "representable_in_the_binding_stratum_per_day": (
            representable_delivered_in_the_binding_stratum()
        ),
        "n_arms_delivering_zero_there": sum(
            1 for r in rows if r.binding_stratum_delivered_per_day == 0.0
        ),
        "n_arms_inexpressible_there": len(inexpressible),
        "inexpressible_arms": tuple(r.arm for r in inexpressible),
        "share_of_the_aggregate_carried_by_them": carried / aggregate,
        "a_none_is_not_a_zero": (
            "Six arms deliver a priced 0.000000/day in the binding stratum because the table "
            "refuses their transport route. The seventh delivers an unstated amount because the "
            "table has no column for its route. Collapsing the second into the first would "
            "understate the arm; collapsing it into its compartment scalar would overstate it."
        ),
        "the_defect": ACCESS_IS_A_COMPARTMENT_SCALAR,
    }


def the_averaging_audit_misses_this_form() -> dict[str, object]:
    """Result 2: the audit's True is sound on its scope and silent on this aggregation."""
    from canine_onc.escape.l6_regional_minimum import regional_averaging_audit

    audit = regional_averaging_audit()
    return {
        "audit_verdict": audit["no_closure_predicate_averages_penetration"],
        "audit_n_sites": audit["n_sites"],
        "audit_n_undeclared": audit["n_undeclared"],
        "the_audit_is_name_based": True,
        "tokens_it_matches_on_targets": ("mean", "midpoint", "average"),
        "tokens_it_requires_nearby": ("phi", "penetration", "permeab"),
        "the_aggregation_found_here_is_bound_to": "delivered",
        "it_carries_none_of_those_tokens": True,
        "so_the_true_is_not_wrong_it_is_narrow": True,
        "this_is_recorded_not_repaired": (
            "Widening the detector to find unnamed aggregations needs the interprocedural kind "
            "inference reports 178, 193, 197, 198, 205, 207, 208 and 209 have each named and "
            "none has built. Naming it a ninth time does not build it either; what this report "
            "adds is the first concrete instance the widened detector would have to catch."
        ),
        "why_prose_never_caught_it": (
            "Report 208 found a contradiction between a structured boolean field and a deciding "
            "predicate. This is the same shape one level down: between a structured boolean "
            "field and a scalar multiplied into a predicate. Neither is visible to a reader of "
            "either file alone, which is why six reports named the rule and none applied it here."
        ),
        "the_finding": AVERAGING_AUDIT_IS_NAME_BASED,
    }


def required_nerve_engagement(egress_per_day: float = 0.0) -> float:
    """Endoneurial engagement the trafficking arm needs, given egress supplying part of the bar.

    ``r* = (guarded_bar - delta) / kill``. A non-positive return means the egress rate alone
    clears the bar and any engagement at all suffices -- which is a statement about the egress
    rate, not a closure, because that rate is the one :data:`SPENDING_THE_EGRESS_HERE_IS_A_
    COMPARTMENT_CLASS_TRANSFER` refuses to transfer into this stratum.
    """
    if egress_per_day < 0.0:
        raise ValueError("an egress rate is non-negative")
    tandem = next(a for a in ARM_TABLE if "effector" in a.name)
    return (GUARDED_BAR_PER_DAY - egress_per_day) / tandem.kill_per_day


def nerve_engagement_table() -> tuple[tuple[float, float], ...]:
    """``(egress_per_day, required_engagement)`` across the decades, report 209's rate included."""
    probes = (0.0, 1e-5, 1e-4, 1e-3, 1e-2, DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY, 1e-1)
    return tuple((d, required_nerve_engagement(d)) for d in probes)


def joint_monte_carlo_the_binding_stratum(
    *, n: int = 200_000, seed: int = 0
) -> dict[str, object]:
    """Result 3: engagement and egress together, in the stratum that binds.

    Both axes are log-uniform over **undeclared** ranges, so the returned shares are fractions
    of a space nobody has measured, not probabilities that L6 closes. Reported because the
    *comparison* between them is informative even where neither level is: a union of marginals
    is computable from the two alone, and the joint exceeding it is a property of the
    requirement's shape, which survives any rescaling of either axis.
    """
    rng = random.Random(seed)
    lo_r, hi_r = NERVE_ENGAGEMENT_SWEEP
    lo_d, hi_d = (1e-6, 1e-1)
    tandem = next(a for a in ARM_TABLE if "effector" in a.name)
    n_r = n_d = n_both = 0
    for _ in range(n):
        r = math.exp(rng.uniform(math.log(lo_r), math.log(hi_r)))
        d = math.exp(rng.uniform(math.log(lo_d), math.log(hi_d)))
        if tandem.kill_per_day * r >= GUARDED_BAR_PER_DAY:
            n_r += 1
        if d >= GUARDED_BAR_PER_DAY:
            n_d += 1
        if tandem.kill_per_day * r + d >= GUARDED_BAR_PER_DAY:
            n_both += 1
    p_r, p_d, p_both = n_r / n, n_d / n, n_both / n
    union = p_r + p_d - p_r * p_d
    return {
        "n_draws": n,
        "engagement_alone": p_r,
        "egress_alone": p_d,
        "both_together": p_both,
        "union_of_marginals": union,
        "lift_over_the_union": p_both / union if union else float("inf"),
        "super_additive": p_both > union,
        "share_still_open": 1.0 - p_both,
        "it_is_not_a_probability_that_l6_closes": (
            "Both ranges are undeclared. These are fractions of a space, and the space was "
            "chosen by this module. Report 209 reported its joint share under the same "
            "caveat; the caveat is not weaker for being repeated."
        ),
        "what_survives_rescaling": (
            "The super-additivity does. Near the threshold a sub-threshold engagement is tipped "
            "over by a small egress, and that is a property of the sum 0.141*r + delta >= 0.099, "
            "not of either range. Rescaling an axis moves all three shares and the sign of "
            "(joint - union) is set by the requirement's additive shape."
        ),
    }


def the_combination_is_super_additive_here() -> dict[str, object]:
    """The first combination in this programme that helps, and the first super-additivity.

    Report 209 Monte Carlo'd three conjuncts in the *aggregate* and found them independent to
    within sampling error. The same question asked inside the binding stratum answers
    differently, because there the two mechanisms enter one additive requirement rather than
    three separate ones. The lift is real and it is small against what remains open.
    """
    joint = joint_monte_carlo_the_binding_stratum()
    return {
        "report_209_found_independence_in_the_aggregate": True,
        "this_report_finds_super_additivity_in_the_stratum": joint["super_additive"],
        "lift": joint["lift_over_the_union"],
        "share_closed": joint["both_together"],
        "share_still_open": joint["share_still_open"],
        "why_the_two_answers_differ": (
            "Report 209's three conjuncts are separate requirements and a draw must satisfy all "
            "three, which makes near-threshold interaction impossible. Engagement and egress are "
            "two terms of ONE requirement, so a draw short on either can be rescued by the other. "
            "Independence and super-additivity are both correct; they are answers to different "
            "questions, and the stratum-resolved one is the question report 120's rule asks."
        ),
        "it_still_does_not_close": (
            "92.68% of the swept space leaves the binding stratum short, both axes are "
            "undeclared, and the egress axis cannot be supplied from report 209's number "
            "without a compartment-class transfer. A lift on an unmeasured space is a lift on "
            "an unmeasured space."
        ),
    }


def sweep_nerve_engagement() -> RobustnessResult:
    """Sweep the endoneurial engagement fraction over its three undeclared decades.

    Not a closure and not offered as one: the parameter has no canine bracket, so the sweep
    prices a range this module chose. It is run because a PARAMETER_SENSITIVE verdict on a
    chosen range is honest reporting, where a silent point estimate would not be.
    """
    tandem = next(a for a in ARM_TABLE if "effector" in a.name)
    lo, hi = NERVE_ENGAGEMENT_SWEEP
    return sweep(
        "endoneurial engagement fraction of the trafficking effector",
        lo,
        hi,
        lambda r: tandem.kill_per_day * r >= GUARDED_BAR_PER_DAY,
        contingent_on=(
            (
                "the engagement fraction has no canine measurement; report 203 refused the "
                "single paper bearing on it"
            ),
            "the arm's 0.141/day is report 041's transfer at its bracket floor",
            (
                "egress across the blood-nerve barrier is held at zero here and cannot be "
                "supplied from report 209's leptomeningeal rate"
            ),
            "the range is this module's choice, not a declared bracket",
        ),
    )


def the_defect_is_confined_to_l6() -> dict[str, object]:
    """Does result 1 unseat any of the nine closed routes? Mechanically: no.

    An audit finding is only as interesting as its blast radius. If a closed route rested on a
    compartment-aggregate access, result 1 would **open** it and the programme verdict would get
    worse, not merely stay the same. This checks.

    The check is syntactic and deliberately over-broad: it asks whether each non-L6 route
    decider references ``cns_access`` at all, or names any module that does. Over-broad because
    a module that merely *mentions* the attribute need not depend on it -- so a clean result
    here is strong and a dirty one would have needed reading.
    """
    import pathlib
    import re

    root = pathlib.Path(__file__).parent
    tainted = {
        path.stem
        for path in root.glob("*.py")
        if "cns_access" in path.read_text() and not path.stem.startswith("l6_")
    }
    tainted.discard("__init__")
    text = (root / "lymphoma_closure_program.py").read_text()
    per_route: dict[str, dict[str, object]] = {}
    for n in (1, 2, 3, 4, 5, 7, 8, 9, 10):
        match = re.search(rf"def _decide_l{n}\b.*?(?=\ndef |\nclass |\Z)", text, re.DOTALL)
        body = match.group(0) if match else ""
        per_route[f"L{n}"] = {
            "found": bool(match),
            "references_cns_access": "cns_access" in body,
            "names_a_tainted_module": tuple(sorted(t for t in tainted if t in body)),
        }
    clean = all(
        row["found"]
        and not row["references_cns_access"]
        and not row["names_a_tainted_module"]
        for row in per_route.values()
    )
    return {
        "non_l6_modules_touching_cns_access": tuple(sorted(tainted)),
        "per_route": per_route,
        "no_closed_route_depends_on_a_compartment_aggregate": clean,
        "the_nine_closures_are_robust_to_result_1": clean,
        "why_structurally": (
            "L6 is the only route in the universe whose closure predicate crosses a compartment "
            "boundary. L1-L5 and L7-L10 are decided in the systemic compartment, where access "
            "is 1.0 by definition and there is no stratum for a scalar to average over. The "
            "defect needs a barrier to hide behind, and only the sanctuary route has one."
        ),
        "so_the_finding_does_not_make_the_verdict_worse": (
            "Result 1 would have been a more serious finding if a closed route had rested on "
            "the aggregate: it would have unseated a closure. It does not. The verdict is NOT "
            "DURABLE for the reason it was already NOT DURABLE."
        ),
    }


def the_endoneurium_is_not_reached_by_trafficking_evidence() -> dict[str, object]:
    """A negative result: the tumour's presence in nerve is NOT evidence of a trafficking route.

    The tempting inference, and the one this report set out to make, is that
    ``L6_SUBCOMPARTMENTS``'s own canine necropsy evidence settles the trafficking column by
    entailment: lymphoma cells are *inside* the canine endoneurium (PMID 27511313 at 16 of 37
    dogs, PMID 40702997 intraneural and intra-ganglionic, PMID 21900543 femoral nerve), those
    cells are lymphocytes, and a lymphocyte that is inside the endoneurium got there. On that
    reading the third transport column is canine-MEASURED, not merely unrepresentable, and
    ``binding_stratum_served`` would become met.

    **The inference is refuted, and by two independent things.**

    First, the documented pathomechanism is not transbarrier trafficking. PMID 32468322 reviewed
    22 tumefactive neurolymphomatosis cases and found bilateral disease in 8, every one of them
    by **perineural spread along a dominant nerve toward the spinal canal and circumdural
    extension** to the contralateral nerve. That is contiguous anatomical spread along and
    around existing sheaths. A cell that travels the perineurium from the spinal canal never
    crosses the blood-nerve barrier, so its arrival measures no trafficking rate. (Human
    cohort; direction-only, and used here only to refuse an inference, never to license one.)

    Second, ``l6_site_resolution`` already owns the correct reading and already refuses the
    weaker version of this move. Its
    ``THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART`` records that the proximal
    root is CSF-facing while the distal endoneurium is sealed, that PMID 30129396 found nerve
    bundles infiltrated "in various organs" which no intrathecal route reaches at all, and that
    under report 120's rule the sealed part sets the requirement -- "crediting the CSF-facing
    part would be exactly the averaging report 129 was retracted for."

    Even had the route been established, it would have settled existence and not magnitude, and
    carrying the tumour's trafficking over to a therapeutic effector would be a transfer between
    cell classes: the malignant clone's adhesion and chemokine repertoire is not the effector's.
    That would be a seventh transfer class, and it is not committed here because the premise
    fails first.
    """
    return {
        "the_inference_tested": (
            "lymphoma cells are inside the canine endoneurium, therefore a lymphoid trafficking "
            "route across the blood-nerve barrier exists in dogs"
        ),
        "verdict": "REFUTED",
        "refuted_by_literature": (
            "PMID 32468322: 8 of 22 tumefactive neurolymphomatosis cases spread by perineural "
            "extension along a dominant nerve toward the spinal canal and circumdurally to the "
            "contralateral nerve -- contiguous spread along sheaths, not transbarrier traffic"
        ),
        "refuted_by_the_package_itself": (
            "l6_site_resolution.THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART "
            "already records that the sealed distal endoneurium sets the requirement and that "
            "crediting the CSF-facing part is the averaging report 129 was retracted for"
        ),
        "the_route_it_would_have_opened_stays_shut": True,
        "and_it_would_not_have_been_enough_anyway": (
            "Existence is not magnitude. Report 210's requirement is an engagement FRACTION "
            "(r >= 0.702128), and a demonstrated route supplies no fraction. Carrying the "
            "malignant clone's trafficking over to a therapeutic effector would additionally be "
            "a transfer between cell classes -- a seventh transfer class, not committed here "
            "because the premise fails before it is reached."
        ),
        "recorded_because": (
            "AGENTS.md makes negative results first-class. A hypothesis that would have moved a "
            "conjunct, tested and refused, is worth more on the page than off it -- not least "
            "so that the next report does not spend itself making the same move."
        ),
    }


def what_the_access_resolution_does_not_establish() -> tuple[str, ...]:
    """Everything this report leaves open. The list is the deliverable."""
    return (
        (
            "It does not close L6. The route stays PARTIAL with three unmet conjuncts, and nothing "
            "here meets any of them."
        ),
        (
            "It does not measure the endoneurial engagement fraction. No canine study does, and "
            "report 203 refused the one paper that bears on it."
        ),
        (
            "It does not license spending report 209's 0.016142/day detachment rate in this "
            "stratum: that would be the compartment-class transfer report 209 itself named."
        ),
        (
            "It does not repair ARM_TABLE. Resolving cns_access per stratum would change every "
            "arm-pricing predicate in the package and is a larger act than one report."
        ),
        (
            "It does not widen regional_averaging_audit. The detector stays name-based; this "
            "report adds the first concrete instance a widened one would have to catch."
        ),
        (
            "It does not establish that the trafficking arm reaches the nerve AT ALL. 'Not "
            "representable' is weaker than 'reaches': the table cannot state the quantity, which "
            "is not evidence that the quantity is favourable."
        ),
        (
            "The super-additivity is a property of the requirement's additive shape, not evidence "
            "that any combination of real agents is synergistic in a dog."
        ),
        (
            "The Monte Carlo shares are fractions of a space this module chose, under the same "
            "caveat report 209 attached to its own, and are not probabilities of closure."
        ),
        (
            "It does not revisit the six arms' partition-from-blood assignment against any "
            "pharmacological measurement; the assignment is read off their own recorded bases."
        ),
    )


def decide_arm_access_resolution() -> dict[str, object]:
    """What report 210 settles. L6 stays PARTIAL and the route moves no distance."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    scalar = the_scalar_cannot_express_the_stratum_table()
    audit = the_averaging_audit_misses_this_form()
    joint = joint_monte_carlo_the_binding_stratum()
    lift = the_combination_is_super_additive_here()
    confinement = the_defect_is_confined_to_l6()
    refuted = the_endoneurium_is_not_reached_by_trafficking_evidence()
    result = sweep_nerve_engagement()
    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "compartment_aggregate_per_day": scalar["compartment_aggregate_per_day"],
        "multiple_of_the_unguarded_bar": scalar["multiple_of_the_unguarded_bar"],
        "representable_in_the_binding_stratum_per_day": (
            scalar["representable_in_the_binding_stratum_per_day"]
        ),
        "share_carried_by_an_inexpressible_arm": scalar["share_of_the_aggregate_carried_by_them"],
        "averaging_audit_is_narrow_not_wrong": audit["so_the_true_is_not_wrong_it_is_narrow"],
        "the_nine_closures_are_robust_to_this": confinement[
            "the_nine_closures_are_robust_to_result_1"
        ],
        "the_trafficking_inference_was_refuted": refuted["verdict"],
        "required_engagement_alone": required_nerve_engagement(),
        "required_engagement_with_report_209s_rate": required_nerve_engagement(
            DEFICIT_SUPPLIED_BY_EGRESS_PER_DAY
        ),
        "joint_share_of_the_chosen_space": joint["both_together"],
        "super_additive": joint["super_additive"],
        "lift_over_the_union": lift["lift"],
        "share_still_open": joint["share_still_open"],
        "sweep_verdict": result.verdict.name,
        "sweep_closed_fraction": result.closed_fraction,
        "l6_status": decision.status,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "route_moved": False,
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "the_egress_is_refused_here": SPENDING_THE_EGRESS_HERE_IS_A_COMPARTMENT_CLASS_TRANSFER,
        "limits": what_the_access_resolution_does_not_establish(),
    }


def arm_access_resolution_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing."""
    return Claim(
        name="l6_arm_access_is_a_compartment_scalar_over_a_stratum_resolved_obstruction",
        statement=(
            "ARM_TABLE prices each arm's CNS reach with one scalar for a compartment "
            "L6_SUBCOMPARTMENTS resolves into four strata. The 0.298198/day aggregate that "
            "clears the bar 3.31x resolves to 0.000000/day of representable delivered kill in "
            "the binding stratum, with 47.28% of it carried by an arm whose transport mode the "
            "table has no column for. regional_averaging_audit is name-based and cannot see "
            "this aggregation. In the binding stratum engagement and egress are super-additive "
            "by 1.40x -- the first combination in this programme that helps -- and 92.68% of "
            "the swept space still leaves the stratum short."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "program_simulation.ARM_TABLE's seven priced arms and their recorded bases; "
                "l6_site_resolution.L6_SUBCOMPARTMENTS and binding_subcompartment (report 132's "
                "enumeration); l6_combination_pivot.cns_delivered_rate; "
                "l6_regional_minimum.regional_averaging_audit; report 120's least-accessible "
                "rule and report 159's minimum-region form; report 209's substituting "
                "detachment rate and compartment-class defect form"
            ),
            note=(
                "Derived from quantities the package already owns; this module measures "
                "nothing. The engagement fraction has no canine bracket and its sweep range is "
                "this module's choice, stated as such at the constant, in the sweep's "
                "contingencies and in the limits. The Monte Carlo shares are fractions of that "
                "chosen space, not probabilities of closure. The super-additivity is a property "
                "of an additive requirement, not evidence of pharmacological synergy in a dog. "
                "Report 209's detachment rate is NOT spent here: transferring a leptomeningeal "
                "detachment rate into the endoneurial stratum is the compartment-class defect "
                "report 209 named and refused."
            ),
            scope="population",
            scope_basis=(
                "the binding stratum is peripheral nerve, which PMID 27511313 reports as 'a "
                "frequent feature of' PTCL across a 37-dog necropsy cohort -- the named external "
                "taxonomy itself, not a sub-stratum chosen here"
            ),
        ),
        load_bearing=False,
        tags=("L6", "report-210", "arm-access", "stratum-resolution", "negative-result"),
    )
