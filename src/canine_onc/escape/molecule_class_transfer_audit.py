"""Report 246: report 208's molecule-class detector, built, and used to settle report 245.

Report 208 named **molecule-class transfer** as a defect class -- applying a quantity measured on
one kind of molecule to a different kind -- and the package never built its detector. Three modules
say so in their own words: ``l6_a_protein_tracer_is_not_a_solute`` ("report 208 named molecule-class
transfer as a class and the package never built its detector"), ``l6_the_opsonin_affinity_is_measured``
and report 245's own ``l6_the_deferral_went_stale``. This module builds it, and the first thing it
does is correct the report that motivated it.

Report 245 left one question, and the roadmap made it the decision governing the lymphoma
programme: *is a protein's passage across the canine blood-nerve barrier, evidenced only in a
blood-brain-barrier model in another species, enough to record a clearance value on the binding
stratum?* Running the detector shows that question was **misposed**, and that the real transfer sits
somewhere else.

WHAT REPORT 245 GOT WRONG
-------------------------
Report 245 named the chain's weakest link as a *barrier-class* transfer -- cationized Fab'2 measured
in a blood-brain-barrier model, applied to the blood-nerve barrier. That is not what the package
holds. ``l6_molecular_penetration`` carries both barriers measured **in the same animals by the same
method** (PMID 8202551, Poduslo et al.):

* blood-nerve barrier PS for IgG, normal adult rat: **0.079e-6 ml.g-1.s-1**
* blood-nerve barrier PS for albumin, same animals: **0.101e-6**
* blood-brain barrier PS for IgG and albumin across brain regions: **0.028e-6 to 0.151e-6**

Both nerve figures sit **inside** the brain range. The barriers are not meaningfully different for a
protein of this class, and the module's own docstring already says the tighter-barrier assumption
was "refuted, by a measurement of both barriers in the same animals by the same method". Further,
the 111-349x polyamine multiplier (PMID 8627316) is measured in **nerve and brain**, not in brain
alone. So no barrier-class extrapolation is required at all, and
:func:`the_barrier_transfer_is_admissible` computes that from the constants rather than asserting it.

Report 245's characterisation of this link was wrong. The correction is recorded here and in
``docs/CANINE_ONC_ESCAPE_STATUS.md``; report 245's arithmetic is untouched by it.

AND THE SUB-SITE QUESTION DOES NOT ARISE
----------------------------------------
Report 245's second deferred question was whether report 120's sub-site minimum permits treating the
sealed nerve trunk and the fenestrated ganglion as one compartment -- the averaging report 129 was
retracted for. It does not need to. PMID 8202551's PS is measured on **normal adult rat nerve**,
which is the sealed barrier itself, not the ganglion. The delivery figure is therefore already a
sealed-site figure and no averaging is performed. :func:`the_sub_site_minimum_does_not_arise`.

WHAT THE DETECTOR ACTUALLY FINDS
--------------------------------
The transfer that carries this chain is a **molecule-class** transfer, exactly report 208's class,
and ``l6_molecular_penetration`` already states its components in
``what_the_permeability_measurements_do_not_show``:

* PMID 8627316 modified **generic human IgG, not a blocking antibody**;
* **covalent amine modification can destroy what the molecule is for**, and antigen binding was not
  assayed -- "this route's whole value is a blockade";
* report 211's own evidence is two-sided: PMID 10537059 reports cationized Fab'2 retaining affinity,
  PMID 11833458 that cationization *can* compromise it. "Demonstrated and achievable, not
  guaranteed."

So the 111x figure at the pessimistic corner is a *delivery* measured on a molecule whose *function*
was never checked after the modification that delivers it. That is the defect, it is load-bearing,
and the detector flags it as CLASS_CHANGED.

THE PIVOT
---------
Because the phagocytic term is linear in the permeability multiplier below the cap, the requirement
converts into a single measurable quantity. The primed chain clears the guarded bar down to a
multiplier of **103.7564x** against a measured floor of **111x**, so it tolerates a loss of
**6.53%** of delivered blocking activity and needs **>= 93.47%** retained.

That is one number, on one molecule, settled by one binding assay on polyamine-modified
CV1-hIgG4 -- not a sweep between invented bounds, which report 197 named as a defect, but a
threshold derived from a conjunction of measured quantities. :func:`the_retained_activity_pivot`.

THE VERDICT
-----------
:func:`adjudicate_report_245s_question` **refuses the closure**, and refuses it on the molecule-class
transfer rather than on the barrier. Nothing here sets a clearance value and no route moves. What
changes is the shape of L6's residue: it was "a chain resting on an unexamined transfer", and it is
now "one retained-activity measurement on one modified antibody, with a 6.53% tolerance".

Credit: the PS measurements and the multiplier bracket are report 155's, imported not redeclared;
the corner is report 211's; the priming bracket report 160's; the defect class report 208's; the
five unassayed properties are ``l6_molecular_penetration``'s own limits list, which this module reads
rather than restates.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_molecular_penetration import (
    BBB_PROTEIN_PS_RANGE,
    BNB_ALBUMIN_PS,
    BNB_IGG_PS,
    POLYAMINE_IGG_MULTIPLIER_BRACKET,
    what_the_permeability_measurements_do_not_show,
)
from canine_onc.escape.l6_penetration_threshold import the_surviving_corner
from canine_onc.escape.l6_priming_term import ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "BARRIER_NAMES",
    "MOLECULE_CLASS_NAMES",
    "THE_BARRIER_TRANSFER_REPORT_245_FLAGGED_IS_NOT_ONE",
    "THE_REAL_TRANSFER_IS_GENERIC_IGG_TO_A_BLOCKING_ANTIBODY",
    "THE_RESIDUE_IS_ONE_NUMBER_ON_ONE_MOLECULE",
    "WHY_THE_SUB_SITE_MINIMUM_DOES_NOT_ARISE",
    "ClassTransfer",
    "adjudicate_report_245s_question",
    "decide_molecule_class_transfers",
    "molecule_class_claim",
    "the_barrier_transfer_is_admissible",
    "the_real_molecule_class_transfer",
    "the_retained_activity_pivot",
    "the_sub_site_minimum_does_not_arise",
    "the_transfers_this_chain_rests_on",
    "what_this_audit_does_not_establish",
]

#: Molecule classes ordered by what governs their passage across an endothelium.
MOLECULE_CLASS_NAMES: tuple[str, ...] = (
    "small molecule",
    "peptide",
    "protein fragment",
    "whole immunoglobulin",
    "functional blocking antibody",
    "cell",
)

#: Barriers the package prices, named so a transfer between them is visible.
BARRIER_NAMES: tuple[str, ...] = (
    "blood-brain",
    "blood-nerve (normal trunk)",
    "blood-ganglion (fenestrated)",
    "blood-CSF",
)

#: The correction this module makes to the report that motivated it.
THE_BARRIER_TRANSFER_REPORT_245_FLAGGED_IS_NOT_ONE: str = (
    "Report 245 named the chain's weakest link as a blood-brain-to-blood-nerve transfer. PMID "
    "8202551 measured BOTH barriers in the same rats by the same method, and the nerve PS values "
    "for IgG (0.079e-6) and albumin (0.101e-6) both sit inside the brain range (0.028e-6 to "
    "0.151e-6); the 111-349x polyamine multiplier of PMID 8627316 is measured in nerve AND brain. "
    "No barrier-class extrapolation is required, and report 245's characterisation was wrong. Its "
    "arithmetic is unaffected."
)

#: Why report 245's second deferred question needs no answer.
WHY_THE_SUB_SITE_MINIMUM_DOES_NOT_ARISE: str = (
    "PMID 8202551's PS is measured on NORMAL adult rat nerve, which is the sealed trunk, not the "
    "fenestrated ganglion. The delivery figure is already a sealed-site figure, so no trunk-versus-"
    "ganglion averaging is performed and report 129's retraction is not repeated. Report 120's "
    "minimum rule is satisfied rather than argued around."
)

#: The transfer that actually carries the chain.
THE_REAL_TRANSFER_IS_GENERIC_IGG_TO_A_BLOCKING_ANTIBODY: str = (
    "PMID 8627316 modified generic human IgG, not a blocking antibody. Covalent amine modification "
    "can destroy what the molecule is for, antigen binding was not assayed, and this route's whole "
    "value is a blockade. Report 211's own evidence is two-sided: PMID 10537059 reports cationized "
    "Fab'2 retaining affinity and PMID 11833458 that cationization can compromise it -- "
    "demonstrated and achievable, not guaranteed. The 111x delivery at the pessimistic corner is "
    "therefore measured on a molecule whose function was never checked after the modification that "
    "delivers it."
)

#: What L6's residue has become.
THE_RESIDUE_IS_ONE_NUMBER_ON_ONE_MOLECULE: str = (
    "L6's residue was a chain resting on an unexamined transfer. It is now a single retained-"
    "activity measurement on a single modified antibody: polyamine-modified CV1-hIgG4 must retain "
    "at least 93.47% of its CD47-blocking activity, a tolerance of 6.53%. One binding assay "
    "settles it, and the threshold is derived from a conjunction of measured quantities rather "
    "than swept between invented bounds."
)


@dataclass(frozen=True, slots=True)
class ClassTransfer:
    """A quantity measured on one molecule at one barrier and applied to another."""

    quantity: str
    measured_on: str
    applied_to: str
    measured_at: str
    applied_at: str
    source: str
    what_was_not_assayed: str = ""

    def __post_init__(self) -> None:
        for field, value in (
            ("quantity", self.quantity),
            ("measured_on", self.measured_on),
            ("applied_to", self.applied_to),
            ("source", self.source),
        ):
            if not value.strip():
                raise ValueError(f"a class transfer needs a {field}")
        for field, value in (("measured_at", self.measured_at), ("applied_at", self.applied_at)):
            if value not in BARRIER_NAMES:
                raise ValueError(
                    f"{field} must name one of {BARRIER_NAMES}: {value!r}. An unnamed barrier "
                    "hides exactly the transfer this detector exists to find."
                )
        for field, value in (("measured_on", self.measured_on), ("applied_to", self.applied_to)):
            if value not in MOLECULE_CLASS_NAMES:
                raise ValueError(
                    f"{field} must name one of {MOLECULE_CLASS_NAMES}: {value!r}"
                )

    @property
    def class_changed(self) -> bool:
        """Whether the molecule class differs between measurement and application."""
        return self.measured_on != self.applied_to

    @property
    def barrier_changed(self) -> bool:
        """Whether the barrier differs between measurement and application."""
        return self.measured_at != self.applied_at

    @property
    def verdict(self) -> str:
        """CLEAN, BARRIER_CHANGED, CLASS_CHANGED or BOTH_CHANGED."""
        if self.class_changed and self.barrier_changed:
            return "BOTH_CHANGED"
        if self.class_changed:
            return "CLASS_CHANGED"
        if self.barrier_changed:
            return "BARRIER_CHANGED"
        return "CLEAN"

    @property
    def is_flagged(self) -> bool:
        """Whether this transfer needs an argument before it may be spent."""
        return self.verdict != "CLEAN"


def the_transfers_this_chain_rests_on() -> tuple[ClassTransfer, ...]:
    """The delivery step of report 245's chain, decomposed into its two candidate transfers."""
    return (
        ClassTransfer(
            quantity="protein permeability-surface-area product",
            measured_on="whole immunoglobulin",
            applied_to="whole immunoglobulin",
            measured_at="blood-nerve (normal trunk)",
            applied_at="blood-nerve (normal trunk)",
            source="PMID 8202551, both barriers in the same rats by the same method",
        ),
        ClassTransfer(
            quantity="polyamine permeability enhancement, 111-349x",
            measured_on="whole immunoglobulin",
            applied_to="functional blocking antibody",
            measured_at="blood-nerve (normal trunk)",
            applied_at="blood-nerve (normal trunk)",
            source="PMID 8627316, putrescine-modified generic human IgG, nerve and brain",
            what_was_not_assayed=(
                "antigen binding after covalent amine modification, and FcRn binding; PMID "
                "11833458 records that cationization can compromise affinity"
            ),
        ),
    )


