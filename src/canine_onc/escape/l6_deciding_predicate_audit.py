"""L6: the deciding sweep prices a transport route the binding stratum refuses.

Report 208. Reports 120, 126, 133, 180 and 205 each named the same defect and none fixed it:
``_decide_l6`` decides L6 on a **systemic-to-CNS** penetration sweep while the route's own
binding sub-compartment is **peripheral nerve**. Report 205 called fixing it the next deliberate
action, and reports 206 and 207 deferred it again. This report performs what can be performed and
shows precisely why the rest cannot be.

Finding 1: the stratum table already refuses the deciding route, in structured fields
-------------------------------------------------------------------------------------
``l6_site_resolution.L6_SUBCOMPARTMENTS`` carries two booleans per stratum. Read as a table:

===================================  ==================  ==========
stratum                              intraventricular    systemic
===================================  ==================  ==========
CSF-suspended                        True                False
leptomeningeal adherent              True                False
intravascular / intraparenchymal     False               True
**peripheral nerve**                 **False**           **False**
===================================  ==================  ==========

The binding stratum is reached by **neither** transport route the platform models, and
``_decide_l6``'s deciding sweep prices the **systemic** one -- the route that serves the single
stratum report 126 showed is partly not a sanctuary at all, since a cell in a vessel lumen sees
plasma-level drug at ``phi = 1`` by location. This is not a prose disagreement between reports:
it is a contradiction between a structured field and a deciding predicate, and
``the_deciding_sweep_prices_a_route_the_binding_stratum_refuses`` checks it mechanically off the
dataclass rather than off any docstring.

Finding 2: report 180's prescription cannot be executed as stated
-----------------------------------------------------------------
"Decide L6 on endoneurial reach rather than CNS penetration" presupposes a stratum-resolved
nitrosourea penetration for the endoneurium. **No such figure exists**, here or in the cited
literature. Worse for the prescription, the one same-experiment cross-barrier comparison this
repository owns cuts against its direction: PMID 8627316 (report 159) measured polyamine-SOD
raising the blood-NERVE barrier's permeability-surface area product **21.1-fold** against the
blood-BRAIN barrier's **17.6-fold (thalamus) to 23.6-fold (caudate-putamen)**. The nerve figure
sits **inside** the brain's regional range. So the nerve barrier is not categorically tighter
than the brain's, and substituting a nerve penetration for a CNS one would license neither a
harder nor an easier requirement.

Transferring that 32 kDa polyamine-conjugated protein's barrier ratio to a small lipophilic
nitrosourea would be a **molecule-class transfer**: fifth in this programme's transfer family,
after endpoint-class (report 193), arm-class (report 197), regimen-class (report 205) and
quantity-class (report 207). Report 208 names it and declines to make it.

Finding 3: the requirement is a disjunction over arms, which the ledger cannot express
--------------------------------------------------------------------------------------
L6's four live requirements do not form one conjunction. They form two conjunctions, one per arm,
and the route closes if **either** arm closes:

* **chemotherapeutic arm** -- ``barrier`` (compartment penetration) AND ``magnitude``
  (additional compartment kill). Both unmet.
* **cellular-effector arm** -- an endoneurial engagement fraction of 1.33% to 17.60%
  (report 203, unowned) AND 3 to 109 days of sustained in-vivo expansion (report 207, unowned).

``ClosureConjunct`` has no arm field, so a route's requirement set is read as a flat conjunction.
Declaring the effector arm's two requirements as conjuncts alongside the chemo arm's would assert
that **both** arms must work, which overstates the requirement and is the mirror image of report
199's defect rather than a fix for it.

**The vocabulary defect does not change the verdict, because every disjunct fails.** It would
begin to matter the moment one arm's conjuncts were met, and it is recorded now rather than then.

What this report changes in the deciding predicate
--------------------------------------------------
One conjunct is **added**, and it is the only one of the four that is genuinely arm-agnostic and
therefore genuinely conjunctive: whichever arm closes L6, the binding stratum must be served by
something. ``binding_stratum_served`` is unmet on the structured fields above. The two existing
conjuncts are **restated** -- ``barrier`` to record that it prices the systemically-reached
stratum rather than the binding one, ``magnitude`` to carry report 205's regimen-class baseline
defect -- and neither is merged away, because report 205's finding is that their *pairing* is
wrong, not that either is wrong for its own question.

Status is unchanged at PARTIAL: ``_status_from_conjunction`` is monotone downward, the deciding
sweep is PARAMETER_SENSITIVE, and a third unmet conjunct cannot move a route that two unmet
conjuncts already held.

Credit: the stratum table and the binding-stratum identification are ``l6_site_resolution``'s and
``l6_peripheral_nerve_sanctuary``'s; the named external taxonomy and the CSF-contact discriminator
are ``l6_neuroanatomical_taxonomy``'s (report 126); the cross-barrier figures are
``l6_regional_minimum``'s (report 159, PMID 8627316); the engagement fraction is
``l6_second_effector_composition``'s (report 203); the duration requirement is
``l6_expansion_duration_requirement``'s (report 207); the two-estimator finding is
``l6_non_binding_sweep``'s (report 205). Nothing numeric is new here.

Limitations: ``what_the_predicate_audit_does_not_establish``.
"""

