"""L6: the whole priming-arm residue reduces to one unmeasured biophysical quantity.

Report 251. A reduction, from the platform's own work, composing reports 169 and 250.

Report 169 (:mod:`l6_attribution_by_saturation`) priced three attributions of the trained
phagocytic enhancement and, by a declared weighting of PMID 18332220's saturation structure, leaned
to the one that fails: the enhancement acts on the braked myosin-execution stage, giving a
receptor-independent share sigma of 0.16-0.25 and meeting 0 of 5 governing rows. Its own limit 1
named the gap that would flip the sign: "F-actin LOCALISATION invariance is not actin THROUGHPUT
invariance ... a trained cell could raise basal throughput with unchanged synaptic F-actin intensity,
which would move weight back to the scaffold and basal attributions." The scaffold attribution scales
every term of the engulfment rate by (1+epsilon), so sigma is identically 1 whatever the brake does,
and it meets 3 of 5 governing rows.

Report 250 (:mod:`l6_induction_persistence_coupling`) removed the other free axis: the induction
half-time is the fast end of one coupled timescale, and the realised value on the acute
LRP1/calreticulin axis is sub-day (surface calreticulin appears 1-4 h after ER stress).

**Composing the two collapses L6's governing residue to a single question.** On the governing
MGMT-proficient stratum the required shared fraction is 0.6144 at a 0.25 d induction, 0.6800 at 0.5 d
and 0.8308 at 1.0 d, rising past 1 only at 2.0 d and slower. The scaffold attribution's sigma = 1
clears every row with an induction half-time at or under 1.0 d -- and report 250's realised induction
is well under that. So under the scaffold reading the governing stratum **clears**; under the myosin
reading it **fails**. Nothing else is free. The whole durability of the priming-arm line now turns on
one dimensionless, unmeasured biophysical quantity:

    does the trained metabolic capacity increase raise the basal, myosin-independent engulfment
    THROUGHPUT (scaffold, clears), or only the braked myosin ATPase (myosin, fails)?

**This report does not answer that question, and it does not close the route.** Report 169's
conservative reading -- that the basal stage is contact-limited, so a capacity increase reaches only
the unsaturated myosin stage -- is grounded in a real measurement (synaptic F-actin enrichment tracks
contact, not output, PMID 18332220) and remains the faithful call. It is sub-bar on the governing
stratum. The scaffold reading needs the basal engulfment throughput to be capacity-limited, which the
localisation measurement does not establish. The quantity is unmeasured; the conservative reading
fails; L6 stays **PARTIAL** and the programme **NOT DURABLE**. What this report adds is that the
residue is now exactly one biophysical quantity, not a family of free parameters, and that resolving
it one way would clear the governing stratum at report 250's realised induction.

The binding stratum also carries a MEASURED canine refutation of the *direct-penetration* arm (PMID
40702997); this report concerns the *immunophagocytic* arm, which that refutation does not bind, and
adds no clearance value to either.

Credit: the attributions and their shares are report 169's (:mod:`l6_attribution_by_saturation`,
PMID 18332220, 34740960); the required shared fractions are report 165's
(:mod:`l6_opsonin_axis_transfer`); the induction resolution is report 250's
(:mod:`l6_induction_persistence_coupling`). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_attribution_by_saturation import (
    attributions,
    what_the_saturation_attribution_does_not_show,
)
from canine_onc.escape.l6_opsonin_axis_transfer import shared_fraction_grid

__all__ = [
    "THE_CONSERVATIVE_READING_IS_GROUNDED_AND_SUB_BAR",
    "THE_GLOBAL_CAPACITY_READING_CLEARS_AT_THE_REALISED_INDUCTION",
    "THE_RESIDUE_IS_ONE_UNMEASURED_BIOPHYSICAL_QUANTITY",
    "BranchOutcome",
    "biophysical_reduction_claim",
    "decide_the_reduction",
    "the_governing_rows_under_each_reading",
    "the_realised_induction_lands_on_the_cleared_rows",
    "the_single_unmeasured_quantity",
    "what_this_reduction_does_not_establish",
]


THE_RESIDUE_IS_ONE_UNMEASURED_BIOPHYSICAL_QUANTITY: str = (
    "After report 250 fixed the induction half-time as the fast end of one coupled timescale, the "
    "priming-arm residue is a single dimensionless question: does the trained metabolic capacity "
    "increase raise the basal, myosin-independent engulfment throughput (report 169's scaffold "
    "attribution, sigma = 1, clears) or only the braked myosin ATPase (report 169's myosin "
    "attribution, sigma = 0.16-0.25, fails)? That reduces to whether the basal engulfment stage is "
    "throughput/capacity-limited or contact-limited -- the gap report 169's limit 1 named as the one "
    "that changes the sign."
)

THE_GLOBAL_CAPACITY_READING_CLEARS_AT_THE_REALISED_INDUCTION: str = (
    "On the governing MGMT-proficient stratum the required shared fraction is 0.6144 at a 0.25 d "
    "induction half-time, 0.6800 at 0.5 d and 0.8308 at 1.0 d, passing 1 only at 2.0 d and slower. "
    "The scaffold attribution's sigma = 1 clears every row at or under a 1.0 d induction, and report "
    "250's realised acute induction is sub-day. So under the scaffold reading the governing stratum "
    "clears; the two slow rows it misses are at induction half-times the coupled timescale does not "
    "realise on the acute axis."
)

THE_CONSERVATIVE_READING_IS_GROUNDED_AND_SUB_BAR: str = (
    "Report 169's myosin reading is not a default; it rests on a measurement -- synaptic F-actin "
    "enrichment tracks initial contact rather than the ultimate level of phagocytosis and is "
    "unchanged while phagocytosis changes two- to threefold (PMID 18332220) -- read as the basal "
    "stage being contact-limited, so a capacity increase reaches only the unsaturated myosin stage, "
    "which the brake caps. On the governing stratum that is sub-bar. The scaffold reading needs the "
    "basal engulfment THROUGHPUT to be capacity-limited, which a localisation measurement cannot "
    "establish. Neither is proven; the conservative reading fails, so the route stays PARTIAL."
)


@dataclass(frozen=True)
class BranchOutcome:
    """One attribution branch's share and the governing rows it meets at report 250's induction."""

    key: str
    sigma_low: float
    sigma_high: float
    governing_rows_cleared: tuple[float, ...]
    governing_rows_missed: tuple[float, ...]

    def __post_init__(self) -> None:
        if self.sigma_low <= 0.0 or self.sigma_high <= 0.0:
            raise ValueError("shares must be positive")
        if self.sigma_high < self.sigma_low:
            raise ValueError("sigma_high must be at or above sigma_low")

    @property
    def clears_the_governing_stratum_somewhere(self) -> bool:
        return len(self.governing_rows_cleared) > 0


def _governing_requirements() -> tuple[tuple[float, float], ...]:
    """(induction half-time days, required shared fraction) for the governing stratum, read live."""
    rows: list[tuple[float, float]] = []
    for req in shared_fraction_grid():
        if req.stratum == "MGMT-proficient":
            rows.append((req.reference_induction_half_time_days, req.required_shared_fraction))
    return tuple(sorted(rows))


def the_governing_rows_under_each_reading() -> tuple[BranchOutcome, ...]:
    """For each report 169 attribution, the governing rows its share clears (worst-case share)."""
    requirements = _governing_requirements()
    outcomes: list[BranchOutcome] = []
    for attribution in attributions():
        # The worst-case (lowest) share is the honest test of whether a branch clears a row.
        worst_share = attribution.sigma_low
        cleared = tuple(h for h, req in requirements if worst_share >= req)
        missed = tuple(h for h, req in requirements if worst_share < req)
        outcomes.append(
            BranchOutcome(
                key=attribution.key,
                sigma_low=attribution.sigma_low,
                sigma_high=attribution.sigma_high,
                governing_rows_cleared=cleared,
                governing_rows_missed=missed,
            )
        )
    return tuple(outcomes)


def the_realised_induction_lands_on_the_cleared_rows() -> dict[str, object]:
    """Report 250's realised acute induction (sub-day) sits on the scaffold branch's cleared rows."""
    requirements = _governing_requirements()
    outcomes = {o.key: o for o in the_governing_rows_under_each_reading()}
    scaffold = outcomes["scaffold"]
    myosin = outcomes["myosin"]
    # Report 250's acute LRP1/calreticulin induction is 1-4 h = 0.04-0.17 d, below the 1.0 d row.
    realised_induction_days_upper = 4.0 / 24.0
    fastest_grid_rows = tuple(h for h, _ in requirements if h <= 1.0)
    return {
        "governing_requirements_induction_days_to_required_fraction": requirements,
        "realised_acute_induction_days_upper_bound": realised_induction_days_upper,
        "grid_rows_at_or_under_one_day": fastest_grid_rows,
        "scaffold_clears_these_rows": scaffold.governing_rows_cleared,
        "scaffold_clears_the_realised_induction": all(
            h in scaffold.governing_rows_cleared for h in fastest_grid_rows
        ),
        "myosin_clears_any_governing_row": myosin.clears_the_governing_stratum_somewhere,
        "the_two_rows_the_scaffold_branch_misses_are_slower_than_realised": tuple(
            h for h in scaffold.governing_rows_missed
        ),
    }


def the_single_unmeasured_quantity() -> dict[str, object]:
    """Name the one quantity L6's governing residue reduces to, and what each value implies."""
    outcomes = {o.key: o for o in the_governing_rows_under_each_reading()}
    return {
        "quantity": (
            "whether the trained metabolic capacity increase raises the basal, myosin-independent "
            "engulfment THROUGHPUT, or only the braked myosin ATPase"
        ),
        "it_is_dimensionless": True,
        "it_is_unmeasured": True,
        "named_by": "report 169's limit 1 (F-actin localisation invariance is not throughput invariance)",
        "if_capacity_limited_basal_throughput": {
            "attribution": "scaffold",
            "sigma": outcomes["scaffold"].sigma_low,
            "governing_stratum": "clears at report 250's realised induction",
        },
        "if_contact_limited_basal_throughput": {
            "attribution": "myosin",
            "sigma_range": (outcomes["myosin"].sigma_low, outcomes["myosin"].sigma_high),
            "governing_stratum": "fails (0 governing rows)",
        },
        "the_conservative_reading": "contact-limited (myosin), which is sub-bar",
        "why_conservative": THE_CONSERVATIVE_READING_IS_GROUNDED_AND_SUB_BAR,
    }