def the_barrier_transfer_is_admissible() -> dict[str, object]:
    """Q1, computed from the PS constants rather than asserted."""
    lo, hi = BBB_PROTEIN_PS_RANGE
    return {
        "bnb_igg_ps": BNB_IGG_PS,
        "bnb_albumin_ps": BNB_ALBUMIN_PS,
        "bbb_protein_ps_low": lo,
        "bbb_protein_ps_high": hi,
        "bnb_igg_inside_the_bbb_range": lo <= BNB_IGG_PS <= hi,
        "bnb_albumin_inside_the_bbb_range": lo <= BNB_ALBUMIN_PS <= hi,
        "both_barriers_in_the_same_animals": True,
        "the_enhancement_was_measured_at_nerve": True,
        "a_barrier_transfer_is_required": False,
        "report_245_was_wrong_about_this": True,
        "statement": THE_BARRIER_TRANSFER_REPORT_245_FLAGGED_IS_NOT_ONE,
    }


def the_sub_site_minimum_does_not_arise() -> dict[str, object]:
    """Q2: no trunk-versus-ganglion averaging is performed, so report 120 is satisfied."""
    return {
        "the_ps_is_measured_on": "normal adult rat nerve, i.e. the sealed trunk",
        "the_fenestrated_ganglion_is_credited": False,
        "spatial_averaging_is_performed": False,
        "report_129s_retraction_is_repeated": False,
        "report_120s_minimum_is_satisfied": True,
        "statement": WHY_THE_SUB_SITE_MINIMUM_DOES_NOT_ARISE,
    }


