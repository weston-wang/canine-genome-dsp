"""Two arm registries, and the load-bearing arm is in only one of them.

Report 232. Follows report 231, part of whose framing this report retracts.

**The retraction first.** Report 231 found that eight lymphoma routes rest on a magnitude
argument and that exactly one, L6, is passed through the conjunct gate, and inferred that the
nine-closed split "reports audit resolution at least as much as evidence". Report 231 also
said explicitly that it did not justify L6's gate. It turns out something does.

``orthogonal_arm_closure.ORTHOGONALITY_TABLE`` asks, for each route, *does a phagocytic arm
use the machinery this escape acts on?* -- so ``True`` means the arm is VULNERABLE to that
escape. **Exactly one row is True, and it is L6.** The arm carries ``cns_access = 0.002``,
priced at the caninised anti-CD20 mAb's measured barrier penetration, and the module states
in a dedicated constant, ``L6_IS_NOT_CLOSED``, that "a sanctuary route is not answered by an
agent that cannot enter the sanctuary".

So the gate sits on L6 because **L6 is the one route the rescuing arm cannot reach**, and the
package says so in a named constant rather than by omission. That is the taxonomy working, not
audit asymmetry. Report 231's structural counts stand -- eight magnitude routes, one gated --
but its implication is withdrawn: the split is not well described as an artefact of audit
resolution when the one gated route is the one route orthogonality demonstrably does not
cover. This is the second self-correction in three reports, after report 229 corrected 227.

**What survives, and it is a real defect.** The arm that closes L5, L7 and L10 is
**absent from** ``program_simulation.ARM_TABLE``. It lives in ``cd47_phagocytic_arm`` and is
reached through ``orthogonal_arm_closure._arm_rate_floor()``. Its net clearance rate floor is
**0.3289/day** -- **1.22x the best arm in the table** (verdinexor, 0.270/day) and **above the
entire ``BACKBONE_KILL_SWEEP`` ceiling of 0.270/day**, so the sweep that prices "the
programme" cannot represent it even at its most favourable end.

The consequences are concrete:

* The closure layer and the simulation layer use **disjoint arm registries**. There is no
  single place that lists the arms this programme relies on.
* Every ``ARM_TABLE``-derived computation -- ``state_kill_per_day``, regimen pricing, margin
  -- silently omits the arm carrying three closures.
* **Report 230's backbone sweep was run on a regimen that excludes it.** That is a correction
  to this author's own work two reports ago: the 90.16% figure describes a seven-arm backbone,
  not the regimen that closes L5, L7 and L10.
* The two facts are linked. If the arm were added to ``ARM_TABLE``, ``state_kill_per_day``
  would have to apply its ``cns_access = 0.002`` in the sanctuary state -- and that is exactly
  the discount which makes it unable to close L6. The registry gap hides the one parameter
  that explains both the nine closures and the one PARTIAL.

**This opens no route.** The orthogonality argument may be entirely sound, and nothing here
disputes the arm's own bracket. What is established is that the programme has two arm
registries that do not agree, and the arm doing the most closure work appears in only one of
them, at a rate the other cannot express.

Source credit: ``cd47_phagocytic_arm``, ``orthogonal_arm_closure`` and
``program_simulation`` of this repository; reports 098-103 for the arm's bracket, and reports
230 and 231 of this author's own, both partly corrected here.

Assumptions and limits are enumerated in :func:`what_the_registry_gap_does_not_establish`.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    program_closure_summary,
)
from canine_onc.escape.orthogonal_arm_closure import (
    _arm_rate_ceiling,
    _arm_rate_floor,
)
from canine_onc.escape.program_simulation import ARM_TABLE

__all__ = [
    "ROUTES_CLOSED_BY_THE_UNTABLED_ARM",
    "THE_GATE_ON_L6_IS_JUSTIFIED_AFTER_ALL",
    "THE_LOAD_BEARING_ARM_IS_NOT_IN_THE_ARM_TABLE",
    "ArmRegistryEntry",
    "arm_registry_parity_audit",
    "decide_arm_registry_parity",
    "the_registry_gap_hides_the_parameter_that_explains_both",
    "the_untabled_arm_exceeds_the_backbone_sweep",
    "what_report_231_got_wrong",
    "what_the_registry_gap_does_not_establish",
]

#: The three routes `orthogonal_arm_closure` closes on the phagocytic arm.
ROUTES_CLOSED_BY_THE_UNTABLED_ARM: tuple[str, ...] = ("L5", "L7", "L10")

THE_GATE_ON_L6_IS_JUSTIFIED_AFTER_ALL: str = (
    "ORTHOGONALITY_TABLE asks whether the phagocytic arm USES the machinery each escape acts "
    "on, so True means the arm is vulnerable to that escape. Exactly one row is True and it is "
    "L6. The arm carries cns_access = 0.002, and orthogonal_arm_closure states in a dedicated "
    "constant that a sanctuary route is not answered by an agent that cannot enter the "
    "sanctuary. So the conjunct gate sits on L6 because L6 is the one route the rescuing arm "
    "cannot reach -- the taxonomy working, not audit asymmetry. Report 231's counts stand; its "
    "inference that the nine-closed split reports audit resolution as much as evidence is "
    "WITHDRAWN"
)

THE_LOAD_BEARING_ARM_IS_NOT_IN_THE_ARM_TABLE: str = (
    "The arm that closes L5, L7 and L10 is absent from program_simulation.ARM_TABLE. It lives "
    "in cd47_phagocytic_arm, reached through orthogonal_arm_closure._arm_rate_floor(), at a "
    "net clearance floor of 0.3289/day -- 1.22x the best tabled arm and ABOVE the whole "
    "BACKBONE_KILL_SWEEP ceiling of 0.270/day. The closure layer and the simulation layer use "
    "disjoint arm registries and no single place lists the arms this programme relies on"
)


@dataclass(frozen=True, slots=True)
class ArmRegistryEntry:
    """One arm, and which of the two registries holds it."""

    name: str
    rate_per_day: float
    in_arm_table: bool
    in_closure_layer: bool
    routes_it_closes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("an arm registry entry must name its arm")
        if self.rate_per_day <= 0:
            raise ValueError(f"{self.name}: a rate must be positive")
        if not (self.in_arm_table or self.in_closure_layer):
            raise ValueError(
                f"{self.name}: an arm in neither registry is not an arm of this programme; "
                "it must be removed rather than recorded"
            )
        if self.routes_it_closes and not self.in_closure_layer:
            raise ValueError(
                f"{self.name}: closes routes {self.routes_it_closes} without being in the "
                "closure layer, which is incoherent and must be re-derived"
            )

    @property
    def in_both_registries(self) -> bool:
        return self.in_arm_table and self.in_closure_layer


def arm_registry_parity_audit() -> dict[str, object]:
    """Compare the simulation layer's arm table against the closure layer's arm."""
    tabled = tuple(
        ArmRegistryEntry(
            name=a.name,
            rate_per_day=a.kill_per_day,
            in_arm_table=True,
            in_closure_layer=False,
        )
        for a in ARM_TABLE
    )
    untabled = ArmRegistryEntry(
        name="CD47/SIRPalpha phagocytic arm",
        rate_per_day=_arm_rate_floor(),
        in_arm_table=False,
        in_closure_layer=True,
        routes_it_closes=ROUTES_CLOSED_BY_THE_UNTABLED_ARM,
    )
    best_tabled = max(a.rate_per_day for a in tabled)
    return {
        "n_arms_in_arm_table": len(tabled),
        "arm_table_names": tuple(a.name for a in tabled),
        "cd47_in_arm_table": any(
            "CD47" in a.name or "SIRP" in a.name.upper() for a in tabled
        ),
        "the_untabled_arm": untabled,
        "routes_it_closes": untabled.routes_it_closes,
        "n_routes_it_closes": len(untabled.routes_it_closes),
        "its_rate_floor": untabled.rate_per_day,
        "its_rate_ceiling": _arm_rate_ceiling(),
        "best_tabled_rate": best_tabled,
        "fold_above_the_best_tabled_arm": untabled.rate_per_day / best_tabled,
        "arms_in_both_registries": tuple(a.name for a in tabled if a.in_both_registries),
        "the_registries_are_disjoint": not any(a.in_both_registries for a in tabled),
        "statement": THE_LOAD_BEARING_ARM_IS_NOT_IN_THE_ARM_TABLE,
    }


def the_untabled_arm_exceeds_the_backbone_sweep() -> dict[str, object]:
    """Its floor is above the sweep's ceiling, so the sweep cannot represent it."""
    _floor, ceiling = BACKBONE_KILL_SWEEP
    arm = _arm_rate_floor()
    return {
        "backbone_kill_sweep": BACKBONE_KILL_SWEEP,
        "arm_rate_floor": arm,
        "arm_floor_exceeds_sweep_ceiling": arm > ceiling,
        "by_what_factor": arm / ceiling,
        "what_that_means": (
            "the sweep that prices 'the programme' cannot represent the arm carrying three "
            "closures, even at its most favourable endpoint. The two layers do not share a "
            "range, let alone a registry"
        ),
        "report_230_correction": (
            "report 230's backbone sweep -- 90.16% of samples clearing the guarded bar -- was "
            "run over BACKBONE_KILL_SWEEP and therefore describes a SEVEN-ARM backbone, not "
            "the regimen that closes L5, L7 and L10. That figure is not wrong about what it "
            "measured; it is narrower than report 230 implied"
        ),
        "whose_error_this_was": "this author's, two reports ago",
    }


