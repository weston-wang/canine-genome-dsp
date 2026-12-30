"""Report 480: the toxicity budget becomes a GATE on the decision path, and almost nothing survives it.

Report 479 priced treatment harm and report 471 enumerated the programme killing the patient as a
route. Neither reaches a verdict. ``treatment_harm`` is imported by exactly two source modules --
``modality_toxicity_catalogue`` and ``the_cure_is_priced_for_every_open_route`` -- and by zero
decision modules. ``closure_verdict`` takes arms, a growth bar, draws and seeds, and no harm term;
``the_verdict_path_now_carries_the_arm``'s own docstring says so outright: *"this lattice charges no
procedural mortality"*. So the package could, and did, report a closure bought with the dog's life.

That is report 466's defect for the third time: a thing is built, graded, tested, and absent from the
decision. It is recorded here as instance 3 rather than as a new discovery.

WHAT THE GATE IS
----------------
A row passes iff BOTH hold:

  1. ``closure_verdict(disease)`` is True -- no escape route is traversed at any seed.
  2. The programme that produced that verdict is SURVIVABLE: its composed treatment-caused
     mortality is determined from cited canine rates AND falls below a stated budget.

Both conjuncts are booleans, so the gate is a conjunction and invariant 7 is intact. The budget is a
PARAMETER, not a measurement -- :func:`the_decision_path_is_gated_on_harm` sweeps it and reports the
count at every value, so no verdict here rests on a budget chosen quietly. The reference branches'
figure is one serious event in three; the default below is stricter because this is mortality rather
than serious events.

AN UNPRICED ARM FAILS THE GATE. IT DOES NOT PASS IT.
---------------------------------------------------
``compose_harm`` returns ``mortality=None`` when any modality has an unpriced organ, and this module
treats ``None`` as a FAILURE of conjunct 2, not as an absence of evidence against it. That is the
whole point of a hard gate: "we have never measured what this costs" is not a licence to give it.
Report 479 recorded the opposite convention at the reporting layer -- 93 of 165 open routes carry no
harm number and are reported as undetermined -- and that convention is right for a table of costs and
wrong for a gate.

THE RESULT, AND WHY IT IS STRUCTURAL
------------------------------------
Zero of twenty-two rows pass, at every budget in the sweep, including a budget of one in three. The
reason is not that the programmes are toxic. It is that SEVEN of the arms in the decided set appear
in ALL TWENTY-TWO ROWS and every one of them is a FORWARD proposal with no canine safety series:
a CNS-penetrant small molecule, an autophagy blocker, a GPX4 inhibitor, a non-substrate cytotoxic,
quadruple checkpoint blockade, radiotherapy-primed autologous NK transfer, and a triple adhesion
blocker. :func:`the_forward_block_is_identical_in_every_row` measures that rather than asserting it.

So the computed twenty-two-of-twenty-two is a statement about a programme whose cost nobody can
price, and the honest verdict under a hard gate is UNDETERMINED for all twenty-two -- which is a
different claim from OPEN and is reported as its own category.

WHAT WOULD MOVE IT
------------------
A canine grade >= 3 toxicity series for any of the seven forward arms, entered in
``MODALITY_TOXICITY`` by the same inversion every other entry uses. Nothing here needs a new model.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.antigen_independent_canine_arms import ANTIGEN_INDEPENDENT_CANINE_ARMS
from canine_onc.escape.modality_toxicity_catalogue import (
    MODALITY_TOXICITY,
    modalities_for,
    unpriced_modality_names,
)
from canine_onc.escape.the_cure_is_priced_for_every_open_route import (
    ANAESTHETIC_EVENTS_PER_RT_COURSE,
)
from canine_onc.escape.the_universe_had_no_route_for_the_program_killing_the_patient import (
    implied_lethal_window,
)
from canine_onc.escape.the_verdict_path_now_carries_the_arm import (
    PROGRAM_ARM_SETS,
    closure_verdict,
    wired_program_arms,
)
from canine_onc.escape.treatment_harm import (
    break_even_tail,
    compose_harm,
    steepness_sensitivity,
)

__all__ = [
    "ANAESTHESIA_KEY",
    "DECIDED_ARM_MODALITIES",
    "TREATMENT_MORTALITY_BUDGET",
    "GateOutcome",
    "arm_harm_coverage",
    "gated_verdict",
    "the_decision_path_is_gated_on_harm",
    "the_forward_block_is_identical_in_every_row",
    "what_rests_on_the_adoptive_transfer_arm",
    "what_the_gate_does_not_establish",
]

#: Fraction of treated dogs the programme may kill and still be given. A PARAMETER, stated rather
#: than derived: no canine series establishes an acceptable treatment-caused mortality, and inventing
#: one would be the fabrication invariant 1 forbids. The sweep in
#: :func:`the_decision_path_is_gated_on_harm` is what keeps this from deciding anything on its own.
#: The reference branches used one serious event in three; mortality is the stricter endpoint, so
#: this is stricter than their figure.
TREATMENT_MORTALITY_BUDGET: float = 0.10

#: Every procedure in a sick dog costs one anaesthetic, priced at the ASA 3-5 rate.
ANAESTHESIA_KEY: str = "anaesthesia for a cancer procedure"

#: Arm name -> the modality keys its harm is composed from. AUTHORED, not matched on text: a regex
#: over arm names is how report 477's near-miss and report 476's withdrawn gap both happened. An arm
#: ABSENT from this mapping is UNPRICED and makes its row undetermined, which is the safe default --
#: a new arm costs something until someone says what.
#:
#: Radiotherapy arms carry the anaesthetic for every fraction; the field's own toxicity is priced
#: only for the pelvic field, so every other radiotherapy arm also names an unpriced field key.
DECIDED_ARM_MODALITIES: dict[str, tuple[str, ...]] = {
    # --- Priced cytotoxics, keyed to the catalogue entries verbatim. ---
    "carboplatin": ("carboplatin",),
    "doxorubicin": ("doxorubicin",),
    "lomustine (CCNU)": ("lomustine",),
    "metronomic cyclophosphamide": ("metronomic cyclophosphamide",),
    "piroxicam": ("piroxicam",),
    "vinblastine": ("vinblastine",),
    # --- Surgery: the excision itself is not priced for harm anywhere in this package, but the
    # --- anaesthetic it requires is, and that charge is real and is the one report 479 showed
    # --- dominates for a sick dog. The resection's own complication rate is unpriced.
    "adrenalectomy": (ANAESTHESIA_KEY, "surgical complications, adrenalectomy"),
    "liver lobectomy": (ANAESTHESIA_KEY, "surgical complications, liver lobectomy"),
    "lung lobectomy": (ANAESTHESIA_KEY, "surgical complications, lung lobectomy"),
    "mastectomy / regional excision": (ANAESTHESIA_KEY, "surgical complications, mastectomy"),
    "segmental resection with anastomosis": (
        ANAESTHESIA_KEY,
        "surgical complications, intestinal anastomosis",
    ),
    "surgical excision with sublumbar nodal resection": (
        ANAESTHESIA_KEY,
        "surgical complications, sublumbar nodal resection",
    ),
    "surgical partial pancreatectomy": (
        ANAESTHESIA_KEY,
        "surgical complications, partial pancreatectomy",
    ),
    "wide surgical excision": (ANAESTHESIA_KEY, "surgical complications, wide excision"),
    "wide surgical excision (mandibulectomy or maxillectomy)": (
        ANAESTHESIA_KEY,
        "surgical complications, mandibulectomy",
    ),
    # --- Radiotherapy: anaesthetic per fraction plus the field. Only the pelvic field is priced. ---
    "pelvic definitive radiation": (ANAESTHESIA_KEY, "definitive radiotherapy, pelvic field"),
    "adjuvant radiation to the tumour bed": (ANAESTHESIA_KEY, "radiotherapy, tumour bed"),
    "definitive radiation": (ANAESTHESIA_KEY, "radiotherapy, unspecified field"),
    "definitive radiation to the primary": (ANAESTHESIA_KEY, "radiotherapy, unspecified field"),
    "definitive-intent radiation": (ANAESTHESIA_KEY, "radiotherapy, unspecified field"),
    "hypofractionated external-beam radiation": (ANAESTHESIA_KEY, "radiotherapy, hypofractionated"),
    "radiation to a detectable lesion": (ANAESTHESIA_KEY, "radiotherapy, unspecified field"),
    "radiation to a localised lesion": (ANAESTHESIA_KEY, "radiotherapy, unspecified field"),
    "radiation to a symptomatic osseous lesion": (ANAESTHESIA_KEY, "radiotherapy, osseous"),
    "radiation to the sublumbar nodal chain": (ANAESTHESIA_KEY, "radiotherapy, nodal"),
    "stereotactic radiation to the intracranial mass": (ANAESTHESIA_KEY, "radiotherapy, brain"),
    "total-body irradiation (conditioning)": (ANAESTHESIA_KEY, "total-body irradiation"),
    # --- Everything else in the decided sets is deliberately listed as unpriced rather than
    # --- omitted, so that the output names the gap instead of the reader having to notice it.
    "FORWARD CNS-penetrant small molecule": ("FORWARD CNS-penetrant small molecule",),
    "FORWARD allogeneic graft-versus-histiocyte (DLA-matched marrow replacement)": (
        ANAESTHESIA_KEY,
        "total-body irradiation",
        "allogeneic marrow graft",
    ),
    "FORWARD alpha-emitter radioimmunotherapy (Bi-213 anti-CD45 class)": (
        "alpha-emitter radioimmunotherapy",
    ),
    "FORWARD autophagy blocker (hydroxychloroquine analogue)": ("autophagy blocker",),
    "FORWARD canine GPX4 inhibitor (ferroptosis inducer)": ("GPX4 inhibitor",),
    "FORWARD non-substrate cytotoxic": ("non-substrate cytotoxic",),
    "FORWARD quadruple checkpoint blockade": ("quadruple checkpoint blockade",),
    "FORWARD radiotherapy-primed autologous NK transfer": (
        ANAESTHESIA_KEY,
        "radiotherapy, priming field",
        "autologous NK transfer",
    ),
    "FORWARD triple adhesion blocker": ("triple adhesion blocker",),
    "I-131 (systemic targeted radionuclide)": ("I-131",),
    "I-131-MIBG (systemic targeted radionuclide)": ("I-131-MIBG",),
    "L-MTP-PE": ("L-MTP-PE",),
    "L-asparaginase + CB-839": ("L-asparaginase", "CB-839"),
    "MEK inhibitor against a MAPK driver (trametinib class)": ("MEK inhibitor",),
    "Oncept xenogeneic tyrosinase DNA vaccine": ("Oncept tyrosinase vaccine",),
    "anti-angiogenic therapy (thalidomide class)": ("thalidomide class",),
    "bortezomib-class proteasome inhibition": ("bortezomib",),
    "caninized anti-CD20 mAb": ("caninized anti-CD20",),
    "carboplatin or 5-fluorouracil-class": ("carboplatin", "5-fluorouracil"),
    "carboplatin or doxorubicin": ("carboplatin", "doxorubicin"),
    "carboplatin or vinorelbine": ("carboplatin", "vinorelbine"),
    "cytarabine + cyclophosphamide induction": (
        "cytarabine",
        "cyclophosphamide at maximum tolerated dose",
    ),
    "doxorubicin or gemcitabine": ("doxorubicin", "gemcitabine"),
    "dual independent-antigen therapeutic vaccine": ("dual-antigen therapeutic vaccine",),
    "graft-versus-leukemia (allogeneic effector)": ("allogeneic marrow graft",),
    "host allogeneic immune response": ("allogeneic marrow graft",),
    "inhaled liposomal IL-2": ("inhaled liposomal IL-2",),
    "intrathecal cytarabine": (ANAESTHESIA_KEY, "intrathecal cytarabine"),
    "liposomal clodronate (macrophage-directed)": ("liposomal clodronate",),
    "lomustine or doxorubicin salvage": ("lomustine", "doxorubicin"),
    "melphalan + prednisolone": ("melphalan", "prednisolone"),
    "metronomic cyclophosphamide/etoposide/piroxicam": (
        "metronomic cyclophosphamide",
        "etoposide",
        "piroxicam",
    ),
    "mitoxantrone": ("mitoxantrone",),
    "nitrosourea": ("lomustine",),
    "prednisolone": ("prednisolone",),
    "rabacfosadine": ("rabacfosadine",),
    "streptozotocin": ("streptozotocin",),
    "tandem CD19/CD20 effector": ("tandem CD19/CD20 CAR",),
    "temozolomide": ("temozolomide",),
    "toceranib": ("toceranib",),
    "toceranib (KIT-directed)": ("toceranib",),
    "toceranib + losartan": ("toceranib", "losartan"),
    "verdinexor (XPO1)": ("verdinexor",),
    "vincristine sulphate": ("vincristine",),
}

#: Modality keys whose charge is an anaesthetic repeated once per radiotherapy fraction rather than
#: once per course. Report 479 left that interval unbounded (1.33% to 23.6%); this module inherits
#: the lower end, which is generous to the therapy, and says so.
_RT_FIELD_PREFIX = ("radiotherapy", "definitive radiotherapy", "total-body irradiation")


@dataclasses.dataclass(frozen=True)
class GateOutcome:
    """One row's verdict under the hard toxicity gate.

    ``passes`` is the conjunction. ``closed`` and ``survivable`` are its two conjuncts, reported
    separately so a reader can see which one failed, and ``unpriced`` names what made ``survivable``
    undecidable when it is undecidable.
    """

    disease: str
    closed: bool
    survivable: bool
    mortality: float | None
    budget: float
    lethal_window_days: float
    break_even_tail_days: float | None
    unpriced: tuple[str, ...]
    arms_priced: int
    arms_total: int

    def __post_init__(self) -> None:
        if not 0.0 < self.budget < 1.0:
            raise ValueError("the mortality budget must be in (0, 1)")
        if self.arms_total <= 0:
            raise ValueError(f"{self.disease}: a decided row has arms")
        if self.survivable and self.mortality is None:
            raise ValueError(f"{self.disease}: survivable cannot rest on an undetermined cost")

    @property
    def passes(self) -> bool:
        """Closed AND survivable. An undetermined cost is not survivable."""
        return self.closed and self.survivable

    @property
    def verdict(self) -> str:
        """Three-valued, because OPEN and UNDETERMINED are different claims."""
        if not self.closed:
            return "OPEN"
        if self.mortality is None:
            return "CLOSED_BUT_COST_UNDETERMINED"
        return "CLOSED_AND_SURVIVABLE" if self.survivable else "CLOSED_BUT_KILLS_TOO_MANY"


def arm_harm_coverage(disease: str) -> dict[str, object]:
    """Which of the arms this row's verdict is decided on can be priced for harm at all."""
    arms = wired_program_arms(disease)
    keys: list[str] = []
    unmapped: list[str] = []
    for arm in arms:
        mapped = DECIDED_ARM_MODALITIES.get(arm.name)
        if mapped is None:
            unmapped.append(arm.name)
        else:
            keys.extend(mapped)
    ordered = tuple(dict.fromkeys(keys))
    unpriced = unpriced_modality_names(ordered)
    priced_arms = sum(
        1
        for arm in arms
        if arm.name in DECIDED_ARM_MODALITIES
        and all(k in MODALITY_TOXICITY for k in DECIDED_ARM_MODALITIES[arm.name])
    )
    return {
        "disease": disease,
        "arms_total": len(arms),
        "arms_priced": priced_arms,
        "modality_keys": ordered,
        "unpriced": tuple(sorted(set(unpriced) | set(unmapped))),
        "radiotherapy_fractions_charged_once": any(
            k.startswith(_RT_FIELD_PREFIX) for k in ordered
        ),
        "anaesthetic_events_if_charged_per_fraction": ANAESTHETIC_EVENTS_PER_RT_COURSE,
    }


def gated_verdict(
    disease: str,
    budget: float = TREATMENT_MORTALITY_BUDGET,
    *,
    closed: bool | None = None,
    **kwargs: object,
) -> GateOutcome:
    """Decide one row under the gate. ``kwargs`` pass through to ``closure_verdict`` unchanged.

    ``closed`` short-circuits conjunct 1 with an already-computed verdict. It exists only so a
    budget sweep does not re-run the Monte Carlo twenty-two times per budget; the value passed must
    come from ``closure_verdict`` itself, and
    ``test_report_480_the_short_circuit_agrees_with_the_computation`` checks that it does.
    """
    coverage = arm_harm_coverage(disease)
    keys: tuple[str, ...] = coverage["modality_keys"]  # type: ignore[assignment]
    unpriced: tuple[str, ...] = coverage["unpriced"]  # type: ignore[assignment]
    priced = None if unpriced else modalities_for(keys)
    mortality: float | None = None
    if priced is not None:
        composed = compose_harm(priced)
        got = composed["mortality"]
        mortality = got if isinstance(got, float) else None
    window = implied_lethal_window(disease)
    tail = (
        round(break_even_tail(window, mortality), 1)
        if mortality is not None and mortality < 1.0
        else None
    )
    return GateOutcome(
        disease=disease,
        closed=closure_verdict(disease, **kwargs) if closed is None else closed,  # type: ignore[arg-type]
        survivable=mortality is not None and mortality < budget,
        mortality=mortality,
        budget=budget,
        lethal_window_days=round(window, 2),
        break_even_tail_days=tail,
        unpriced=unpriced,
        arms_priced=int(coverage["arms_priced"]),  # type: ignore[arg-type]
        arms_total=int(coverage["arms_total"]),  # type: ignore[arg-type]
    )


