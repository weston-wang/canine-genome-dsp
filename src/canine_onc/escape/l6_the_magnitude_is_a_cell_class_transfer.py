"""L6: the priming magnitude is an effector-cell-class transfer; its existence is not.

Report 253. Report 208 named *molecule-class transfer* as a defect class and report 246 built its
detector. A sibling class it did not build is **effector-cell-class transfer** -- applying a quantity
measured on one kind of effector cell to a different kind. Report 160's limit 4 names exactly such a
transfer and the package has never run a detector against it:

    "That the magnitude transfers from a monocytic line to microglia. PMID 32198351 shows the effect
    EXISTS in primary microglia and gives its magnitude for differentiated THP-1 against human glioma
    lines. Using the THP-1 magnitude for the CNS-resident effector is a stipulation, not a
    measurement." -- ``l6_priming_term.what_the_priming_term_does_not_show()[3]``

This module builds the effector-cell-class detector and runs it against that limit. The whole
immunophagocytic priming arm's quantitative requirement-clearing (report 160's
``both_mgmt_strata_clear_the_requirement``) rests on one bracket,
``ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET = (0.15, 0.70)``, and the detector decomposes what that
bracket transfers:

* **Existence transfers cleanly.** PMID 32198351 demonstrated the alkylator-induced,
  calreticulin/LRP1-mediated phagocytosis increase *in primary microglia*, the CNS-resident effector
  this route uses -- not only in bone-marrow-derived and monocytic phagocytes. So the arm is not
  resting on a cross-class extrapolation of a *phenomenon*; the phenomenon is measured in the target
  class. That transfer is CLEAN.
* **Magnitude does not.** The numeric bracket (0.15-0.70) is a differentiated-monocytic-line
  (THP-1) magnitude against human glioma lines. Using it as the microglial magnitude is an
  effector-cell-class transfer -- CLASS_CHANGED -- and it is the number report 160 priced the arm on.

**Direction is unmeasured, and a mechanism argues it could be adverse.** The measured quantity is a
*fractional* increase in a fixed-time phagocytosis index, which normalises to each cell type's
baseline and so transfers better than an absolute rate would. But a fractional increase shrinks as a
cell's baseline recognition approaches its ceiling, and primary microglia are high-constitutive
professional phagocytes, so the fractional increase could be *smaller* in microglia than in a
PMA-differentiated line -- adverse to the arm. This is a mechanism-based consideration, not a
measurement; the detector records the transfer and refuses to assign it a direction.

**This closes nothing and opens nothing.** It confirms, through the first cell-class detector the
package has had, that the priming arm's numeric foundation is an effector-cell-class transfer whose
direction is unknown -- a load-bearing optimism (report 160 took the stipulation in the arm's favour)
that the arm's PARTIAL status already carries. L6 stays PARTIAL and the programme NOT DURABLE. No
clearance value is set and no route is moved. It retires the roadmap's "read report 160's limit 4"
item.

Credit: the defect class is report 208's; the molecule-class detector this is a sibling of is report
246's (:mod:`molecule_class_transfer_audit`); the bracket, the existence-in-microglia evidence and
limit 4 are report 160's (:mod:`l6_priming_term`, PMID 32198351, von Roemeling et al., Nat Commun
11:1508, 2020). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    what_the_priming_term_does_not_show,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "EFFECTOR_CLASS_NAMES",
    "THE_EXISTENCE_IS_MEASURED_IN_THE_TARGET_CLASS",
    "THE_MAGNITUDE_IS_A_MONOCYTIC_LINE_NUMBER",
    "CellClassTransfer",
    "cell_class_claim",
    "decide_the_cell_class_transfer",
    "report_160s_limit_4_is_this_transfer",
    "the_direction_is_unmeasured",
    "the_priming_magnitude_transfers",
    "what_this_cell_class_audit_does_not_establish",
]

#: The effector-cell classes this package's phagocytic evidence is drawn from or applied to. An
#: effector-cell-class transfer applies a quantity measured on one of these to another.
EFFECTOR_CLASS_NAMES: frozenset[str] = frozenset(
    {
        "differentiated monocytic line",
        "bone-marrow-derived macrophage",
        "CNS-resident microglia",
    }
)

THE_EXISTENCE_IS_MEASURED_IN_THE_TARGET_CLASS: str = (
    "PMID 32198351 demonstrated the alkylator-induced, calreticulin/LRP1-mediated phagocytosis "
    "increase in primary microglia -- the CNS-resident effector this route uses -- not only in "
    "bone-marrow-derived and monocytic phagocytes. So the existence of the phenomenon is measured in "
    "the target effector class and transfers cleanly; the arm is not resting on a cross-class "
    "extrapolation of a phenomenon."
)

THE_MAGNITUDE_IS_A_MONOCYTIC_LINE_NUMBER: str = (
    "The numeric bracket the arm is priced on is a differentiated-monocytic-line (THP-1) magnitude "
    "against human glioma lines: 15% higher on the MGMT-proficient line, 70% on the MGMT-deficient "
    "line. Using it as the microglial magnitude is an effector-cell-class transfer. Report 160 took "
    "the stipulation in the arm's favour; the detector flags it and refuses it a direction."
)


@dataclass(frozen=True, slots=True)
class CellClassTransfer:
    """A quantity measured on one effector-cell class and applied to another."""

    quantity: str
    measured_on: str
    applied_to: str
    source: str
    what_was_not_measured: str = ""

    def __post_init__(self) -> None:
        for field, value in (
            ("quantity", self.quantity),
            ("source", self.source),
        ):
            if not value.strip():
                raise ValueError(f"a cell-class transfer needs a {field}")
        for field, value in (("measured_on", self.measured_on), ("applied_to", self.applied_to)):
            if value not in EFFECTOR_CLASS_NAMES:
                raise ValueError(
                    f"{field} must name one of {sorted(EFFECTOR_CLASS_NAMES)}: {value!r}. An "
                    "unnamed effector class hides exactly the transfer this detector exists to find."
                )

    @property
    def class_changed(self) -> bool:
        """Whether the effector-cell class differs between measurement and application."""
        return self.measured_on != self.applied_to

    @property
    def verdict(self) -> str:
        """CLEAN or CLASS_CHANGED."""
        return "CLASS_CHANGED" if self.class_changed else "CLEAN"

    @property
    def is_flagged(self) -> bool:
        """Whether this transfer needs an argument before the quantity may be spent."""
        return self.verdict != "CLEAN"


def the_priming_magnitude_transfers() -> tuple[CellClassTransfer, ...]:
    """The two transfers the priming bracket decomposes into: existence (clean) and magnitude (not)."""
    return (
        CellClassTransfer(
            quantity="existence of the alkylator-induced phagocytosis increase",
            measured_on="CNS-resident microglia",
            applied_to="CNS-resident microglia",
            source="PMID 32198351, demonstrated in primary microglia",
        ),
        CellClassTransfer(
            quantity="magnitude of the alkylator-induced phagocytosis increase",
            measured_on="differentiated monocytic line",
            applied_to="CNS-resident microglia",
            source="PMID 32198351, differentiated THP-1 against human glioma lines",
            what_was_not_measured=(
                "the fractional phagocytosis-index increase in primary microglia; a fixed-time "
                "fractional index shrinks as baseline recognition approaches its ceiling, and "
                "microglia are high-constitutive phagocytes"
            ),
        ),
    )


def report_160s_limit_4_is_this_transfer() -> dict[str, object]:
    """Confirm, read live, that report 160's limit 4 is the magnitude transfer this module flags."""
    limit_4 = what_the_priming_term_does_not_show()[3]
    transfers = {t.quantity.split()[0]: t for t in the_priming_magnitude_transfers()}
    magnitude = next(t for t in the_priming_magnitude_transfers() if "magnitude" in t.quantity)
    existence = next(t for t in the_priming_magnitude_transfers() if "existence" in t.quantity)
    return {
        "report_160_limit_4": limit_4,
        "limit_4_names_a_monocytic_to_microglia_transfer": (
            "monocytic" in limit_4 and "microglia" in limit_4
        ),
        "limit_4_concedes_existence_in_microglia": "EXISTS in primary microglia" in limit_4,
        "the_bracket_it_prices_on": ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
        "magnitude_verdict": magnitude.verdict,
        "existence_verdict": existence.verdict,
        "the_arm_rests_on_a_flagged_transfer": magnitude.is_flagged,
        "but_the_phenomenon_is_measured_in_target_class": not existence.is_flagged,
        "transfers_present": tuple(sorted(transfers)),
    }


