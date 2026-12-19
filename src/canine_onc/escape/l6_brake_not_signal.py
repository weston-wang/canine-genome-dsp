"""Report 146 priced the wrong transfer: the nerve arm's deficit is the brake, not the signal.

This module corrects report 146 (CP-121) and relocates the nerve arm's requirement onto a quantity
the platform already owns. It is a self-correction, and the correction has a consequence: report
146's headline 29.96% retained-efficiency requirement is **retired as misconceived**, not merely
revised.

What report 146 got wrong
-------------------------
Report 146 described the compartment's phagocytic bracket of 0.3304-1.0477/day as "the
antibody-directed rate", and asked a receptor-carrying effector to retain a fraction of it -- 29.96%
at the pessimistic corner. That posits an opsonin-to-CAR substitution.

There is no opsonin in the reference condition. ``l6_effector_reach.MICROGLIAL_PHAGOCYTIC_INDEX``,
from which the bracket is built, records its own provenance: *"PMID 30602457, orthotopic T387 glioma,
250 ug Hu5F9-G4 i.p. three times weekly"*. Hu5F9-G4 is an **anti-CD47** agent given as
**monotherapy**. The increments are therefore a **brake-release** rate in which recognition was
supplied by whatever prophagocytic signals the target already carried -- exactly the condition
``l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL`` quotes from the same paper. Asking a CAR to
retain a fraction of a rate measured without any opsonin prices a substitution that does not occur.
The requirement was computed against the wrong reference mechanism, so its number is void regardless
of its arithmetic, which was correct.

What the platform's own canine data says the deficit is not
-----------------------------------------------------------
Report 133's fifth term names the missing thing as "an opsonin that reaches the endoneurium of a
nerve trunk, on a subtype that carries it". The platform's own canine evidence contradicts that
premise. PMID 27856424 (Weiskopf, Anderson, Ito et al., *Cancer Immunol Res* 2016), which
``cd47_phagocytic_arm`` already records as *"not a transfer candidate looking for a canine analogue"*:

* high-affinity SIRPalpha variants were engineered against **canine** CD47;
* **canine** macrophages from three healthy dogs phagocytosed **canine** CLBL-1 DLBCL cells
  significantly more with CV1-hIgG4 than untreated -- the effector is canine, not only the target;
* in vivo, every control progressed to euthanasia while **50% of treated animals had no evidence of
  disease at 200 days (P = 0.002)**, the remainder showing delayed progression.

Viable canine B-cell lymphoma, **no opsonin and no phosphatidylserine exposure**, engulfed to durable
effect in half the animals, with a **censored** survival shape -- the only shape report 034 permits
to close anything. The target surface signal is not the deficit in the reference species.

What the deficit actually is
----------------------------
``cd47_phagocytic_arm`` builds that arm with ``cns_access=0.002``. CV1-hIgG4 is an Fc fusion, so it
is antibody-sized and reaches the compartment at the antibody ratio. **The brake-release agent is
what fails to arrive, not the recognition event.** Report 133's terms 5 and 6 both describe an
opsonin because the arm they were written against was read as opsonin-directed; read against its
actual reference condition, both terms collapse into one: a CD47/SIRPalpha antagonist must reach the
endoneurium, and at 0.002 it does not.

The corrected third horn
------------------------
Report 146's structural move was right and its payload was wrong. The platform has already measured
that *the agent never crosses, the cell does* (PMID 32284604: monocyte-derived macrophages engraft
efficiently into the resident peripheral-nerve macrophage pool during injury). So the modification
that belongs on the effector is **not a chimeric antigen receptor, which supplies recognition that
is not missing** -- it is **disruption of SIRPalpha itself, which supplies brake release that is**.
A SIRPalpha-disrupted engrafting monocyte needs no agent delivered to the compartment at all, because
the brake is released genetically on the cell that crosses.

That substitution also retires the transfer report 146 could not price. The bracket was measured
under brake release with endogenous signals; an effector whose brake is released genetically is
operating under **the same mechanism the bracket measures**, not an analogue of it. There is no
efficiency ratio to estimate. :func:`no_efficiency_transfer_remains` states that.

What remains, and it is two things
-----------------------------------
1. **Epsilon.** ``l8_clearance_mass_balance`` defines the relative engulfability of a viable versus an
   apoptotic cell and requires **0.0769 at a 16 h cycle to 0.2727 at a 48 h cycle**. The platform
   states it is "demonstrably above zero" on PMID 27856424's in-vivo arm and that its magnitude is
   unmeasured. This module does not convert a 50%-disease-free fraction in an NSG host into a numeric
   epsilon; that would be fabricating a value from an endpoint of a different kind.
2. **No engrafting SIRPalpha-disrupted effector has been demonstrated in any species.** Under
   invariant 7 "not demonstrated in dogs" is not itself a gap, but "not demonstrated anywhere, in a
   construct this argument requires" is a different statement and is made plainly here.

Limitations
-----------
- The correction to report 146 is certain; the replacement arm is not closure. L6 stays PARTIAL.
- PMID 27856424's in-vivo host is NSG, which lacks adaptive immunity; the effector there is murine
  even though the in-vitro effector is canine. The 50%/200 d figure is therefore an engraftment-model
  result, and this module uses it to refute the opsonin premise rather than to grant a rate.
- PMID 30602457 is glioma, not lymphoma, and the bracket's transfer into nerve was already recorded
  by report 133 as transferred from CNS increments. Correcting what the increments measure does not
  undo that transfer.
- ``cns_access=0.002`` is the arm's own stored coefficient; this module reads it rather than
  re-deriving it.
- SIRPalpha disruption removes a brake that exists on normal cells too. This module prices
  eradication, not tolerability, and says nothing about on-target effects on normal haematopoietic
  cells.
- The module registers no route and moves no verdict.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.cd47_phagocytic_arm import cd47_arm
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l8_clearance_mass_balance import (
    CELL_CYCLE_SWEEP_HOURS,
    required_relative_engulfability,
)

__all__ = [
    "REPORT_146_PRICED_THE_WRONG_TRANSFER",
    "CorrectedTerm",
    "brake_not_signal_claim",
    "cd47_arm_cns_access",
    "cns_access_does_not_depend_on_the_rate",
    "decide_brake_not_signal",
    "epsilon_is_what_remains",
    "no_efficiency_transfer_remains",
    "report_133_terms_5_and_6_collapse_into_one",
    "the_bracket_was_measured_under_brake_release",
    "the_canine_arm_refutes_the_opsonin_premise",
    "the_corrected_third_horn",
    "what_is_not_demonstrated_anywhere",
]


@lru_cache(maxsize=1)
def cd47_arm_cns_access() -> float:
    """The CD47-blockade arm's own CNS access coefficient, read from the arm that owns it.

    Declaring this as a literal here would make a second owner for a number ``cd47_phagocytic_arm``
    already carries -- the duplicate-ownership defect ``defect_class_audit`` tracks. It is read from
    the constructed arm instead, so a change there propagates rather than diverging.

    ``cns_access`` is a fixed trait of the arm and does not depend on the rate the constructor is
    given, which :func:`cns_access_does_not_depend_on_the_rate` verifies rather than assumes.
    """
    return float(cd47_arm(net_rate_per_day=GUARDED_BAR_PER_DAY).cns_access)


def cns_access_does_not_depend_on_the_rate() -> dict[str, object]:
    """Verify the trait this module reads is fixed, so reading it at one rate is safe."""
    rates = (0.01, GUARDED_BAR_PER_DAY, 0.3304, 1.0477)
    values = {r: float(cd47_arm(net_rate_per_day=r).cns_access) for r in rates}
    return {
        "rates_probed": rates,
        "cns_access_at_each": values,
        "is_invariant": len(set(values.values())) == 1,
        "value": next(iter(values.values())),
        "why_checked": (
            "this module reads the coefficient from a constructor that also takes a rate; if the "
            "coefficient moved with the rate, reading it at one rate would be the "
            "wrong-reference-condition error this very report is correcting"
        ),
    }


REPORT_146_PRICED_THE_WRONG_TRANSFER: str = (
    "Report 146 called the 0.3304-1.0477/day bracket 'the antibody-directed rate' and asked a "
    "receptor-carrying effector to retain 29.96% of it. The bracket's own provenance is PMID "
    "30602457, orthotopic glioma treated with 250 ug Hu5F9-G4 -- an anti-CD47 agent -- as "
    "monotherapy, with recognition supplied by the target's existing prophagocytic signals. There "
    "is no opsonin in the reference condition, so there is no opsonin-to-CAR substitution to price. "
    "The arithmetic was right and the reference mechanism was wrong, which voids the number."
)


@dataclass(frozen=True)
class CorrectedTerm:
    """One of report 133's terms, re-read against the arm's actual reference condition."""

    term: str
    as_written: str
    as_corrected: str

    def __post_init__(self) -> None:
        if not self.term or not self.as_corrected:
            raise ValueError("a corrected term must name itself and its correction")


def the_bracket_was_measured_under_brake_release() -> dict[str, object]:
    """The reference condition for the compartment's phagocytic bracket."""
    return {
        "source": "PMID 30602457",
        "stored_in": "l6_effector_reach.MICROGLIAL_PHAGOCYTIC_INDEX",
        "regimen": "orthotopic T387 glioma, 250 ug Hu5F9-G4 i.p. three times weekly",
        "agent_class": "anti-CD47, i.e. brake release",
        "opsonin_present": False,
        "recognition_supplied_by": (
            "whatever prophagocytic signals the target already carried, which is the condition "
            "l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL quotes from the same paper"
        ),
        "so_report_146_mischaracterised_it": True,
        "consequence": REPORT_146_PRICED_THE_WRONG_TRANSFER,
    }


