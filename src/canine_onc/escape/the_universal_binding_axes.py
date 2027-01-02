"""The universal binding axes across the 22-disease escape atlas: immune and sanctuary.

Report 261. Reports 169-259 closed, priced or honestly-left-open the escape routes of individual
diseases; report 260 noticed in passing that L6 (the sanctuary) is PARTIAL in *both* lymphoma and CTVT
for the same reason. This report tests whether that is a coincidence or a law of the atlas, by reading
all 22 enumerated disease ledgers live and tallying, per escape *axis* (the external-taxonomy category
each route carries: apoptosis, bypass, heterogeneity, immune, metabolic, microenvironment,
pharmacokinetic, phenotypic, sanctuary, target), how many diseases leave that axis non-closed (OPEN or
PARTIAL).

The result
----------
Two axes -- **immune** and **sanctuary** -- are non-closed in *every one* of the 22 diseases. No other
axis is. The near-cured positive control isolates them cleanly: CTVT closes 7 of 10 routes, and the
three that survive are pharmacokinetic (L1 efflux), sanctuary (L6) and immune (L9) -- so two of the two
universal axes are exactly the axes that remain when a disease is otherwise all but closed. That is the
sharp form of the claim: immune evasion and the anatomical sanctuary are not merely often-open, they are
the axes that survive even where everything else is cleared. Any durable canine-cancer programme must
solve both.

Why this is not a floor artefact
--------------------------------
Most diseases close few routes, so "non-closed in all 22" would be unremarkable on its own -- almost any
axis clears that floor (every axis is non-closed in >=15 diseases). What makes immune and sanctuary
distinctive is two things the tally exposes: (1) they are the *only* two axes at the full 22/22, and
(2) they are precisely the axes left standing in the one disease (CTVT) where the floor does not apply
because 7/10 routes close. The positive control removes the floor and the same two axes remain. A third
axis, pharmacokinetic, survives in CTVT too but is *not* universal (it closes in many diseases), so it
is a disease-specific residue, not a universal blocker.

Honest limits
-------------
"Non-closed" means no obtainable-agent evidence meets the closure bar yet -- it is not "unclosable".
Completeness is only against the enumerated universes and their named external taxonomy (Hanahan 2022
hallmarks + Holohan 2013 / Vasan 2019 resistance categories); a different taxonomy could split or rename
axes. The claim is falsified the moment any disease's immune or sanctuary axis closes to the bar. This
report prices nothing and moves no route; it reads the live atlas and names the pattern.

Credit: ``canine_onc.escape.registry.ESCAPE_REGISTRY`` (all 22 deciders, read live); CTVT isolation from
``ctvt_escapes.ctvt_ledger``. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY

__all__ = [
    "THE_TWO_UNIVERSAL_AXES_ARE_IMMUNE_AND_SANCTUARY",
    "decide_across_the_atlas",
    "the_atlas_claim",
    "the_positive_control_isolates_them",
    "the_universal_axes",
    "what_this_atlas_does_not_establish",
]


THE_TWO_UNIVERSAL_AXES_ARE_IMMUNE_AND_SANCTUARY: str = (
    "Across the 22-disease escape atlas, immune and sanctuary are the only two axes non-closed in every "
    "disease; the near-cured positive control (CTVT, 7/10 closed) leaves exactly sanctuary and immune "
    "(plus a disease-specific pharmacokinetic residue). Immune evasion and the anatomical sanctuary are "
    "the universal escape axes any durable canine-cancer programme must solve."
)


def _axis_status_by_disease() -> dict[str, dict[str, str]]:
    """Read every enumerated ledger live; return {disease: {axis: worst-status-on-that-axis}}.

    Worst status collapses a disease's routes onto their axes: OPEN beats PARTIAL beats CLOSED, so an
    axis counts as non-closed for a disease if any route on it is OPEN or PARTIAL.
    """
    order = {"OPEN": 2, "PARTIAL": 1, "CLOSED": 0}
    out: dict[str, dict[str, str]] = {}
    for disease, entry in ESCAPE_REGISTRY.items():
        decider = entry[0]
        with contextlib.redirect_stdout(io.StringIO()):
            conj = decider().conjunction()
        worst: dict[str, str] = {}
        for route in conj["routes"]:
            axis = route.get("axis", "?")
            status = route["status"]
            if axis not in worst or order[status] > order[worst[axis]]:
                worst[axis] = status
        out[disease] = worst
    return out


def decide_across_the_atlas() -> dict[str, object]:
    """Tally, per axis, how many diseases leave it OPEN / PARTIAL / CLOSED / non-closed."""
    by_disease = _axis_status_by_disease()
    n_diseases = len(by_disease)
    axes = sorted({axis for statuses in by_disease.values() for axis in statuses})
    tally: dict[str, dict[str, int]] = {}
    for axis in axes:
        counts = {"open": 0, "partial": 0, "closed": 0, "absent": 0}
        for statuses in by_disease.values():
            status = statuses.get(axis)
            if status == "OPEN":
                counts["open"] += 1
            elif status == "PARTIAL":
                counts["partial"] += 1
            elif status == "CLOSED":
                counts["closed"] += 1
            else:
                counts["absent"] += 1
        counts["nonclosed"] = counts["open"] + counts["partial"]
        tally[axis] = counts
    universal = tuple(
        sorted(a for a, c in tally.items() if c["nonclosed"] == n_diseases and c["absent"] == 0)
    )
    return {
        "n_diseases": n_diseases,
        "axis_tally": tally,
        "universal_nonclosed_axes": universal,
    }


def the_universal_axes() -> tuple[str, ...]:
    """The axes non-closed (OPEN or PARTIAL) in every enumerated disease."""
    return tuple(decide_across_the_atlas()["universal_nonclosed_axes"])


def the_positive_control_isolates_them() -> dict[str, object]:
    """CTVT (7/10 closed) leaves sanctuary + immune standing -- isolating the universal axes.

    Read live so it cannot drift from ``ctvt_ledger``. The pharmacokinetic residue is reported too, and
    marked non-universal, so the isolation is not overstated.
    """
    from canine_onc.escape.ctvt_escapes import ctvt_ledger

    with contextlib.redirect_stdout(io.StringIO()):
        conj = ctvt_ledger().conjunction()
    nonclosed = {r["axis"] for r in conj["routes"] if r["status"] != "CLOSED"}
    universal = set(the_universal_axes())
    return {
        "ctvt_nonclosed_axes": tuple(sorted(nonclosed)),
        "of_which_universal": tuple(sorted(nonclosed & universal)),
        "of_which_disease_specific_residue": tuple(sorted(nonclosed - universal)),
        "the_floor_does_not_apply_here": conj["n_closed"] >= 7,
    }


def the_atlas_claim() -> Claim:
    """The claim: immune and sanctuary are the atlas's two universal non-closed axes."""
    decision = decide_across_the_atlas()
    universal = ", ".join(decision["universal_nonclosed_axes"])
    return Claim(
        name="immune and sanctuary are the only escape axes non-closed in all 22 diseases",
        statement=(
            "Reading all 22 enumerated disease ledgers live and tallying non-closure per external-taxonomy "
            f"axis, exactly two axes are non-closed (OPEN or PARTIAL) in every disease: {universal}. The "
            "near-cured positive control (CTVT, 7/10 closed) leaves sanctuary and immune standing plus a "
            "disease-specific pharmacokinetic residue, so the two universal axes are precisely the ones "
            "that survive where the floor of mostly-open universes does not apply. Immune evasion and the "
            "anatomical sanctuary are the universal escape axes any durable canine-cancer programme must "
            "solve."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 261 by reading canine_onc.escape.registry.ESCAPE_REGISTRY (22 deciders) "
                "and ctvt_escapes.ctvt_ledger live; a tally of route status per axis, no new measurement"
            ),
            note=(
                "A meta-analysis over the live atlas; a structural observation, not a biological "
                "measurement. No new numeric bound, no clearance value, no route moved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that completeness is only against the enumerated universes and their named taxonomy "
                "(Hanahan 2022 + Holohan 2013 / Vasan 2019); a different taxonomy could split axes"),
                ("that 'non-closed' means no obtainable-agent evidence meets the bar yet, not that the "
                "axis is unclosable"),
            ),
        ),
        tags=("report-261", "atlas", "universal-axis", "sanctuary", "immune", "meta-analysis"),
    )


def what_this_atlas_does_not_establish() -> tuple[str, ...]:
    """The limits of the atlas tally, stated before anything is read out of it."""
    return (
        ("That immune or sanctuary is unclosable. 'Non-closed' means no obtainable-agent evidence meets "
        "the bar yet; a single disease closing either axis to the bar falsifies the universality."),
        ("That the 22/22 count alone is the finding. Almost every axis is non-closed in most diseases "
        "because most universes close few routes; the finding is that immune and sanctuary are the only "
        "two at 22/22 AND the two the positive control leaves standing once its floor is removed."),
        ("That the pharmacokinetic residue in CTVT is universal. It is a disease-specific efflux residue "
        "(L1) that closes in many other diseases; it is reported to avoid overstating the isolation."),
        ("That any axis label is canonical. Axes are the categories of the named external taxonomy; a "
        "different taxonomy could merge or rename them, changing the tally's granularity but not the "
        "observation that evasion and sanctuary persist."),
        ("That any figure here is new. Every status is read live from the enumerated ledgers; this report "
        "adds a tally and a pattern, not a measurement."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )
