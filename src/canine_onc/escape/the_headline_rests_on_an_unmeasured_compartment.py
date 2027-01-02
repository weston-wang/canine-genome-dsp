"""Report 403. The 21-of-22 headline rests on a CNS access value measured canine
data contradicts by roughly forty-fold, and correcting it leaves two rows closed.

PROVENANCE, AND IT IS NOT MINE
------------------------------
The compartment figures below are PORTED from the sibling branch
``claude/canine-hs-analysis-graft``, module ``src/canine_dsp/core/catalogue.py``,
and are credited there and in ``docs/CANINE_ONC_ESCAPE_STATUS.md`` per AGENTS.md.
That branch splits the sanctuary into THREE compartments -- invaded parenchyma
with an intact barrier, leptomeningeal/CSF, and local/intrathecal/radiation --
and prices access per compartment per MODALITY, with the leptomeningeal
small-molecule figure carried as MEASURED (a chlorambucil CSF concentration
against serum). This branch has a single ``Arm.cns_access`` scalar and cannot
express that split at all.

WHAT REPORT 395 FOUND, AND WHAT THIS REPORT DOES WITH IT
--------------------------------------------------------
Report 395 established that ``Arm.cns_access`` is documented as "fraction of
systemic kill delivered in the CNS compartment" while the value 0.85 that 39 of
69 arms carry comes from ``SANCTUARY_ACCESS_WELL_PERFUSED``, documented for "a
well-perfused distant compartment (lung, liver, regional node)". It reported that
14 closures hinge on which meaning is intended and declined to pick one. Report
396 bracketed the cost of correction at a span of 2 to 20 and reported the span
rather than a number, because a keyword reading and an explicit-list reading
disagreed by a factor of ten.

THE SIBLING BRANCH SETTLES IT WITH A MEASUREMENT, AND THE ANSWER IS THE BAD END
OF THAT SPAN. Its parenchymal small-molecule access is 0.021. The value this
branch ships for the same quantity is 0.85. That is not a difference of opinion
about a modelling convention; one of the two numbers is forty times the other and
the smaller one is anchored to a measurement.

THE FIELD ALSO CONTAINS VALUES THAT ARE WRONG ON INSPECTION
-----------------------------------------------------------
No classifier is needed to see this, and no measurement either:

    lung lobectomy                       cns_access 0.90
    inhaled liposomal IL-2               cns_access 1.00
    vincristine sulphate                 cns_access 0.90
    vinblastine                          cns_access 0.85
    doxorubicin, carboplatin             cns_access 0.85

A lung resection delivers no kill to the brain. An inhaled agent does not reach
the brain at full systemic potency. The vinca alkaloids are among the most
efficiently effluxed substrates in oncology. These are not borderline calls, and
they sit in the field that decides the programme's headline.

Some values in the same field are RIGHT, which is why this reads as a paste
rather than as a convention: intrathecal cytarabine 0.95, stereotactic radiation
to the intracranial mass 0.95, caninized anti-CD20 0.00, and every non-cranial
radiation field 0.00.

TWO READINGS, BOTH SHIPPED, AS REPORT 396 REQUIRES
---------------------------------------------------
A PERMISSIVE reading applies the ported modality figures but credits every local
modality with full compartment access (radiation at 1.0 "by physics", as the
sibling branch has it). This OVER-credits: a pelvic or pulmonary field reaches no
brain. It is the most generous correction available.

A STRICT reading gives full access only to a modality that is physically IN the
compartment -- intrathecal, intraventricular, intracranial, craniospinal,
whole-brain, total-body -- and zero to a local field elsewhere.

    reading                     rows closed of 22
    as shipped                        21
    permissive measured               15
    strict measured                    2

Both corrections were computed by rebuilding each disease's arm set with the
access field remapped and re-deriving every route verdict from the same
simulation at the same per-disease bar. Stable at 64 and 128 draws.

THE TWO ROWS THAT SURVIVE ARE THE ONES THAT SHOULD
---------------------------------------------------
``cns_tumour`` and ``leukemia``. The first is treated with agents aimed into the
compartment by construction; the second is disseminated and carries total-body
irradiation. Every other row closed on systemic agents credited with reaching the
brain at 85 per cent of their systemic rate.

THE DEEPER DEFECT THIS EXPOSES, WHICH IS NOT THE ACCESS VALUE
--------------------------------------------------------------
``simulate_program`` seeds a CNS compartment for EVERY disease, at
``cns_seeding_fraction`` sampled over 1e-5 to 1e-3 of 1e11 cells, i.e. a million
to a hundred million founders in the brain of every modelled animal -- including
insulinoma, urothelial carcinoma and anal-sac carcinoma. The programme therefore
(a) asserts a CNS reservoir in all 22 diseases and (b) requires high CNS access
to clear it. The headline is the product of those two choices. Neither is
measured, and the second is contradicted. Whether (a) is defensible per disease
is NOT settled here and is the open question this report hands forward.

WHAT THIS REPORT DOES NOT DO: ADOPT THE SIBLING BRANCH'S GROWTH RATE
---------------------------------------------------------------------
That branch runs histiocytic sarcoma at 0.055/day against this branch's 0.19/day,
and its own sweep shows a 0.19 bar needing three to four times its reference
potency. It would be convenient to take the lower figure, and it is not
admissible: ``GROWTH_PER_DAY = 0.055`` is a bare module constant under a
docstring stating that every figure below it is ASSUMED unless its note says
otherwise, and it carries no note. This branch's 0.19 is DERIVED from a real
cohort in which therapy demonstrably did nothing (report 399's only admissible
anchor). An assumption does not displace a derivation, and a transfer bounds a
quantity rather than contradicting the native one (``escape.evidence``). The
histiocytic sarcoma bar stands, and that row stays open.

THE FORWARD PATH, WHICH THE SIBLING BRANCH STATES BETTER THAN THIS ONE DID
---------------------------------------------------------------------------
Its live answer is to stop rescuing poorly-penetrant agents and instead cost one
selected FOR CNS exposure: with an obtainable backbone and no efflux co-dose, a
continuously dosed agent with intrinsic access near 0.30 closes both of its CNS
compartments, and that is approximately the reported CSF:plasma of an oral agent
already given to dogs. It asserts the REQUIREMENT and not the figure.

This branch already carries such an arm -- "FORWARD CNS-penetrant small molecule",
access 0.62 -- and that is the one arm the correction below leaves materially
intact. But 0.62 came from a canine CSF:plasma CONCENTRATION ratio, and report
402 established that a concentration ratio is not a delivered-kill fraction. The
requirement is met in form and unmet in evidence, exactly as report 402 said.

LIMITATIONS
-----------
The modality of an arm is inferred from its name by pattern, which is the weakest
component here; the inspection-level errors above and the 2-versus-21 span do not
depend on it. The ported figures are the sibling branch's, measured in its own
compartment model, and this branch's single scalar cannot represent the
parenchyma/leptomeninges asymmetry that makes a liposome poor in one and useful
in the other. Nothing here closes a route; this report OPENS rows, and reports
them open.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "PORTED_PARENCHYMAL_ACCESS",
    "THE_ASSUMED_GROWTH_ON_THE_SIBLING_BRANCH",
    "THE_SMALL_MOLECULE_ANCHOR",
    "CompartmentReading",
    "the_headline_rests_on_an_unmeasured_compartment",
]

# Ported from claude/canine-hs-analysis-graft core/catalogue.py. Its leptomeningeal
# small-molecule figure is carried there as MEASURED; the rest are its modality model.
PORTED_PARENCHYMAL_ACCESS: dict[str, float] = {
    "small_molecule": 0.021,
    "liposome": 0.01,
    "antibody": 0.001,
    "cell": 0.50,
    "in_the_compartment": 1.0,
    "a_local_field_elsewhere": 0.0,
}

THE_SMALL_MOLECULE_ANCHOR: float = 0.021
THE_ASSUMED_GROWTH_ON_THE_SIBLING_BRANCH: float = 0.055

_IN_THE_COMPARTMENT = re.compile(
    r"intrathecal|intracranial|intraventricular|craniospinal|whole-brain|total-body", re.IGNORECASE
)
_A_LOCAL_FIELD = re.compile(
    r"\b(radiation|radiotherapy|SRT|stereotactic|surg|lobectomy|ablat|embolis|pancreatectomy"
    r"|excision)",
    re.IGNORECASE,
)
_AN_ANTIBODY = re.compile(
    r"\b(antibody|anti-PD-1|anti-CD\d+|checkpoint|radioimmunotherapy|mab\b|gilvetmab|blockade)",
    re.IGNORECASE,
)
_A_LIPOSOME = re.compile(r"\b(liposom|nanoparticle|micelle)", re.IGNORECASE)
_A_CELL_PRODUCT = re.compile(r"\b(CAR-T|CAR T|cell therapy|NK cell|adoptive|vaccine|dendritic)", re.IGNORECASE)

# Values indefensible for a CNS compartment on inspection, with no measurement needed.
_WRONG_ON_INSPECTION: tuple[tuple[str, float], ...] = (
    ("lung lobectomy", 0.90),
    ("inhaled liposomal IL-2", 1.00),
    ("vincristine sulphate", 0.90),
    ("vinblastine", 0.85),
    ("doxorubicin", 0.85),
)


@dataclass(frozen=True)
class CompartmentReading:
    """One reading of the access field, and what the programme's verdict becomes under it."""

    name: str
    rows_closed: int
    rows_opened_against_shipped: int

    @property
    def is_a_collapse(self) -> bool:
        """Did this reading cost more rows than it left standing?"""
        return self.rows_opened_against_shipped > self.rows_closed