def the_registry_gap_hides_the_parameter_that_explains_both() -> dict[str, object]:
    """``cns_access = 0.002`` explains the nine closures and the one PARTIAL at once."""
    return {
        "the_parameter": "cns_access = 0.002 on the phagocytic arm",
        "its_basis": "the caninised anti-CD20 mAb's measured barrier penetration",
        "what_it_explains_about_the_nine": (
            "outside a sanctuary the arm acts at its full bracket, which is why it closes L5, "
            "L7 and L10 and why orthogonality covers nine of the ten axes"
        ),
        "what_it_explains_about_the_one": (
            "in the sanctuary state the same arm is discounted 500-fold, which is why "
            "ORTHOGONALITY_TABLE's only True row is L6 and why L6_IS_NOT_CLOSED exists"
        ),
        "why_the_registry_gap_matters_here": (
            "if the arm were added to ARM_TABLE, state_kill_per_day would have to apply that "
            "0.002 in the in_cns state. Because the arm is absent, the simulator has no way to "
            "express either half of this -- the full rate that closes nine axes or the "
            "discount that fails the tenth"
        ),
        "so_the_gap_hides_the_explanation": True,
        "the_fix_is_not_performed_here": (
            "adding the arm to ARM_TABLE would change state_kill_per_day for every route and "
            "every disease that consumes it, which is a programme-wide repricing and not a "
            "report's worth of work. It is named rather than done"
        ),
    }