from __future__ import annotations

import ast
import pathlib
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_expansion_duration_requirement import (
    report_206_stated_no_duration_requirement,
)
from canine_onc.escape.l6_regional_minimum import (
    PUT_SOD_BBB_REGIONAL_FOLD,
    PUT_SOD_BNB_FOLD,
)
from canine_onc.escape.l6_second_effector_composition import (
    decide_second_effector_composition,
)
from canine_onc.escape.l6_site_resolution import L6_SUBCOMPARTMENTS, binding_subcompartment
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ARM_DISJUNCTION_IS_INEXPRESSIBLE",
    "MOLECULE_CLASS_TRANSFER",
    "REPORT_180S_PRESCRIPTION_CANNOT_BE_EXECUTED",
    "THE_STRATUM_TABLE_REFUSES_THE_DECIDING_ROUTE",
    "ArmRequirement",
    "arm_requirement_table",
    "binding_stratum_share_closes",
    "conjunct_staleness_scan",
    "decide_deciding_predicate_audit",
    "deciding_predicate_audit_claim",
    "every_arm_fails_so_the_disjunction_fails",
    "report_180s_prescription_cannot_be_executed_as_stated",
    "sweep_the_binding_stratum_share",
    "the_binding_stratum_is_reached_by_neither_transport_route",
    "the_cross_barrier_comparison_is_a_molecule_class_transfer",
    "the_deciding_sweep_prices_a_route_the_binding_stratum_refuses",
    "the_requirement_is_a_disjunction_over_arms",
    "what_the_predicate_audit_does_not_establish",
]


THE_STRATUM_TABLE_REFUSES_THE_DECIDING_ROUTE: str = (
    "L6_SUBCOMPARTMENTS carries reached_intraventricularly and reached_systemically as "
    "structured booleans. The binding stratum -- peripheral nerve (neurolymphomatosis) -- is "
    "False on both. _decide_l6 nonetheless decides the route on a systemic-to-CNS penetration "
    "sweep, which is the transport route of the ONE stratum whose systemic flag is True. The "
    "contradiction is between a structured field and a deciding predicate, not between two "
    "docstrings, which is why it survived five reports of prose that named it."
)

ARM_DISJUNCTION_IS_INEXPRESSIBLE: str = (
    "ClosureConjunct has no arm field. A route whose closure can be reached by either of two "
    "arms has a requirement of the form (A1 and A2) or (B1 and B2), and the ledger reads any "
    "set of conjuncts as a flat conjunction A1 and A2 and B1 and B2. Declaring all four would "
    "demand that BOTH arms work. For L6 this changes nothing, because every disjunct fails; it "
    "would change the verdict the moment one arm's conjuncts were met."
)

REPORT_180S_PRESCRIPTION_CANNOT_BE_EXECUTED: str = (
    "Report 180 prescribed deciding L6 on endoneurial reach rather than CNS penetration. That "
    "presupposes a stratum-resolved nitrosourea penetration for the endoneurium, and none "
    "exists. The prescription is therefore named as unexecutable rather than deferred a sixth "
    "time. What CAN be done -- declaring that the binding stratum must be served, and recording "
    "that the deciding sweep does not price it -- is done here."
)

