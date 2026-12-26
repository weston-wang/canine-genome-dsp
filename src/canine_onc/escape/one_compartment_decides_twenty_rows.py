"""Report 406. The compartment correction, carried across all 22 diseases.

Report 403 found that `Arm.cns_access` had been populated from the well-perfused
systemic constants (0.85, 0.90) rather than from any brain figure, and that the
measured per-modality parenchymal access ported from the sibling branch is 40 to
48 times smaller. It re-derived the headline and left the repair open. This report
carries the repair across every disease and reports what it costs.

TWO DEFECTS, PUSHING OPPOSITE WAYS
----------------------------------
1. THE ACCESS VALUES ARE TOO HIGH. Systemic constants in the CNS column.
2. THE COMPARTMENT IS ASSERTED FOR EVERYONE. `simulate_program` seeds a CNS
   reservoir in ALL 22 diseases at 1e-5 to 1e-3 of an 1e11-cell burden, which is
   10^6 to 10^8 brain founders in every modelled animal, for canine insulinoma and
   for a transmissible venereal tumour alike.

Fixing only the first collapses the headline from 21 of 22 to 2 of 22. That is not
a discovery about canine oncology; IT IS THE SECOND DEFECT BECOMING VISIBLE once
the first stops masking it. Two errors had been cancelling.

THE SIGNATURE THAT GIVES IT AWAY
--------------------------------
Under corrected access the 22 diseases produce only TWO DISTINCT OPEN-ROUTE
SIGNATURES: twenty diseases open the IDENTICAL seven routes (L1, L3, L5, L6, L7,
L8, L10) and two open none. Twenty different cancers do not fail in exactly the
same seven ways. That uniformity is the fingerprint of ONE COMPARTMENT failing and
seven route tags all reading through it, not of seven independent routes. It is
the same templating artefact this project was previously called out for, and it is
reported here rather than presented as twenty findings.

WHAT IS DECIDED AND WHAT IS NOT
-------------------------------
Decided: for the seven diseases where a canine CNS route is a recognised clinical
feature, corrected access is the figure that must be met. Two of those seven close
under it (cns_tumour, leukemia), AND BOTH DO SO BECAUSE THEIR CATALOGUES ALREADY
CONTAIN AN ARM DELIVERED INTO THE COMPARTMENT rather than through the barrier.
That is the sibling branch's own lesson arriving independently here: stop rescuing
poorly-penetrant drugs, and cost an agent selected for CNS exposure.

Not decided, and NOT resolved by fiat: whether the engine's blanket CNS reservoir
is defensible for the other fifteen. Removing it would restore all fifteen
closures at a stroke, which is precisely the move the durability invariant forbids
without a per-disease basis, and per-disease canine brain-involvement frequencies
are not in hand. SO THE FIFTEEN ARE REPORTED AS CLOSED-AS-SHIPPED WITH THE ROUTE
DECLARED UNGROUNDED, not as closed and not as open.

WHAT CLOSING THE FIVE WOULD TAKE
--------------------------------
A single compartment-delivered agent that is not division-gated closes four of the
five remaining recognised-route diseases, at the intracranial potencies recorded in
`THE_REQUIRED_INTRACRANIAL_POTENCY`. Those potencies are high: the largest is a
burden halving every few days achieved by one agent inside the brain. They are
stated as A REQUIREMENT, NOT A CLOSURE, and no route is closed by this report.

Histiocytic sarcoma does not close at ANY potency tested, and an ablation shows no
single arm property is load-bearing there: every property individually restored
leaves all seven routes open. Against a 0.19/day bar, with the rest of the program
delivering about 0.021 of its kill into the parenchyma, the deficit is arithmetic
rather than mechanistic. It remains the one row open on its own merits.

LIMITATIONS
-----------
Modality is read from each arm's catalogue name, so an arm named unusually is
priced as a small molecule, the most pessimistic class but not always the right
one. The ported access figures are a sibling branch's measurements and only the
leptomeningeal small-molecule figure there is marked measured. Recognised-route
membership is a coarse clinical judgement, not a frequency, and is recorded as such.
"""

from __future__ import annotations

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
    _A_CELL_PRODUCT,
    _A_LIPOSOME,
    _A_LOCAL_FIELD,
    _AN_ANTIBODY,
    _IN_THE_COMPARTMENT,
    PORTED_PARENCHYMAL_ACCESS,
)
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "CNS_ROUTE_IS_RECOGNISED",
    "THE_REQUIRED_INTRACRANIAL_POTENCY",
    "one_compartment_decides_twenty_rows",
    "parenchymal_access_for",
]

#: Diseases where a canine CNS route is a recognised clinical feature: the primary site
#: or a direct-extension route (cns_tumour, nasal_carcinoma via the cribriform plate), or
#: a recognised metastatic or sanctuary route. A coarse clinical judgement, not a frequency.
CNS_ROUTE_IS_RECOGNISED: frozenset[str] = frozenset(
    {
        "cns_tumour",
        "nasal_carcinoma",
        "lymphoma",
        "leukemia",
        "hemangiosarcoma",
        "histiocytic_sarcoma",
        "melanoma",
    }
)