def the_canine_arm_refutes_the_opsonin_premise() -> dict[str, object]:
    """PMID 27856424: viable canine lymphoma engulfed with no opsonin and no PS exposure."""
    return {
        "source": "PMID 27856424 (Weiskopf, Anderson, Ito et al., Cancer Immunol Res 2016)",
        "platform_already_records_it_as": (
            "not a transfer candidate looking for a canine analogue -- it is canine work"
        ),
        "agent": "high-affinity SIRPalpha variant CV1-hIgG4, engineered against canine CD47",
        "in_vitro": (
            "canine macrophages from three healthy dogs phagocytosed canine CLBL-1 DLBCL "
            "significantly more with CV1-hIgG4 than untreated; the effector is canine, not only "
            "the target"
        ),
        "in_vivo": (
            "every control progressed to euthanasia; 50% of treated animals had no evidence of "
            "disease at 200 days (P = 0.002), the remainder delayed progression"
        ),
        "opsonin_present": False,
        "phosphatidylserine_exposed": False,
        "survival_shape": "censored, which is the only shape report 034 permits to close",
        "what_it_refutes": (
            "report 133's fifth term, which names the missing thing as an opsonin. The target "
            "surface signal is not the deficit in the reference species"
        ),
        "host_caveat": (
            "the in-vivo host is NSG and its effector is murine even though the in-vitro effector "
            "is canine, so this is used to refute the opsonin premise and not to grant a rate"
        ),
    }


def report_133_terms_5_and_6_collapse_into_one() -> tuple[CorrectedTerm, ...]:
    """Both unmet terms describe an opsonin. Read correctly, both describe the brake-release agent."""
    return (
        CorrectedTerm(
            term="target surface signal to engage",
            as_written="an opsonin that reaches the endoneurium, on a subtype that carries it",
            as_corrected=(
                "not missing: PMID 27856424 engulfed viable canine lymphoma with no opsonin and no "
                "PS exposure, to 50% disease-free at 200 days"
            ),
        ),
        CorrectedTerm(
            term="opsonin delivery to the endoneurium of a nerve trunk",
            as_written="an exogenous IgG opsonin has no in-situ route to a nerve trunk",
            as_corrected=(
                "the agent that must arrive is a CD47/SIRPalpha antagonist, not an opsonin, and "
                f"the arm's stored cns_access of {cd47_arm_cns_access()} says it does not arrive "
                "either -- CV1-hIgG4 is an Fc fusion and reaches the compartment at the antibody "
                "ratio"
            ),
        ),
    )


def the_corrected_third_horn() -> dict[str, object]:
    """Report 146's structure was right and its payload was wrong."""
    return {
        "report_146_put_on_the_effector": "a chimeric antigen receptor, supplying recognition",
        "why_that_was_wrong": (
            "recognition is not the deficit; the canine arm engulfed viable lymphoma without any "
            "opsonin"
        ),
        "what_belongs_on_the_effector": (
            "disruption of SIRPalpha itself, supplying brake release, which IS the deficit"
        ),
        "why_it_works_structurally": (
            "the platform already measures that the agent never crosses and the cell does (PMID "
            "32284604: monocyte-derived macrophages engraft efficiently into the resident "
            "peripheral-nerve macrophage pool during injury), so a SIRPalpha-disrupted engrafting "
            "monocyte needs no agent delivered to the compartment at all"
        ),
        "report_146_structure_retained": True,
        "report_146_payload_replaced": True,
    }