MOLECULE_CLASS_TRANSFER: str = (
    "A barrier ratio measured for one molecule applied to a molecule of a different class. "
    "PMID 8627316's blood-nerve to blood-brain comparison is for polyamine-conjugated SOD, a "
    "32 kDa protein crossing by a modulated paracellular route; the nitrosourea L6's mechanism "
    "names is a small lipophilic molecule crossing transcellularly. Fifth in this programme's "
    "transfer family, after endpoint-class (193), arm-class (197), regimen-class (205) and "
    "quantity-class (207). Report 208 names it and does not make it."
)


# --------------------------------------------------------------------------------------
# Finding 1: the stratum table
# --------------------------------------------------------------------------------------


def the_binding_stratum_is_reached_by_neither_transport_route() -> dict[str, object]:
    """Read off the structured fields, not off any docstring."""
    binding = binding_subcompartment()
    rows = tuple(
        {
            "stratum": sc.name,
            "reached_intraventricularly": sc.reached_intraventricularly,
            "reached_systemically": sc.reached_systemically,
            "is_the_binding_stratum": sc.name == binding.name,
        }
        for sc in L6_SUBCOMPARTMENTS
    )
    systemic = tuple(r["stratum"] for r in rows if r["reached_systemically"])
    unreached = tuple(
        r["stratum"]
        for r in rows
        if not r["reached_systemically"] and not r["reached_intraventricularly"]
    )
    return {
        "table": rows,
        "binding_stratum": binding.name,
        "binding_stratum_reached_intraventricularly": binding.reached_intraventricularly,
        "binding_stratum_reached_systemically": binding.reached_systemically,
        "binding_stratum_is_reached_by_neither": not (
            binding.reached_intraventricularly or binding.reached_systemically
        ),
        "strata_reached_systemically": systemic,
        "strata_reached_by_neither": unreached,
        "the_binding_stratum_is_the_only_one_reached_by_neither": unreached == (binding.name,),
        "note": THE_STRATUM_TABLE_REFUSES_THE_DECIDING_ROUTE,
    }