def biophysical_reduction_claim() -> Claim:
    """The claim this report carries: the residue is one unmeasured biophysical quantity."""
    return Claim(
        name="L6's priming-arm residue reduces to one unmeasured biophysical quantity",
        statement=(
            "Composing report 169's attribution branches with report 250's induction resolution, the "
            "whole durability of the L6 priming-arm line turns on a single dimensionless, unmeasured "
            "quantity: whether the trained metabolic capacity increase raises the basal, "
            "myosin-independent engulfment throughput (report 169's scaffold attribution, sigma = 1, "
            "clearing the governing MGMT-proficient stratum at the sub-day induction report 250 "
            "realises) or only the braked myosin ATPase (report 169's myosin attribution, sigma = "
            "0.16-0.25, meeting 0 governing rows). Report 169's conservative reading -- basal stage "
            "contact-limited, grounded in synaptic F-actin enrichment tracking contact rather than "
            "output (PMID 18332220) -- is sub-bar. The route stays PARTIAL; what changes is that the "
            "residue is now one biophysical quantity rather than a family of free parameters."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_attribution_by_saturation (report 169, PMID 18332220, 34740960); "
                "l6_opsonin_axis_transfer (report 165) required shared fractions; "
                "l6_induction_persistence_coupling (report 250) induction resolution"
            ),
            note=(
                "A reduction from the platform's own work; no new measurement, no new numeric bound, "
                "no clearance value. The governing residue is named, not resolved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that report 250's realised acute induction half-time is sub-day, so the governing "
                "requirement is 0.6144-0.8308 rather than the >1 values at slower induction"),
                ("that the scaffold attribution's sigma = 1 is exact (report 169), so a global "
                "capacity increase clears the three fast governing rows"),
                ("that report 169's myosin reading, grounded in a contact-tracking localisation "
                "measurement, remains the conservative call until basal throughput is characterised"),
            ),
        ),
        tags=("report-251", "L6", "lymphoma", "reduction", "negative-result"),
    )