def no_efficiency_transfer_remains() -> dict[str, object]:
    """The 29.96% requirement is retired, not revised.

    The figure is computed rather than restated. It was a hard-coded literal here until report
    157, which found it to be the fourth place the platform wrote down a number that
    ``GUARDED_BAR_PER_DAY`` and report 133's resident bracket already determine. Retiring an
    interpretation is not a reason to keep a stale copy of the arithmetic behind it.
    """
    from canine_onc.escape.l6_penetration_threshold import required_penetration_fraction
    from canine_onc.escape.l6_receptor_carrying_effector import (
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    )

    return {
        "report_146_requirement": required_penetration_fraction(
            RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
        ),
        "status": "RETIRED AS MISCONCEIVED",
        "why": (
            "it priced an opsonin-to-CAR substitution against a reference rate measured with no "
            "opsonin. An effector whose brake is released genetically operates under the same "
            "mechanism the bracket measures, not an analogue of it, so there is no efficiency "
            "ratio to estimate"
        ),
        "report_157_reinterpretation": (
            "report 157 found the same arithmetic is the penetration fraction a DELIVERED agent "
            "must achieve in this compartment. That does not revive the efficiency ratio retired "
            "here: this module's argument is about an effector whose brake is released "
            "genetically, which needs no agent delivered and so no penetration fraction either. "
            "The two statements concern different arms and are both current."
        ),
        "what_replaces_it": (
            "epsilon, the relative engulfability of a viable versus an apoptotic cell, which the "
            "platform already owns in l8_clearance_mass_balance"
        ),
        "this_is_a_self_correction": True,
        "corrects": "CP-121 (report 146)",
    }


def epsilon_is_what_remains() -> dict[str, object]:
    """The quantity the corrected arm turns on, with the platform's own requirement."""
    fast_hours, slow_hours = CELL_CYCLE_SWEEP_HOURS[0], CELL_CYCLE_SWEEP_HOURS[1]
    fast = required_relative_engulfability(cell_cycle_hours=fast_hours)
    slow = required_relative_engulfability(cell_cycle_hours=slow_hours)
    return {
        "quantity": (
            "epsilon: the share of engulfment that removal of the inhibitory signal supplies on its "
            "own, without the phosphatidylserine signal"
        ),
        "owned_by": "l8_clearance_mass_balance",
        "required_at_cycle_hours": {
            fast_hours: round(float(fast["required_relative_engulfability"]), 4),
            slow_hours: round(float(slow["required_relative_engulfability"]), 4),
        },
        "platform_states_it_is": "demonstrably above zero, magnitude unmeasured",
        "lower_bound_evidence": (
            "PMID 27856424's monotherapy arm: viable CLBL-1, no opsonin, no PS exposure, 50% with "
            "no evidence of disease at 200 days"
        ),
        "this_module_does_not_convert_that_into_a_number": (
            "a disease-free fraction in an NSG host is an endpoint of a different kind from a "
            "relative engulfability; converting one into the other would be fabricating a value"
        ),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
    }


def what_is_not_demonstrated_anywhere() -> tuple[str, ...]:
    """Stated plainly, and distinguished from 'not demonstrated in dogs'."""
    return (
        (
            "No engrafting SIRPalpha-disrupted effector has been demonstrated in any species. "
            "Invariant 7 says 'not demonstrated in dogs' is not itself a gap; 'not demonstrated "
            "anywhere, in the construct this argument requires' is a different statement, and it "
            "is the one that applies here."
        ),
        (
            "Epsilon's magnitude is unmeasured. The in-vitro canine assay that would give it "
            "reports percent of macrophages positive at a single two-hour timepoint, and measures "
            "absolute rather than relative efficiency."
        ),
        (
            "Engraftment into the resident peripheral-nerve pool is measured during injury (PMID "
            "32284604). Whether a SIRPalpha-disrupted monocyte engrafts into the endoneurium of a "
            "nerve trunk specifically is report 133's spatial term, which report 147 left standing."
        ),
    )