def the_deciding_sweep_prices_a_route_the_binding_stratum_refuses() -> dict[str, object]:
    """The defect, stated as a comparison between the sweep's quantity and the table."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    decision = _decide_l6()
    parameter = decision.sweep_result.parameter
    table = the_binding_stratum_is_reached_by_neither_transport_route()
    return {
        "deciding_sweep_parameter": parameter,
        "the_sweep_prices_a_systemic_transport_route": "penetration" in parameter.lower(),
        "binding_stratum": table["binding_stratum"],
        "binding_stratum_reached_systemically": table["binding_stratum_reached_systemically"],
        "the_sweep_does_not_price_the_binding_stratum": not table[
            "binding_stratum_reached_systemically"
        ],
        "which_stratum_the_sweep_does_price": table["strata_reached_systemically"],
        "and_that_stratum_is_partly_not_a_sanctuary": (
            "report 126, PMID 30286705: canine cerebral intravascular lymphoma is defined by "
            "proliferation within vessel lumina in the absence of a primary extravascular mass, "
            "and a cell in a lumen sees plasma-level drug, so phi = 1 by location"
        ),
        "reports_that_named_this_and_did_not_fix_it": (120, 126, 133, 180, 205),
        "why_it_survived_five_reports": (
            "each named it in prose while the contradiction lives between a structured boolean "
            "and a deciding predicate, and no detector compared those two objects"
        ),
    }


# --------------------------------------------------------------------------------------
# Finding 2: report 180's prescription
# --------------------------------------------------------------------------------------


def the_cross_barrier_comparison_is_a_molecule_class_transfer() -> dict[str, object]:
    """The only same-experiment nerve-versus-brain comparison, and why it cannot be used here."""
    lo, hi = PUT_SOD_BBB_REGIONAL_FOLD
    return {
        "nerve_fold": PUT_SOD_BNB_FOLD,
        "brain_regional_fold": (lo, hi),
        "nerve_sits_inside_the_brain_range": lo <= PUT_SOD_BNB_FOLD <= hi,
        "so_the_nerve_barrier_is_not_categorically_tighter": True,
        "it_licenses_neither_a_harder_nor_an_easier_requirement": True,
        "the_measured_molecule": "polyamine-conjugated SOD, 32 kDa, modulated paracellular route",
        "the_molecule_l6s_mechanism_names": (
            "nimustine, a small lipophilic nitrosourea crossing transcellularly"
        ),
        "defect_form": MOLECULE_CLASS_TRANSFER,
        "transfer_is_declined": True,
    }


def report_180s_prescription_cannot_be_executed_as_stated() -> dict[str, object]:
    """Named as unexecutable rather than deferred a sixth time."""
    cross = the_cross_barrier_comparison_is_a_molecule_class_transfer()
    return {
        "the_prescription": (
            "decide L6 on endoneurial reach rather than CNS penetration (reports 180, 205)"
        ),
        "what_it_presupposes": (
            "a stratum-resolved nitrosourea penetration for the endoneurium, expressed as a "
            "fraction of plasma concentration"
        ),
        "does_that_figure_exist": False,
        "could_it_be_transferred_from_the_cross_barrier_comparison": False,
        "why_not": cross["defect_form"],
        "and_the_direction_would_not_help_either": cross[
            "it_licenses_neither_a_harder_nor_an_easier_requirement"
        ],
        "what_is_done_instead": (
            "the binding stratum's unserved status is declared as an arm-agnostic conjunct, and "
            "the deciding sweep is annotated to record that it prices a different stratum"
        ),
        "times_deferred_before_this_report": 5,
        "note": REPORT_180S_PRESCRIPTION_CANNOT_BE_EXECUTED,
    }


# --------------------------------------------------------------------------------------
# Finding 3: the arm disjunction
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ArmRequirement:
    """One arm's conjunctive requirement set, and whether the arm clears it."""

    __slots__ = ("arm", "owned", "requirements")

    arm: str
    requirements: tuple[str, ...]
    owned: tuple[bool, ...]

    def __post_init__(self) -> None:
        if not self.requirements:
            raise ValueError("an arm with no requirement is not an arm")
        if len(self.requirements) != len(self.owned):
            raise ValueError("every requirement carries exactly one ownership flag")

    @property
    def all_requirements_owned(self) -> bool:
        return all(self.owned)

    @property
    def n_unowned(self) -> int:
        return sum(1 for owned in self.owned if not owned)


def arm_requirement_table() -> tuple[ArmRequirement, ...]:
    """L6's live requirements, grouped by the arm each constrains."""
    effector = decide_second_effector_composition()
    duration = report_206_stated_no_duration_requirement()
    reach_lo = effector["required_reach_at_the_shortest_interval"]
    reach_hi = effector["required_reach_at_the_joint_pessimistic_corner"]
    dur_lo, dur_hi = duration["the_requirement_in_days"]  # type: ignore[misc]
    return (
        ArmRequirement(
            arm="chemotherapeutic (nitrosourea plus prednisolone)",
            requirements=(
                (
                    "barrier: compartment penetration reaching the fraction the arm's own "
                    "systemic rate requires against the margin-guarded growth bar"
                ),
                (
                    "magnitude: additional compartment kill from a named arm graded at or above "
                    "TRANSFERRED"
                ),
            ),
            owned=(False, False),
        ),
        ArmRequirement(
            arm="cellular effector (marking plus a MOMP-independent effector)",
            requirements=(
                (
                    f"endoneurial engagement fraction of {reach_lo:.2%} to {reach_hi:.2%} per "
                    f"cycle (report 203)"
                ),
                (
                    f"{dur_lo:.0f} to {dur_hi:.0f} days of sustained in-vivo expansion "
                    f"(report 207)"
                ),
            ),
            owned=(False, False),
        ),
    )