def what_report_231_got_wrong() -> dict[str, object]:
    """A partial retraction, stated as plainly as the original claim was."""
    return {
        "what_231_claimed": (
            "that the nine-closed / one-partial split 'reports audit resolution at least as "
            "much as evidence', on the ground that eight routes rest on a magnitude argument "
            "and only L6 is gated"
        ),
        "what_231_said_it_had_not_shown": "that L6's gate is justified",
        "what_this_report_found": (
            "something that justifies it. ORTHOGONALITY_TABLE's only True row is L6, meaning "
            "the phagocytic arm is vulnerable to exactly one escape axis -- anatomy -- and "
            "L6_IS_NOT_CLOSED states that a sanctuary is not answered by an agent that cannot "
            "enter it. The gate is on L6 because L6 is where the rescuing arm fails"
        ),
        "the_boolean_was_read_backwards": (
            "report 231's author read ORTHOGONALITY_TABLE's True as 'the arm is orthogonal "
            "here' when the column asks 'does the arm USE this machinery', i.e. True means "
            "VULNERABLE. The table's own docstring states the column header plainly"
        ),
        "what_stands_from_231": (
            "the structural counts: eight routes rest on a magnitude argument, one is gated, "
            "seven carry no ClosureConjunct, and the gate is monotone downward. Those are "
            "parsed from the source and unaffected"
        ),
        "what_is_withdrawn": (
            "the inference that the split is well described as an artefact of differential "
            "audit resolution. It is not, when the one gated route is the one route "
            "orthogonality demonstrably does not cover"
        ),
        "what_remains_true_of_the_remedy_direction": (
            "lowering L6's gate would still be promoting an open route, and report 231's "
            "refusal to declare conjuncts for the other seven was still right -- now for a "
            "better reason than it gave: six of the seven are covered by an orthogonality "
            "argument it had not read"
        ),
        "second_self_correction_in_three_reports": True,
    }