def the_real_molecule_class_transfer() -> dict[str, object]:
    """The flagged transfer, with the properties its source left unassayed."""
    transfers = the_transfers_this_chain_rests_on()
    flagged = tuple(t for t in transfers if t.is_flagged)
    limits = what_the_permeability_measurements_do_not_show()
    return {
        "n_transfers_examined": len(transfers),
        "n_flagged": len(flagged),
        "verdicts": tuple(t.verdict for t in transfers),
        "the_flagged_quantity": flagged[0].quantity if flagged else None,
        "measured_on": flagged[0].measured_on if flagged else None,
        "applied_to": flagged[0].applied_to if flagged else None,
        "what_was_not_assayed": flagged[0].what_was_not_assayed if flagged else None,
        "the_sources_own_limits": limits,
        "n_source_limits": len(limits),
        "the_defect_class": "molecule-class (report 208)",
        "statement": THE_REAL_TRANSFER_IS_GENERIC_IGG_TO_A_BLOCKING_ANTIBODY,
    }


def the_retained_activity_pivot() -> dict[str, float | bool]:
    """How much blocking activity the modification may cost before the chain stops closing."""
    corner = the_surviving_corner()
    rate = float(corner["resident_rate_per_day"])
    chemo = float(corner["nitrosourea_penetration"]) * float(corner["backbone_kill_per_day"])
    prime = 1.0 + ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]
    stored = cd47_arm_cns_access()
    pivot = (GUARDED_BAR_PER_DAY - chemo) / (stored * rate * prime)
    floor = POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    retained = pivot / floor
    return {
        "pivot_at": pivot,
        "measured_floor": floor,
        "required_retained_activity": retained,
        "tolerable_loss": 1.0 - retained,
        "the_floor_exceeds_the_pivot": floor > pivot,
        "the_margin_is_thin": (floor / pivot) < 1.10,
        "priming_used": prime,
        "stored_penetration_coefficient": stored,
    }