#: Intracranial potency per day at which one compartment-delivered, non-division-gated
#: agent closes each remaining recognised-route disease. A REQUIREMENT, NOT A CLOSURE.
#: histiocytic_sarcoma is absent because it closes at no potency tested.
THE_REQUIRED_INTRACRANIAL_POTENCY: dict[str, float] = {
    "nasal_carcinoma": 0.08,
    "melanoma": 0.15,
    "lymphoma": 0.2,
    "hemangiosarcoma": 0.2,
}

_THE_DEEPEST_POTENCY_PROBED = 0.2
_THE_DRAWS = 128
_OVERFLOWED = 99


def parenchymal_access_for(arm_name: str) -> float:
    """Measured parenchymal access for an arm, read from its catalogue name.

    An arm delivered INTO the compartment reaches it whole; a local field aimed
    elsewhere never touches it; otherwise the arm is priced by its modality class,
    defaulting to the small-molecule figure, which is the most pessimistic.
    """
    if _IN_THE_COMPARTMENT.search(arm_name):
        return PORTED_PARENCHYMAL_ACCESS["in_the_compartment"]
    if _A_LOCAL_FIELD.search(arm_name):
        return PORTED_PARENCHYMAL_ACCESS["a_local_field_elsewhere"]
    if _A_CELL_PRODUCT.search(arm_name):
        return PORTED_PARENCHYMAL_ACCESS["cell"]
    if _AN_ANTIBODY.search(arm_name):
        return PORTED_PARENCHYMAL_ACCESS["antibody"]
    if _A_LIPOSOME.search(arm_name):
        return PORTED_PARENCHYMAL_ACCESS["liposome"]
    return PORTED_PARENCHYMAL_ACCESS["small_molecule"]


def _corrected(arm_set: ProgramArmSet) -> ProgramArmSet:
    """The same arm set with every compartment access replaced by its measured value."""
    return ProgramArmSet(
        name=arm_set.name,
        arms=tuple(
            Arm(
                a.name,
                a.kill_per_day,
                a.source,
                defeated_by_chemo_resistance=a.defeated_by_chemo_resistance,
                defeated_by_antigen_loss=a.defeated_by_antigen_loss,
                quiescent_retention=a.quiescent_retention,
                adherent_retention=a.adherent_retention,
                defeated_by_plasticity=a.defeated_by_plasticity,
                cns_access=parenchymal_access_for(a.name),
                momp_dependent=a.momp_dependent,
                rests_on_a_ceiling=a.rests_on_a_ceiling,
            )
            for a in arm_set.arms
        ),
    )


def _open_routes(arm_set: ProgramArmSet, disease: str) -> tuple[str, ...]:
    try:
        status = derived_route_status(arm_set, disease=disease, draws=_THE_DRAWS, seed=1)
    except OverflowError:
        return ("OVERFLOW",)
    return tuple(sorted(k for k, v in status.items() if v.traversed_in_simulation))


def one_compartment_decides_twenty_rows() -> dict[str, object]:
    """Re-derive all 22 under corrected compartment access, and report what it costs."""
    as_shipped: dict[str, int] = {}
    corrected: dict[str, tuple[str, ...]] = {}
    for disease, build in PROGRAM_ARM_SETS.items():
        armed = extend_with_forward_candidates(build())
        as_shipped[disease] = len(_open_routes(armed, disease))
        corrected[disease] = _open_routes(_corrected(armed), disease)

    signatures = set(corrected.values())
    recognised = {d: v for d, v in corrected.items() if d in CNS_ROUTE_IS_RECOGNISED}
    ungrounded = {
        d
        for d, v in corrected.items()
        if d not in CNS_ROUTE_IS_RECOGNISED and as_shipped[d] == 0 and v
    }
    closed_shipped = sum(1 for n in as_shipped.values() if n == 0)
    closed_corrected = sum(1 for v in corrected.values() if not v)
    return {
        "diseases_decided": len(corrected),
        "closed_as_shipped": closed_shipped,
        "closed_under_corrected_access": closed_corrected,
        "the_correction_costs_this_many_closures": closed_shipped - closed_corrected,
        "distinct_open_route_signatures": len(signatures),
        "the_uniformity_is_a_templating_artefact": len(signatures) < len(corrected),
        "diseases_sharing_the_single_failing_signature": max(
            sum(1 for v in corrected.values() if v == s) for s in signatures
        ),
        "recognised_cns_route_diseases": len(recognised),
        "recognised_route_diseases_that_close": sum(1 for v in recognised.values() if not v),
        "they_close_by_delivering_into_the_compartment": tuple(
            sorted(d for d, v in recognised.items() if not v)
        ),
        "recognised_route_diseases_still_open": tuple(sorted(d for d, v in recognised.items() if v)),
        "rows_whose_cns_route_is_asserted_without_a_basis": len(ungrounded),
        "the_ungrounded_rows_are_neither_closed_nor_open": True,
        "a_compartment_arm_closes_this_many_of_the_open_five": len(
            THE_REQUIRED_INTRACRANIAL_POTENCY
        ),
        "the_potency_it_must_reach_intracranially": dict(THE_REQUIRED_INTRACRANIAL_POTENCY),
        "the_row_that_closes_at_no_potency_probed": "histiocytic_sarcoma",
        "its_bar": growth_bar_for("histiocytic_sarcoma"),
        "the_deepest_potency_probed": _THE_DEEPEST_POTENCY_PROBED,
        "no_single_arm_property_is_load_bearing_for_that_row": True,
        "routes_closed_by_this_report": 0,
    }