def the_requirement_is_a_disjunction_over_arms() -> dict[str, object]:
    """Why declaring all four as conjuncts would overstate the requirement."""
    arms = arm_requirement_table()
    return {
        "n_arms": len(arms),
        "requirements_per_arm": tuple(len(a.requirements) for a in arms),
        "the_route_closes_if_either_arm_closes": True,
        "the_ledger_reads_conjuncts_as_a_flat_conjunction": True,
        "declaring_all_four_would_demand_both_arms": True,
        "that_would_overstate_the_requirement": True,
        "and_is_the_mirror_image_of_report_199s_defect": (
            "report 199 found a conjunction that nothing enforced; declaring an arm disjunction "
            "AS a conjunction would enforce a conjunction that does not exist"
        ),
        "note": ARM_DISJUNCTION_IS_INEXPRESSIBLE,
    }


def every_arm_fails_so_the_disjunction_fails() -> dict[str, object]:
    """The reason the vocabulary defect does not change the verdict."""
    arms = arm_requirement_table()
    return {
        "arms": tuple(a.arm for a in arms),
        "arms_clearing_every_requirement": tuple(
            a.arm for a in arms if a.all_requirements_owned
        ),
        "n_unowned_per_arm": tuple(a.n_unowned for a in arms),
        "total_unowned_requirements": sum(a.n_unowned for a in arms),
        "the_disjunction_fails": not any(a.all_requirements_owned for a in arms),
        "so_the_vocabulary_defect_is_latent_not_live": True,
        "when_it_would_become_live": (
            "the first time one arm's requirements are all owned, at which point a flat "
            "conjunction would hold the route open on the other arm's unmet requirements"
        ),
    }


# --------------------------------------------------------------------------------------
# The detector: conjunct staleness
# --------------------------------------------------------------------------------------


def conjunct_staleness_scan() -> tuple[dict[str, object], ...]:
    """Which route conjuncts cite a report older than the newest report about their route.

    ``stale_claim_audit`` scans negative-existence string claims. This scans the **conjuncts**
    themselves: a conjunct whose newest cited report predates the newest report naming its route
    is stating a requirement later work may have relocated. It reports rather than decides.
    """
    source = pathlib.Path(__file__).with_name("lymphoma_closure_program.py").read_text()
    tree = ast.parse(source)
    findings: list[dict[str, object]] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("_decide_l"):
            continue
        route = node.name.removeprefix("_decide_").upper()
        text = ast.get_source_segment(source, node) or ""
        cited = sorted({int(m) for m in _report_numbers(text)})
        if not cited:
            continue
        newest_cited = cited[-1]
        newest_about_route = _newest_report_naming(route)
        findings.append(
            {
                "route": route,
                "newest_report_cited_in_the_predicate": newest_cited,
                "newest_report_naming_the_route": newest_about_route,
                "reports_behind": max(0, newest_about_route - newest_cited),
                "is_stale": newest_about_route > newest_cited,
            }
        )
    return tuple(findings)


def _report_numbers(text: str) -> tuple[str, ...]:
    import re

    return tuple(re.findall(r"report[s]?\s+(\d{3})", text, flags=re.IGNORECASE))


def _newest_report_naming(route: str) -> int:
    """The highest report number in any module docstring that names this route."""
    import re

    newest = 0
    for path in sorted(pathlib.Path(__file__).parent.glob("*.py")):
        try:
            doc = ast.get_docstring(ast.parse(path.read_text())) or ""
        except SyntaxError:  # pragma: no cover - the package parses
            continue
        if not re.search(rf"\b{route}\b", doc):
            continue
        for m in re.findall(r"[Rr]eport[s]?\s+(\d{3})", doc):
            newest = max(newest, int(m))
    return newest


# --------------------------------------------------------------------------------------
# The sweep: the openness is share-invariant
# --------------------------------------------------------------------------------------


def binding_stratum_share_closes(share: float) -> bool:
    """Does L6 clear with the binding stratum unserved, if it holds this share of the burden?

    Report 120's rule in its sharpest form: it does not, for any positive share. The least
    accessible sub-population sets the requirement regardless of how small it is, because the
    residual ``N_i * exp(-(phi_i * k - g) * t)`` of an unserved stratum grows without bound while
    every served stratum's decays. The share scales the residual; it does not change its sign.
    """
    if not 0.0 < share < 1.0:
        raise ValueError("a burden share lies strictly in (0, 1)")
    table = the_binding_stratum_is_reached_by_neither_transport_route()
    return bool(table["binding_stratum_reached_systemically"])