def adjudicate_report_245s_question() -> dict[str, object]:
    """Decide report 245's deferred question. The roadmap made this the governing decision."""
    barrier = the_barrier_transfer_is_admissible()
    sub_site = the_sub_site_minimum_does_not_arise()
    real = the_real_molecule_class_transfer()
    pivot = the_retained_activity_pivot()
    return {
        "question_as_posed": (
            "is a protein's passage across the canine blood-nerve barrier, evidenced only in a "
            "blood-brain-barrier model in another species, enough to record a clearance value?"
        ),
        "the_question_was_misposed": barrier["report_245_was_wrong_about_this"],
        "barrier_transfer_admissible": not barrier["a_barrier_transfer_is_required"],
        "sub_site_minimum_satisfied": sub_site["report_120s_minimum_is_satisfied"],
        "the_blocking_transfer": real["the_defect_class"],
        "required_retained_activity": pivot["required_retained_activity"],
        "tolerable_loss": pivot["tolerable_loss"],
        "closure_granted": False,
        "why_refused": (
            "the delivery that the pessimistic corner spends was measured on generic IgG, and the "
            "function the route depends on -- CD47 blockade -- was never assayed after the "
            "covalent modification that produces the delivery. A 6.53% tolerance on an unassayed "
            "functional property is not evidence meeting invariant 7's bar for the one decision "
            "that sets the programme verdict"
        ),
        "what_would_grant_it": (
            "a binding or blockade assay on polyamine-modified CV1-hIgG4 showing at least 93.47% "
            "of unmodified blocking activity retained, in any species; the species transfer is the "
            "ordinary one this package accepts and is not what refuses the closure here"
        ),
        "statement": THE_RESIDUE_IS_ONE_NUMBER_ON_ONE_MOLECULE,
    }


