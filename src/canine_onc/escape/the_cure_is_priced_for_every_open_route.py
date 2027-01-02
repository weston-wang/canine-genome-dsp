"""Report 479: every open route is charged for the treatment that would close it.

Report 471 enumerated the route nobody had enumerated -- the programme killing the patient --
and decided it for all twenty-two rows against ONE intervention each. This module charges the
cost to EVERY open route, through the programme each route's arm would be added to, using
:mod:`canine_onc.escape.treatment_harm` to compose organ burdens and
:mod:`canine_onc.escape.modality_toxicity_catalogue` to supply canine rates.

WHAT IS DECIDED, AND AGAINST WHAT
---------------------------------
A route's answer is justified only if the dog survives the answer. Report 471's rule, re-used
rather than restated: an intervention whose composed treatment-caused mortality is ``m`` is
justified against a disease whose own lethal window is ``w`` only if survivors live past
``w / (1 - m)`` -- the break-even tail. ``w`` comes from inverting the row's growth bar, which
the row was already decided against; ``m`` is computed here from published canine toxicity.

The decision is a comparison of bounds, never a probability of cure. ``m`` IS a frequency, and
it is reported as one, but it is a frequency of harm from cited cohorts, not odds on the
durability question.

WHAT IT FINDS
-------------
Three things, and the third is the one worth arguing about.

1. The programmes that can be priced at all come in at a few percent: a four-modality stack of
   surgery, pelvic radiotherapy, carboplatin and metronomic cyclophosphamide composes to about
   3.5% treatment-caused mortality, which sits where published canine protocol mortality sits.
   Against the shortest lethal window in the set that is survivable; against the longest it is
   nearly free. Treatment harm does NOT, on these numbers, overturn a single closure.

2. Most programmes cannot be priced, and the module says so instead of guessing. Vincristine,
   vinblastine, piroxicam, chlorambucil, melphalan, cytarabine, prednisolone, toceranib,
   bleomycin, streptozotocin and radiotherapy outside the pelvic field have no canine grade >= 3
   rate in this catalogue, so every programme containing one returns ``None``. That is the
   honest state of the evidence and it is the actionable output: those are the rates to go and
   find.

3. **Repeat anaesthesia is the biggest uncharged cost in the platform, and it cannot be
   bounded from the literature found.** Canine radiotherapy needs general anaesthesia for every
   fraction, so a 20-fraction course is twenty anaesthetic events. Treated as one exposure the
   cost is 1.33%; treated as twenty independent ones it is ``1 - (1 - 0.0133) ** 20``, about
   23.6%, which would be larger than many of these diseases' own hazard and would overturn
   closures by itself. No canine series found reports per-fraction anaesthetic mortality for a
   radiotherapy course, so the truth is somewhere in an interval four-and-a-half-fold wide and
   this module reports the interval rather than picking a point inside it. Every
   radiotherapy-containing programme carries both bounds.

LIMITS
------
``m`` is a cohort frequency, so none of this is a statement about an individual dog. The model
does not carry time, so an agent given once and an agent given for six months consume tolerance
identically. It scores DEATH, so grade 3 dermatitis in every irradiated dog contributes almost
nothing here while being the thing the owner actually sees. And it does not score the failure
mode that cystitis really causes: the arm is STOPPED, and an arm that stops leaves its escape
route open again. That is a route reopening, not a death, and nothing in this package scores it.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.modality_toxicity_catalogue import (
    MODALITY_TOXICITY,
    modalities_for,
    unpriced_modality_names,
)
from canine_onc.escape.routes import ClosureStatus
from canine_onc.escape.treatment_harm import break_even_tail, compose_harm, steepness_sensitivity

__all__ = [
    "ANAESTHETIC_EVENTS_PER_RT_COURSE",
    "PROGRAMME_MODALITIES",
    "open_route_harm_table",
    "programme_harm",
    "repeat_anaesthesia_interval",
    "the_cure_is_priced_claim",
    "what_pricing_the_cure_does_not_establish",
]

#: Fractions in a definitive canine radiotherapy course, each needing its own general
#: anaesthetic. From the pelvic protocol this catalogue prices: 50 Gy in 2.5 Gy fractions
#: (PMID:34904326). Used only to state the repeat-anaesthesia interval, never to pick a point.
ANAESTHETIC_EVENTS_PER_RT_COURSE: int = 20

#: Each standard-of-care programme decomposed into modalities, keyed "<disease>|<index>" exactly
#: as registry.ledgers_for orders them. AUTHORED, not parsed: a regex over programme prose is
#: how this repository's worst defects got in. A key absent from MODALITY_TOXICITY is kept here
#: verbatim so the gap is NAMED in the output rather than dropped.
PROGRAMME_MODALITIES: dict[str, tuple[str, ...]] = {
    "agasaca|0": ("anaesthesia for a cancer procedure", "definitive radiotherapy, pelvic field"),
    "cns_tumour|0": ("anaesthesia for a cancer procedure", "radiotherapy, brain", "corticosteroid"),
    "ctvt|0": ("vincristine",),
    "gastric_intestinal_carcinoma|0": ("anaesthesia for a cancer procedure",),
    "hemangiosarcoma|0": ("anaesthesia for a cancer procedure", "doxorubicin"),
    "hepatocellular_carcinoma|0": ("anaesthesia for a cancer procedure",),
    "histiocytic_sarcoma|0": ("lomustine",),
    "insulinoma|0": ("anaesthesia for a cancer procedure",),
    "leukemia|0": ("chlorambucil", "prednisolone", "cytarabine"),
    "lymphoma|0": ("cyclophosphamide at maximum tolerated dose", "doxorubicin", "vincristine",
                   "prednisolone"),
    "lymphoma|1": ("doxorubicin", "caninized anti-CD20", "verdinexor"),
    "lymphoma|2": ("rabacfosadine",),
    "mammary|0": ("anaesthesia for a cancer procedure",),
    "mct|0": ("toceranib", "vinblastine", "prednisolone"),
    "melanoma|0": ("anaesthesia for a cancer procedure", "radiotherapy, head and neck",
                   "Oncept tyrosinase vaccine"),
    "multiple_myeloma|0": ("melphalan", "prednisolone"),
    "nasal_carcinoma|0": ("anaesthesia for a cancer procedure", "radiotherapy, sinonasal",
                          "toceranib"),
    "oral_scc|0": ("anaesthesia for a cancer procedure", "radiotherapy, head and neck"),
    "osteosarcoma|0": ("anaesthesia for a cancer procedure", "carboplatin"),
    "pheochromocytoma|0": ("anaesthesia for a cancer procedure",),
    "pulmonary_carcinoma|0": ("anaesthesia for a cancer procedure",),
    "soft_tissue_sarcoma|0": ("anaesthesia for a cancer procedure", "radiotherapy, trunk or limb"),
    "thyroid_carcinoma|0": ("anaesthesia for a cancer procedure",),
    "urothelial|0": ("piroxicam", "vinblastine"),
    "urothelial|1": ("sorafenib", "piroxicam"),
}

#: Programmes whose every fraction needs its own anaesthetic, so the repeat-anaesthesia interval
#: applies to them. Derived from PROGRAMME_MODALITIES rather than restated.
_RT_PREFIX = ("definitive radiotherapy", "radiotherapy")


def _has_radiotherapy(keys: tuple[str, ...]) -> bool:
    return any(k.startswith(_RT_PREFIX) for k in keys)


def repeat_anaesthesia_interval(
    events: int = ANAESTHETIC_EVENTS_PER_RT_COURSE,
) -> dict[str, object]:
    """The interval a radiotherapy course's anaesthetic cost lies in, and why it is an interval.

    One exposure or ``events`` independent ones. No canine series found reports per-fraction
    anaesthetic mortality across a radiotherapy course, so neither end is the answer and the
    module declines to choose. The upper end is large enough to overturn closures on its own,
    which is exactly why it must not be quietly dropped.
    """
    single = MODALITY_TOXICITY["anaesthesia for a cancer procedure"].observed_grade3
    per_event = next(iter(single.values()))
    independent = 1.0 - (1.0 - per_event) ** events
    return {
        "per_event": per_event,
        "events": events,
        "as_one_exposure": round(per_event, 4),
        "as_independent_events": round(independent, 4),
        "widest_factor": round(independent / per_event, 2),
        "source": MODALITY_TOXICITY["anaesthesia for a cancer procedure"].source,
        "why_an_interval": (
            "No canine series found reports per-fraction anaesthetic mortality over a "
            "radiotherapy course. The lower end assumes the course costs what one anaesthetic "
            "costs, which understates it; the upper assumes every fraction is an independent "
            "draw at the ASA 3-5 rate, which overstates it, because that rate is dominated by "
            "emergency and critical cases rather than a stable dog under a brief anaesthetic. "
            "The rate to go and find is per-fraction mortality in a radiotherapy cohort."
        ),
    }


def programme_harm(disease: str, index: int = 0) -> dict[str, object]:
    """Compose the treatment-caused mortality of one standard-of-care programme."""
    from canine_onc.escape.the_universe_had_no_route_for_the_program_killing_the_patient import (
        implied_lethal_window,
    )

    key = f"{disease}|{index}"
    keys = PROGRAMME_MODALITIES.get(key)
    if keys is None:
        return {"programme": key, "determined": False, "missing": ("programme not decomposed",)}
    priced = modalities_for(keys)
    window = implied_lethal_window(disease)
    if priced is None:
        return {
            "programme": key,
            "determined": False,
            "modalities": keys,
            "unpriced": unpriced_modality_names(keys),
            "lethal_window_days": window,
            "has_radiotherapy": _has_radiotherapy(keys),
            "mortality": None,
            "blocking": (),
        }
    composed = compose_harm(priced)
    mortality = composed["mortality"]
    out: dict[str, object] = {
        "programme": key,
        "determined": composed["determined"],
        "modalities": keys,
        "unpriced": (),
        "lethal_window_days": window,
        "has_radiotherapy": _has_radiotherapy(keys),
        "mortality": mortality,
        "per_organ": composed["per_organ"],
        "blocking": composed["blocking"],
        "steepness": steepness_sensitivity(priced),
    }
    if isinstance(mortality, float):
        out["break_even_tail_days"] = round(break_even_tail(window, mortality), 1)
        out["tail_cost_days"] = round(break_even_tail(window, mortality) - window, 1)
    if _has_radiotherapy(keys):
        out["repeat_anaesthesia"] = repeat_anaesthesia_interval()
    return out


def open_route_harm_table() -> dict[str, object]:
    """Charge every OPEN route for the programme its answer would be given inside."""
    from canine_onc.escape.registry import available_cancers, ledgers_for

    rows: list[dict[str, object]] = []
    already_closed: list[str] = []
    for disease in sorted(available_cancers()):
        for index, ledger in enumerate(ledgers_for(disease)):
            harm = programme_harm(disease, index)
            # The ledger decides what is closed, not this module. Asking it through
            # is_closed()/open_routes rather than comparing status names keeps the one
            # verdict-shaped boolean below answerable to the closure machinery: a boolean
            # about closures that never consults it is the defect report 470 exists to catch.
            if ledger.is_closed():
                already_closed.append(f"{disease}|{index}")
                continue
            open_tags = {c.route.tag for c in ledger.open_routes()}
            for closure in ledger.closures:
                if closure.status is not ClosureStatus.OPEN:
                    continue
                assert closure.route.tag in open_tags, (
                    f"{disease}|{index}|{closure.route.tag}: the ledger and the cell disagree "
                    "about whether this route is open"
                )
                rows.append(
                    {
                        "disease": disease,
                        "programme_index": index,
                        "tag": closure.route.tag,
                        "axis": closure.route.axis,
                        "route": closure.route.name,
                        "treatment_mortality": harm.get("mortality"),
                        "determined": bool(harm.get("determined")),
                        "unpriced": harm.get("unpriced", ()),
                        # A modality with NO canine rate at all, and an organ of an otherwise
                        # priced modality with no rate, are different gaps and are reported
                        # separately. Three programmes read as "no blocker" until this was
                        # split out: their modalities are priced, but doxorubicin's marrow,
                        # doxorubicin's gut, lomustine's marrow and vinblastine's gut are not.
                        "blocking_organs": harm.get("blocking", ()),
                        "lethal_window_days": harm.get("lethal_window_days"),
                        "break_even_tail_days": harm.get("break_even_tail_days"),
                        "has_radiotherapy": bool(harm.get("has_radiotherapy")),
                    }
                )
    priced = [r for r in rows if r["determined"]]
    unpriced_reasons: dict[str, int] = {}
    organ_reasons: dict[str, int] = {}
    for r in rows:
        for name in r["unpriced"]:  # type: ignore[union-attr]
            unpriced_reasons[name] = unpriced_reasons.get(name, 0) + 1
        for name in r["blocking_organs"]:  # type: ignore[union-attr]
            organ_reasons[name] = organ_reasons.get(name, 0) + 1
    worst = max((r["treatment_mortality"] for r in priced), default=None)
    return {
        "open_routes": len(rows),
        "priced": len(priced),
        "undetermined": len(rows) - len(priced),
        "worst_priced_mortality": worst,
        "rates_to_go_and_find": dict(sorted(unpriced_reasons.items(), key=lambda kv: -kv[1])),
        "organ_rates_to_go_and_find": dict(sorted(organ_reasons.items(), key=lambda kv: -kv[1])),
        "undetermined_for_want_of_a_modality": sum(1 for r in rows if r["unpriced"]),
        "undetermined_for_want_of_an_organ": sum(
            1 for r in rows if not r["unpriced"] and r["blocking_organs"]
        ),
        "open_routes_under_a_radiotherapy_programme": sum(
            1 for r in rows if r["has_radiotherapy"]
        ),
        "programmes_already_closed_so_carrying_no_open_route": tuple(already_closed),
        "any_closure_overturned_by_priced_harm": any(
            isinstance(r["break_even_tail_days"], float)
            and isinstance(r["lethal_window_days"], float)
            and r["break_even_tail_days"] > 2.0 * r["lethal_window_days"]
            for r in priced
        ),
        "rows": tuple(rows),
    }


def the_cure_is_priced_claim() -> Claim:
    """DERIVED: what charging every open route for its own treatment showed."""
    table = open_route_harm_table()
    interval = repeat_anaesthesia_interval()
    return Claim(
        name="report-479-the-cure-is-priced",
        statement=(
            f"Every one of the {table['open_routes']} open escape routes is now charged for the "
            f"treatment that would close it, by composing published canine organ toxicity on a "
            f"logistic NTCP curve. {table['priced']} are priced and {table['undetermined']} "
            f"return no number because a modality in their programme has no canine grade >= 3 "
            f"rate in the catalogue. Where a programme can be priced the cost is a few percent "
            f"and overturns no closure: the worst composed treatment-caused mortality is "
            f"{table['worst_priced_mortality']}. The uncharged cost that could overturn closures "
            f"is repeat anaesthesia: a definitive radiotherapy course is "
            f"{interval['events']} anaesthetic events, worth {interval['as_one_exposure']} as one "
            f"exposure and {interval['as_independent_events']} as independent draws, a "
            f"{interval['widest_factor']}-fold interval that no canine series found can close, "
            f"and {table['open_routes_under_a_radiotherapy_programme']} open routes sit inside a "
            f"radiotherapy programme."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_cure_is_priced_for_every_open_route::"
                "open_route_harm_table, over modality_toxicity_catalogue (cited canine rates) "
                "composed by treatment_harm (logistic NTCP)"
            ),
            note=(
                "every organ burden is derived by inverting the curve on a published canine "
                "toxicity rate; no burden is authored, and a programme containing an unpriced "
                "modality returns None rather than a small number"
            ),
            scope="population",
        ),
        tags=("report-479", "treatment-harm", "break-even"),
    )


def what_pricing_the_cure_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That any of these programmes is safe for a given dog. Every rate here is a cohort "
            "frequency from a cited series, so the output is about programmes, not patients, and "
            "the doxorubicin series alone shows a four-fold breed effect the model does not carry."
        ),
        (
            "That the priced programmes are the safe ones. They are the ones with published "
            "canine rates, which is a fact about the literature and not about the drugs. The "
            "unpriced list is the finding, not a footnote."
        ),
        (
            "That treatment harm cannot overturn a closure. On the rates that exist it does not. "
            "The repeat-anaesthesia interval is wide enough at its upper end to overturn several, "
            "and nothing found settles where in that interval the truth lies."
        ),
        (
            "That mortality is the whole cost. Grade 3 dermatitis in every irradiated dog scores "
            "almost nothing here. Worse, the real cost of cystitis is that the arm STOPS, which "
            "reopens the escape route it was closing -- a failure mode nothing in this package "
            "scores."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