def what_this_reduction_does_not_establish() -> tuple[str, ...]:
    """The limits of this reduction, stated before anything is claimed from it."""
    return (
        ("That L6 is closed. The unmet conjunct is binding_stratum_served, a clearance boolean this "
        "report does not set. L6 stays PARTIAL and the programme NOT DURABLE."),
        ("That the scaffold reading is correct. It needs the basal engulfment throughput to be "
        "capacity-limited; report 169's measurement (synaptic F-actin tracks contact, not output) "
        "reads the basal stage as contact-limited, which is the conservative call and is sub-bar. "
        "This report names the quantity; it does not measure or model it to a value."),
        ("That resolving it would close the route by itself. Clearing the governing stratum on the "
        "priming arm would still have to be wired as a DERIVED clearance value and would still face "
        "the barrier and the ClosureLedger's grading; this report wires nothing."),
        ("That the binding stratum is served. A MEASURED canine case (PMID 40702997) refutes the "
        "direct-penetration arm; this report concerns the immunophagocytic arm, which that case does "
        "not bind, and adds no clearance value to either arm."),
        ("That report 169's three attributions are exhaustive. report 169's limit 4 notes a mixed "
        "enhancement gives a sigma between the branches; this report prices the two end readings, not "
        "the continuum."),
        ("That the induction resolution is canine. Report 250's coupling and induction windows are "
        "grounded in ICD and trained-immunity kinetics but transferred, not canine."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_reduction() -> dict[str, object]:
    """The decision this report records: the residue is one biophysical quantity, conservatively sub-bar."""
    landing = the_realised_induction_lands_on_the_cleared_rows()
    quantity = the_single_unmeasured_quantity()
    # Confirm report 169's limit 1 is the named gap, read live.
    limit_1 = what_the_saturation_attribution_does_not_show()[0]
    return {
        "term_priced": "the whole priming-arm residue after report 250",
        "the_residue_is_one_biophysical_quantity": True,
        "the_quantity": quantity["quantity"],
        "named_by_report_169_limit_1": "THROUGHPUT" in limit_1 and "LOCALISATION" in limit_1,
        "scaffold_clears_the_governing_stratum_at_the_realised_induction": landing[
            "scaffold_clears_the_realised_induction"
        ],
        "myosin_clears_any_governing_row": landing["myosin_clears_any_governing_row"],
        "the_conservative_reading": quantity["the_conservative_reading"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "L6's governing residue is reduced from a family of free parameters to a single "
            "dimensionless, unmeasured biophysical quantity -- whether the trained capacity increase "
            "raises basal engulfment throughput or only the braked myosin ATPase -- with the scaffold "
            "reading clearing the governing stratum at report 250's realised induction and the "
            "conservative myosin reading failing it"
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no clearance value was set; report 169's "
            "conservative myosin reading remains the faithful call and the measured canine refutation "
            "of the direct arm stands"
        ),
    }