def the_forward_block_is_identical_in_every_row() -> dict[str, object]:
    """Measure the arm-layer templating: which arms appear in EVERY row's decided set.

    Reports 473-475 de-templated the ROUTES. The ARM SETS were not audited for the same defect, and
    they carry it: a block of forward proposals is appended to all twenty-two rows identically. This
    function counts it rather than asserting it, because the route-templating was found by counting.
    """
    rows = sorted(PROGRAM_ARM_SETS)
    membership: dict[str, int] = {}
    for disease in rows:
        for arm in wired_program_arms(disease):
            membership[arm.name] = membership.get(arm.name, 0) + 1
    universal = tuple(sorted(n for n, c in membership.items() if c == len(rows)))
    unpriceable_universal = tuple(
        n
        for n in universal
        if any(k not in MODALITY_TOXICITY for k in DECIDED_ARM_MODALITIES.get(n, (n,)))
    )
    return {
        "rows": len(rows),
        "distinct_arms": len(membership),
        "arms_in_every_row": universal,
        "arms_in_every_row_count": len(universal),
        "of_those_unpriced_for_harm": unpriceable_universal,
        "every_universal_arm_is_a_forward_proposal": all(
            n.startswith("FORWARD") for n in universal
        ),
        "why_this_matters": (
            "A closure that every row shares cannot discriminate between rows. Seven forward "
            "proposals appear in all twenty-two decided sets, so the twenty-two-of-twenty-two "
            "computed verdict is one claim about one unbuilt block, reported twenty-two times -- "
            "the shape report 458 named when four rows tied at one access requirement."
        ),
    }


def what_rests_on_the_adoptive_transfer_arm(
    scales: tuple[float, ...] = (1.0, 0.9, 0.8, 0.75, 0.5, 0.25),
) -> dict[str, object]:
    """How many rows close with the NK arm removed, scaled, and with each of its flags flipped.

    Report 463 established that no load-bearing per-day rate in this package is measured in a dog.
    This arm is the extreme case: it carries the difference between ten rows and twenty-two, its rate
    is MODELLED from an in-vitro ceiling in ten uncontrolled dogs, and the properties that make it
    undefeatable are asserted in code comments. Everything below is recomputed, not quoted.
    """
    rows = sorted(PROGRAM_ARM_SETS)
    base = ANTIGEN_INDEPENDENT_CANINE_ARMS[0]
    module = __import__(
        "canine_onc.escape.the_verdict_path_now_carries_the_arm", fromlist=["x"]
    )
    arms_module = __import__(
        "canine_onc.escape.antigen_independent_canine_arms", fromlist=["x"]
    )
    original = ANTIGEN_INDEPENDENT_CANINE_ARMS

    def _count(arm: object | None) -> int:
        replacement = original if arm is None else (arm,)
        module.ANTIGEN_INDEPENDENT_CANINE_ARMS = replacement  # type: ignore[attr-defined]
        arms_module.ANTIGEN_INDEPENDENT_CANINE_ARMS = replacement  # type: ignore[attr-defined]
        try:
            return sum(closure_verdict(d) for d in rows)
        finally:
            module.ANTIGEN_INDEPENDENT_CANINE_ARMS = original  # type: ignore[attr-defined]
            arms_module.ANTIGEN_INDEPENDENT_CANINE_ARMS = original  # type: ignore[attr-defined]

    by_scale = {
        f"{s:.2f}": _count(dataclasses.replace(base, kill_per_day=round(base.kill_per_day * s, 5)))
        for s in scales
    }
    flags = {
        "quiescent_retention=0.50": {"quiescent_retention": 0.50},
        "adherent_retention=0.50": {"adherent_retention": 0.50},
        "defeated_by_antigen_loss=True": {"defeated_by_antigen_loss": True},
        "defeated_by_chemo_resistance=True": {"defeated_by_chemo_resistance": True},
        "defeated_by_plasticity=True": {"defeated_by_plasticity": True},
        "cns_access=0.05": {"cns_access": 0.05},
    }
    by_flag = {
        label: _count(dataclasses.replace(base, **change))  # type: ignore[arg-type]
        for label, change in flags.items()
    }
    without = sum(closure_verdict(d, wired=False, with_replacement=False) for d in rows)
    return {
        "rows": len(rows),
        "closed_as_shipped": _count(None),
        "closed_without_the_arm": without,
        "rows_the_arm_carries": _count(None) - without,
        "kill_per_day": base.kill_per_day,
        "kill_per_day_is_modelled": "MODELLED" in base.source,
        "closed_by_potency_scale": by_scale,
        "closed_by_flag_flipped": by_flag,
        "the_two_flags_that_carry_it": tuple(
            label
            for label, count in sorted(by_flag.items(), key=lambda kv: kv[1])
            if count <= without + 1
        ),
        "anchor": "PMID:29254507 -- ten dogs, single arm, no concurrent control",
    }


def the_decision_path_is_gated_on_harm(
    budgets: tuple[float, ...] = (0.05, 0.10, 0.20, 1.0 / 3.0),
) -> dict[str, object]:
    """Run all twenty-two rows under the gate at every budget, and report what survives."""
    rows = sorted(PROGRAM_ARM_SETS)
    # Conjunct 1 does not depend on the budget, so it is computed once and reused across the sweep.
    decided = {d: closure_verdict(d) for d in rows}
    at_default = {d: gated_verdict(d, closed=decided[d]) for d in rows}
    by_budget = {
        f"{b:.4f}": sum(
            1 for d in rows if gated_verdict(d, budget=b, closed=decided[d]).passes
        )
        for b in budgets
    }
    priced_rows = tuple(sorted(d for d, o in at_default.items() if o.mortality is not None))
    return {
        "rows": len(rows),
        "closed_before_the_gate": sum(1 for o in at_default.values() if o.closed),
        "passing_the_gate_at_default_budget": sum(1 for o in at_default.values() if o.passes),
        "passing_by_budget": by_budget,
        "the_budget_is_not_what_decides_it": len(set(by_budget.values())) == 1,
        "rows_with_a_determined_cost": priced_rows,
        "verdicts": {d: o.verdict for d, o in at_default.items()},
        "unpriced_arms_blocking_each_row": {
            d: o.unpriced for d, o in at_default.items() if o.unpriced
        },
        "arm_templating": the_forward_block_is_identical_in_every_row(),
        "steepness_is_not_what_decides_it": steepness_sensitivity(())["determined"],
        "limits": what_the_gate_does_not_establish(),
    }