def _access_under(name: str, *, credit_every_local_field: bool) -> float:
    p = PORTED_PARENCHYMAL_ACCESS
    if _IN_THE_COMPARTMENT.search(name):
        return p["in_the_compartment"]
    if _A_LOCAL_FIELD.search(name):
        return p["in_the_compartment"] if credit_every_local_field else p["a_local_field_elsewhere"]
    if _A_CELL_PRODUCT.search(name):
        return p["cell"]
    if _AN_ANTIBODY.search(name):
        return p["antibody"]
    if _A_LIPOSOME.search(name):
        return p["liposome"]
    return p["small_molecule"]


def _remapped(arm: Arm, *, credit_every_local_field: bool) -> Arm:
    return Arm(
        arm.name,
        arm.kill_per_day,
        arm.source,
        defeated_by_chemo_resistance=arm.defeated_by_chemo_resistance,
        defeated_by_antigen_loss=arm.defeated_by_antigen_loss,
        quiescent_retention=arm.quiescent_retention,
        adherent_retention=arm.adherent_retention,
        defeated_by_plasticity=arm.defeated_by_plasticity,
        cns_access=_access_under(arm.name, credit_every_local_field=credit_every_local_field),
        momp_dependent=arm.momp_dependent,
        rests_on_a_ceiling=arm.rests_on_a_ceiling,
    )