def decide_brake_not_signal() -> dict[str, object]:
    """Decide the correction. One requirement retired, another identified. No route moves."""
    terms = report_133_terms_5_and_6_collapse_into_one()
    epsilon = epsilon_is_what_remains()
    return {
        "report_146_requirement_status": no_efficiency_transfer_remains()["status"],
        "terms_corrected": len(terms),
        "the_deficit_is": "the brake-release agent, not the target surface signal",
        "why_the_agent_fails": f"cns_access = {cd47_arm_cns_access()} for an Fc-sized antagonist",
        "epsilon_required": epsilon["required_at_cycle_hours"],
        "epsilon_measured": False,
        "construct_demonstrated_anywhere": False,
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "is_a_self_correction": True,
    }


def brake_not_signal_claim() -> Claim:
    """The graded claim. Load-bearing: it corrects a load-bearing claim."""
    epsilon = epsilon_is_what_remains()
    return Claim(
        name="the nerve arm's deficit is the brake, not the signal (corrects report 146)",
        statement=(
            "The compartment's phagocytic bracket of 0.3304-1.0477/day was measured under anti-CD47 "
            "monotherapy with no opsonin (PMID 30602457, stored in "
            "l6_effector_reach.MICROGLIAL_PHAGOCYTIC_INDEX), so report 146's 29.96% "
            "retained-efficiency requirement priced an opsonin-to-CAR substitution that does not "
            "occur, and is retired as misconceived rather than revised. The platform's own canine "
            "evidence refutes the premise of report 133's fifth term: PMID 27856424 engulfed viable "
            "canine CLBL-1 DLBCL with canine macrophages, no opsonin and no phosphatidylserine "
            "exposure, leaving 50% of treated animals with no evidence of disease at 200 days while "
            "every control progressed. The deficit is therefore the brake-release agent, which the "
            f"arm's own stored cns_access of {cd47_arm_cns_access()} says does not reach the "
            "compartment. Report 146's structural move survives with its payload replaced: the "
            "modification that belongs on the effector is disruption of SIRPalpha, not a chimeric "
            "antigen receptor, and because the bracket already measures brake release with "
            "endogenous signals there is no efficiency transfer left to price. What remains is "
            "epsilon, required at "
            f"{epsilon['required_at_cycle_hours']}, demonstrably above zero and unmeasured in "
            "magnitude, and the fact that no engrafting SIRPalpha-disrupted effector has been "
            "demonstrated in any species."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_effector_reach.MICROGLIAL_PHAGOCYTIC_INDEX and its recorded provenance (PMID "
                "30602457); cd47_phagocytic_arm's canine arm and its stored cns_access (PMID "
                "27856424); l8_clearance_mass_balance's epsilon requirement; PMID 32284604 for "
                "effector engraftment across the blood-nerve barrier"
            ),
            note=(
                "This is a self-correction of CP-121. The error was not arithmetic: report 146's "
                "29.96% followed correctly from the bracket it used. The error was reading that "
                "bracket as antibody-directed when the module storing it records anti-CD47 "
                "monotherapy, which made the whole substitution it priced the wrong one."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "PMID 27856424's in-vivo host is NSG and its in-vivo effector murine; the "
                    "50%/200-day figure is used to refute the opsonin premise, not to grant a rate"
                ),
                (
                    "PMID 30602457 is glioma; report 133 already recorded the bracket as "
                    "transferred from CNS increments, and correcting what the increments measure "
                    "does not undo that transfer"
                ),
                (
                    "that a SIRPalpha-disrupted monocyte engrafts into the endoneurium of a nerve "
                    "trunk specifically, which is report 133's spatial term and report 147 left "
                    "it standing"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "correction", "immunotherapy", "mechanism", "report-148"),
    )