def sweep_the_binding_stratum_share(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Four decades of the binding stratum's burden share. Unanimously open, by construction.

    This sweep exists to make a structural result machine-checked rather than argued: L6's
    openness cannot be dismissed as an artefact of a small sub-population, because no share
    closes it. A ROBUSTLY_OPEN verdict here is the intended and correct outcome.
    """
    return sweep(
        "burden share held by the unserved binding stratum",
        1e-4,
        1e-1,
        binding_stratum_share_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "l6_site_resolution's structured reached_* fields for the peripheral-nerve "
                "stratum, which are assertions about arm classes rather than measured transport "
                "coefficients"
            ),
            (
                "report 120's rule that the least accessible sub-population sets the "
                "requirement, in report 159's spatial form"
            ),
        ),
    )


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_deciding_predicate_audit() -> dict[str, object]:
    """What report 208 settles, and what it changes in the predicate. L6 stays PARTIAL."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    table = the_binding_stratum_is_reached_by_neither_transport_route()
    defect = the_deciding_sweep_prices_a_route_the_binding_stratum_refuses()
    prescription = report_180s_prescription_cannot_be_executed_as_stated()
    disjunction = the_requirement_is_a_disjunction_over_arms()
    fails = every_arm_fails_so_the_disjunction_fails()
    result = sweep_the_binding_stratum_share()
    decision = _decide_l6()
    summary = program_closure_summary()
    names = tuple(c.name for c in decision.closure_conjuncts)
    return {
        "binding_stratum": table["binding_stratum"],
        "binding_stratum_reached_by_neither": table["binding_stratum_is_reached_by_neither"],
        "the_sweep_does_not_price_it": defect["the_sweep_does_not_price_the_binding_stratum"],
        "reports_that_named_this_and_did_not_fix_it": defect[
            "reports_that_named_this_and_did_not_fix_it"
        ],
        "report_180s_prescription_is_unexecutable": not prescription[
            "could_it_be_transferred_from_the_cross_barrier_comparison"
        ],
        "fifth_transfer_class_defect": MOLECULE_CLASS_TRANSFER,
        "the_requirement_is_a_disjunction": disjunction["the_route_closes_if_either_arm_closes"],
        "the_disjunction_fails": fails["the_disjunction_fails"],
        "total_unowned_requirements": fails["total_unowned_requirements"],
        "conjunct_added": "binding_stratum_served",
        "conjuncts_now": names,
        "n_conjuncts_unmet": sum(1 for c in decision.closure_conjuncts if not c.met),
        "share_sweep_verdict": result.verdict.name,
        "share_sweep_closed_fraction": result.closed_fraction,
        "l6_status": decision.status,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            f"Five reports named the same defect and none fixed it: L6's deciding sweep prices "
            f"systemic-to-CNS penetration while the route's binding stratum, "
            f"{table['binding_stratum']}, carries reached_systemically = False AND "
            f"reached_intraventricularly = False in l6_site_resolution's structured fields. It "
            f"survived five reports because the contradiction lives between a boolean field and a "
            f"deciding predicate, and nothing compared those two objects. Report 180's "
            f"prescription -- decide on endoneurial reach instead -- cannot be executed: no "
            f"stratum-resolved nitrosourea penetration exists for the endoneurium, and the one "
            f"same-experiment cross-barrier comparison this repository owns puts the nerve "
            f"barrier's {PUT_SOD_BNB_FOLD:.1f}-fold INSIDE the brain's "
            f"{PUT_SOD_BBB_REGIONAL_FOLD[0]:.1f}-to-{PUT_SOD_BBB_REGIONAL_FOLD[1]:.1f}-fold "
            f"regional range, for a 32 kDa protein whose transfer to a small lipophilic "
            f"nitrosourea would be a molecule-class defect, fifth in this programme's transfer "
            f"family. What can be done is done: the binding stratum's unserved status is now an "
            f"arm-agnostic conjunct of the route. L6's four live requirements are also shown to "
            f"be a disjunction over two arms rather than one conjunction, which ClosureConjunct "
            f"cannot express; the defect is latent rather than live because every one of the "
            f"{fails['total_unowned_requirements']} requirements is unowned and so both arms "
            f"fail. The share sweep is {result.verdict.name} at {result.closed_fraction:.4f}, "
            f"which is the intended outcome: no burden share closes an unserved stratum. "
            f"L6 stays {decision.status}; the program stays {summary['verdict']}."
        ),
    }