def the_direction_is_unmeasured() -> dict[str, object]:
    """Whether the microglial magnitude is larger or smaller than the monocytic one is unmeasured."""
    return {
        "direction_is_measured": False,
        "mitigating_consideration": (
            "the measured quantity is a FRACTIONAL increase in a fixed-time index, normalised to "
            "each cell type's baseline, so it transfers better than an absolute rate would"
        ),
        "aggravating_consideration": (
            "a fractional increase shrinks as baseline recognition nears its ceiling; primary "
            "microglia are high-constitutive professional phagocytes, so the microglial fractional "
            "increase could be SMALLER than the monocytic-line one -- adverse to the arm"
        ),
        "both_are_mechanism_based_inferences_not_measurements": True,
        "the_detector_refuses_to_assign_a_direction": True,
    }


def cell_class_claim() -> Claim:
    """The claim: a cell-class detector, and what it finds about the priming arm's magnitude."""
    return Claim(
        name="l6_effector_cell_class_transfer_adjudication",
        statement=(
            "The effector-cell-class detector, a sibling of report 246's molecule-class detector and "
            "built here at report 253, decomposes the priming arm's numeric foundation. The "
            "EXISTENCE of the alkylator-induced, calreticulin/LRP1-mediated phagocytosis increase is "
            "measured in the target effector class -- primary microglia (PMID 32198351) -- so that "
            "transfer is CLEAN. The MAGNITUDE bracket the arm is priced on (0.15-0.70) is a "
            "differentiated-monocytic-line number applied to microglia -- CLASS_CHANGED -- which is "
            "report 160's own limit 4. Its direction is unmeasured; a fractional-index framing "
            "mitigates the transfer while microglia's high constitutive phagocytosis argues it could "
            "be adverse. The detector sets no clearance value and moves no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 253 from l6_priming_term's ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET "
                "and limit 4 (report 160, PMID 32198351), read live; sibling of report 246's "
                "molecule_class_transfer_audit; defect class named by report 208"
            ),
            note=(
                "A detector and a classification. It confirms the phenomenon is measured in the "
                "target class and the magnitude is not; it sets no clearance value and moves no "
                "route."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the priming arm's requirement-clearing rests on the magnitude bracket, which "
                "report 160's both_mgmt_strata_clear_the_requirement reads from the same constant"),
                ("that a fractional phagocytosis-index increase normalises to baseline, so its "
                "cross-class transfer is better-behaved than an absolute rate but not direction-free"),
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-253", "lymphoma", "cell-class-transfer", "negative-result"),
    )