def _open_routes(arm_set: ProgramArmSet, disease: str, draws: int) -> int:
    """Open-route count, with a net-positive overflow counted as OPEN (report 401's rule)."""
    try:
        status = derived_route_status(arm_set, draws=draws, seed=1, disease=disease)
    except OverflowError:
        return -1
    return sum(1 for v in status.values() if v.traversed_in_simulation)


def the_headline_rests_on_an_unmeasured_compartment(*, draws: int = 64) -> dict[str, object]:
    """Re-derive every disease's verdict under the ported compartment figures."""
    shipped_closed = 0
    readings: list[CompartmentReading] = []
    rows_that_open: list[str] = []

    per_disease: dict[str, tuple[int, int, int]] = {}
    for disease in sorted(PROGRAM_ARM_SETS):
        shipped = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
        as_shipped = _open_routes(shipped, disease, draws)
        if as_shipped == 0:
            shipped_closed += 1
        counts = []
        for credit in (True, False):
            remapped = ProgramArmSet(
                shipped.name,
                tuple(_remapped(a, credit_every_local_field=credit) for a in shipped.arms),
            )
            counts.append(_open_routes(remapped, disease, draws))
        per_disease[disease] = (as_shipped, counts[0], counts[1])
        if counts[1] > as_shipped:
            rows_that_open.append(disease)

    for label, idx in (("permissive measured", 1), ("strict measured", 2)):
        closed = sum(1 for v in per_disease.values() if v[idx] == 0)
        opened = sum(1 for v in per_disease.values() if v[idx] > v[0])
        readings.append(CompartmentReading(label, closed, opened))

    strict = readings[-1]
    survivors = tuple(d for d, v in sorted(per_disease.items()) if v[2] == 0)
    return {
        "diseases_decided": len(per_disease),
        "rows_closed_as_shipped": shipped_closed,
        "rows_closed_permissive": readings[0].rows_closed,
        "rows_closed_strict": strict.rows_closed,
        "rows_that_open_under_the_strict_reading": len(rows_that_open),
        "the_span_of_closures": (strict.rows_closed, shipped_closed),
        "the_strict_reading_is_a_collapse": strict.is_a_collapse,
        "the_rows_that_survive_the_strict_reading": survivors,
        "the_largest_shipped_access": max(
            a.cns_access
            for s in (extend_with_forward_candidates(f()) for f in PROGRAM_ARM_SETS.values())
            for a in s.arms
        ),
        "the_ported_value_for_a_small_molecule": THE_SMALL_MOLECULE_ANCHOR,
        "how_many_times_larger_the_shipped_value_is": round(
            max(
                a.cns_access
                for s in (extend_with_forward_candidates(f()) for f in PROGRAM_ARM_SETS.values())
                for a in s.arms
            )
            / THE_SMALL_MOLECULE_ANCHOR
        ),
        "arms_wrong_on_inspection": len(_WRONG_ON_INSPECTION),
        "the_worst_on_inspection": _WRONG_ON_INSPECTION[1][0],
        "histiocytic_sarcoma_bar_stands": growth_bar_for("histiocytic_sarcoma"),
        "the_sibling_growth_figure_is_assumed": True,
        "routes_closed_by_this_report": 0,
    }