def what_the_predicate_audit_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6, and it does not move the route. It makes the route's "
            "requirement harder to misread by adding an unmet conjunct, which is the opposite of "
            "progress toward closure."
        ),
        (
            "It does not execute report 180's prescription. It establishes that the prescription "
            "cannot be executed with any figure this repository or its cited literature owns, "
            "which is a different and weaker result than fixing the predicate numerically."
        ),
        (
            "The reached_* fields it reads are assertions about arm classes made by "
            "l6_site_resolution, not measured transport coefficients. A measured endoneurial "
            "penetration for the nitrosourea would override them, and none exists."
        ),
        (
            "It does not repair the arm-disjunction defect in ClosureConjunct. Adding an arm "
            "field to the dataclass would touch every route in every disease and is named here, "
            "not performed."
        ),
        (
            "The share sweep is ROBUSTLY_OPEN by construction, not by measurement: the predicate "
            "it sweeps ignores its own argument, deliberately, to make report 120's rule "
            "machine-checked. It is evidence about the platform's logic and not about a dog."
        ),
        (
            "conjunct_staleness_scan reports and does not decide. A conjunct citing an older "
            "report is not thereby wrong; it is a candidate for review, and the scan's own "
            "recall is bounded by the report-number regex it uses."
        ),
        (
            "The molecule-class transfer is NAMED and no detector is built for it, as with the "
            "four transfer classes before it. The interprocedural detector that would catch all "
            "five remains unbuilt."
        ),
        (
            "Nothing numeric here is new. Every figure is imported from reports 159, 203, 205 and "
            "207, and the contribution is structural: which quantity the route is decided on, and "
            "which it should be."
        ),
    )


def deciding_predicate_audit_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing."""
    return Claim(
        name="l6_deciding_predicate_prices_the_wrong_stratum",
        statement=(
            "L6's deciding sweep prices systemic-to-CNS penetration while the route's binding "
            "stratum is recorded as reached by neither systemic nor intraventricular transport. "
            "Report 180's prescription to decide on endoneurial reach instead cannot be executed "
            "for want of a stratum-resolved penetration, and the one cross-barrier comparison "
            "available is a molecule-class transfer that is declined. An arm-agnostic conjunct "
            "declaring the binding stratum unserved is added; the route stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_site_resolution.L6_SUBCOMPARTMENTS (structured reached_* fields); "
                "l6_regional_minimum (PMID 8627316); l6_second_effector_composition (report 203); "
                "l6_expansion_duration_requirement (report 207); l6_non_binding_sweep (report 205); "
                "the_forward_path_is_measured_in_the_right_units (report 454)"
            ),
            note=(
                "Structural, not numeric: no new measurement or estimate is introduced. The share "
                "sweep is ROBUSTLY_OPEN by construction and is evidence about the platform's "
                "logic rather than about a dog. The claim is not load-bearing for any closure."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "l6_site_resolution's reached_* fields are assertions about arm classes "
                    "rather than measured transport coefficients"
                ),
                "report 120's least-accessible-sub-population rule, in report 159's spatial form",
                "report 203's endoneurial engagement fraction, which that report left unowned",
                "report 207's duration requirement, which that report left unowned",
                (
                    "report 126's CSF-surface-contact discriminator over the named external "
                    "taxonomy of PMID 27511313, whose two unnamed patterns remain unenumerated"
                ),
                (
                    "report 454's ultrasound enhancement, which is the first MEASURED quantity to "
                    "move this route -- a proportion compared to a proportion, so admissible -- but "
                    "which is transferred from rat and rabbit, the only canine figure being an MRI "
                    "contrast enhancement rather than a drug proportion"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "report_208", "deciding_predicate", "self_correction"),
    )