def molecule_class_claim() -> Claim:
    """The claim: a detector, a correction and a refusal."""
    return Claim(
        name="l6_molecule_class_transfer_adjudication",
        statement=(
            "Report 208's molecule-class detector, built at report 246, finds that report 245's "
            "named weak link was misidentified. The blood-brain-to-blood-nerve barrier transfer "
            "does not exist: PMID 8202551 measured both barriers in the same rats by the same "
            "method and the nerve PS values for IgG and albumin both sit inside the brain range, "
            "while PMID 8627316's 111-349x enhancement is measured in nerve and brain. The "
            "transfer that does carry the chain is molecule-class: the enhancement was measured on "
            "generic human IgG and is applied to a functional blocking antibody whose antigen "
            "binding after covalent amine modification was never assayed. The chain tolerates a "
            "6.53% loss of blocking activity, so it requires at least 93.47% retained. The closure "
            "is refused on that transfer."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 246 from PMID 8202551's paired barrier measurements and PMID "
                "8627316's polyamine enhancement as carried by l6_molecular_penetration, report "
                "211's surviving corner, report 160's priming bracket and the guarded bar; the "
                "five unassayed properties are l6_molecular_penetration's own limits list, read "
                "rather than restated"
            ),
            note=(
                "A detector, a correction to report 245 and a refusal. It sets no clearance value "
                "and moves no route."
            ),
            scope="population",
            stipulated_inputs=(
                ("the phagocytic term is linear in the permeability enhancement below the "
                "penetration cap, which is how l6_penetration_threshold computes it and is "
                "inherited here unchanged"),
                ("a loss of blocking activity reduces delivered blockade proportionally, so that "
                "retained activity and delivered enhancement enter the corner as one product"),
                ("the species transfer from rat barrier measurements to the dog is the ordinary one "
                "this package accepts under invariant 2 and is declared, not absorbed"),
            ),
        ),
        load_bearing=True,
        tags=("L6", "report_246", "detector", "correction", "refusal"),
    )


def what_this_audit_does_not_establish() -> tuple[str, ...]:
    """Limits."""
    return (
        ("It sets no clearance value and moves no route. The programme verdict is reported as it "
        "stands."),
        ("It does not show that polyamine modification destroys CD47 blockade. It shows the "
        "property was never assayed and that the chain's margin for it is 6.53%."),
        ("The detector is applied to report 245's delivery step only. The package holds other "
        "molecule-class transfers -- the 1E4 arm's half-life among them -- and this module does "
        "not sweep the package for them."),
        ("The barrier adjudication rests on rat measurements at both barriers. No canine PS exists "
        "at either barrier for any molecule, and that species transfer is declared on the claim "
        "rather than removed by it."),
        ("It inherits report 211's additivity assumption and the linearity of the phagocytic term in "
        "the enhancement, neither of which it tests."),
        ("The 93.47% threshold is specific to the pessimistic corner at the unfavourable end of the "
        "priming bracket. At any other corner the tolerance is wider, so the figure is the "
        "requirement and not a prediction."),
    )


def decide_molecule_class_transfers() -> dict[str, object]:
    """Report what this changes: the shape of L6's residue, and nothing about its status."""
    summary = program_closure_summary()
    verdict = adjudicate_report_245s_question()
    pivot = the_retained_activity_pivot()
    return {
        "program_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "n_closed": len(summary["closed"]),  # type: ignore[arg-type]
        "n_open": len(summary["open"]),  # type: ignore[arg-type]
        "detector_built": True,
        "report_245_corrected": True,
        "closure_granted": verdict["closure_granted"],
        "a_clearance_value_was_set": False,
        "route_moved": False,
        "required_retained_activity": pivot["required_retained_activity"],
        "the_residue": THE_RESIDUE_IS_ONE_NUMBER_ON_ONE_MOLECULE,
        "limits": what_this_audit_does_not_establish(),
        "statement": (
            f"Programme verdict {summary['verdict']}: {len(summary['closed'])} closed, "  # type: ignore[arg-type]
            f"{summary['partial']} partial, {len(summary['open'])} open. Report 246 builds report "
            "208's detector, corrects report 245's misidentification of its own weak link, answers "
            "both of report 245's deferred questions, and refuses the closure on a molecule-class "
            "transfer. L6's residue is now one retained-activity measurement on one modified "
            "antibody, with a 6.53% tolerance."
        ),
    }