def decide_arm_registry_parity() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    audit = arm_registry_parity_audit()
    return {
        "act_performed": (
            "audited the two arm registries against each other, and in doing so found that "
            "report 231 read ORTHOGONALITY_TABLE's boolean backwards"
        ),
        "report_231_partially_retracted": True,
        "l6_gate_is_justified_by_the_orthogonality_table": True,
        "n_arms_in_arm_table": audit["n_arms_in_arm_table"],
        "cd47_in_arm_table": audit["cd47_in_arm_table"],
        "routes_closed_by_the_untabled_arm": audit["routes_it_closes"],
        "its_rate_floor": audit["its_rate_floor"],
        "fold_above_the_best_tabled_arm": audit["fold_above_the_best_tabled_arm"],
        "arm_floor_exceeds_backbone_sweep_ceiling": (
            the_untabled_arm_exceeds_the_backbone_sweep()["arm_floor_exceeds_sweep_ceiling"]
        ),
        "the_registries_are_disjoint": audit["the_registries_are_disjoint"],
        "report_230_narrowed": True,
        "arm_added_to_arm_table": False,
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "REPORT 231 READ THE ORTHOGONALITY BOOLEAN BACKWARDS AND ITS AUDIT-RESOLUTION "
            "INFERENCE IS WITHDRAWN: THE GATE SITS ON L6 BECAUSE L6 IS THE ONE ROUTE THE "
            "RESCUING ARM CANNOT REACH, AND THE PACKAGE SAYS SO IN A NAMED CONSTANT. WHAT "
            "SURVIVES IS A REAL DEFECT -- THE ARM THAT CLOSES L5, L7 AND L10 IS ABSENT FROM "
            "ARM_TABLE, AT A FLOOR OF 0.3289/DAY, 1.22x THE BEST TABLED ARM AND ABOVE THE "
            "WHOLE BACKBONE SWEEP CEILING. THE TWO LAYERS SHARE NEITHER A REGISTRY NOR A "
            "RANGE, AND REPORT 230'S OWN SWEEP DESCRIBED A SEVEN-ARM BACKBONE. NO ROUTE "
            "MOVES. L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_registry_gap_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and moves no route. It opens none either: the orthogonality "
            "argument may be entirely sound and nothing here disputes the arm's own bracket"
        ),
        (
            "It does not show the three closures are wrong. An arm missing from a simulation "
            "table is a bookkeeping defect, and the closures rest on the arm's bracket rather "
            "than on ARM_TABLE"
        ),
        (
            "It does not add the arm to ARM_TABLE. Doing so would change state_kill_per_day "
            "for every route and every disease that consumes it -- a programme-wide repricing, "
            "named here and not performed"
        ),
        (
            "It does not re-derive the arm's 0.3289/day floor or its cns_access = 0.002. Both "
            "are taken as reports 098-103 left them and neither was re-read for this report"
        ),
        (
            "It does not establish that L4 and L8, which mention the arm without being closed "
            "on it, are unaffected by the registry gap. They were not traced"
        ),
        (
            "It does not vindicate report 231's remedy direction by argument, only by "
            "coincidence: raising the seven is still the right direction, but six of the seven "
            "turn out to be covered by an orthogonality argument report 231 had not read"
        ),
        (
            "It does not check the other 21 diseases for the same registry split, and they "
            "consume the same ARM_TABLE"
        ),
        (
            "It performs no measurement and reads no literature. Every input is this "
            "repository's own source, which is how both of the errors it corrects arose"
        ),
    )