def what_this_cell_class_audit_does_not_establish() -> tuple[str, ...]:
    """Limits, stated before anything is read out of the detector."""
    return (
        ("That L6 is closed or opened. The route's status is unchanged by this audit; it classifies "
        "a transfer the arm already carried. L6 stays PARTIAL and the programme NOT DURABLE."),
        ("That the microglial magnitude is smaller than the monocytic one. The direction is "
        "unmeasured; the detector records the transfer and the mechanism-based considerations on "
        "both sides, and refuses to assign a direction or a corrected number."),
        ("That the existence transfer removes all cross-class risk. The phenomenon is measured in "
        "primary microglia, but those are not canine microglia; the species transfer is the ordinary "
        "one this package accepts under invariant 2 and is declared, not removed."),
        ("That the detector sweeps the package. It is applied to report 160's priming bracket only; "
        "other effector-cell-class transfers may exist and this module does not enumerate them."),
        ("That a corrected magnitude would close the route. Even a microglial magnitude at the "
        "favourable end would feed a PARTIAL arm whose binding-stratum conjunct is unmet for the "
        "separate reasons reports 169 and 252 give; this audit wires nothing."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_cell_class_transfer() -> dict[str, object]:
    """The decision: the magnitude is a flagged cell-class transfer; the route does not move."""
    summary = program_closure_summary()
    match = report_160s_limit_4_is_this_transfer()
    direction = the_direction_is_unmeasured()
    return {
        "term_audited": "the priming arm's phagocytosis-increase magnitude bracket",
        "detector_built": "effector-cell-class transfer",
        "existence_verdict": match["existence_verdict"],
        "magnitude_verdict": match["magnitude_verdict"],
        "report_160_limit_4_retired": bool(match["limit_4_names_a_monocytic_to_microglia_transfer"]),
        "direction_is_measured": direction["direction_is_measured"],
        "program_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "what_changed": (
            "the first effector-cell-class detector the package has had confirms the priming arm's "
            "numeric foundation is a CLASS_CHANGED transfer (monocytic-line magnitude applied to "
            "microglia) whose direction is unmeasured, while the phenomenon's EXISTENCE is CLEAN "
            "(measured in primary microglia)"
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no clearance value was set; the transfer "
            "was already carried by the arm's PARTIAL status and report 160 declared it as limit 4"
        ),
    }