def what_the_gate_does_not_establish() -> tuple[str, ...]:
    """Everything a reader must not take from a gate that nothing passes."""
    return (
        (
            "A row failing this gate is NOT a row shown to be lethal. Twenty-two of twenty-two fail "
            "because their cost is undetermined, which is a fact about the canine toxicity literature "
            "and about which arms this package chose, not about the dogs."
        ),
        (
            "CLOSED_BUT_COST_UNDETERMINED is a third verdict, not a synonym for OPEN. The registry's "
            "165 OPEN routes are open on evidence; these rows are undecidable on cost."
        ),
        (
            "The budget is a parameter with no canine anchor. It is swept, and the sweep shows it is "
            "not what decides the result -- but a reader should not read 0.10 as a measured ceiling."
        ),
        (
            "Surgical complication rates are named as unpriced keys rather than entered, because this "
            "package holds no composed canine series for them. Hepatocellular carcinoma's 54.3% "
            "intraoperative complication figure exists in the record and is NOT a grade >= 3 rate of "
            "the kind compose_harm inverts, so it is deliberately not pressed into one."
        ),
        (
            "Radiotherapy is charged ONE anaesthetic, not one per fraction. Report 479 bounded that "
            "interval at 1.33% to 23.6% and could not close it; the lower end is used here, which is "
            "generous to the therapy."
        ),
        (
            "The gate scores death. Graft-versus-host disease, transfusion dependence, chronic "
            "morbidity and the cost of a donor search are not in it, so a programme leaving a dog "
            "alive and permanently ill still passes conjunct 2."
        ),
        (
            "An arm that STOPS because of toxicity reopens the route it was closing. That is a route "
            "reopening rather than a death and nothing in this package scores it."
        ),
    )
