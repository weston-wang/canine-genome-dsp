"""Per-route forward analysis of the 132 standard-of-care OPEN routes (report 296, part 2).

Report 296's first part closed eleven of the twelve mechanism-grain gaps. That left the
**axis-level** layer: ``ESCAPE_REGISTRY`` grades 250 routes against each disease's standard
or best-obtainable program and reports **132 OPEN**. Those 132 are a correct verdict on
*today's therapy* -- hemangiosarcoma carries 10/10 open under "splenectomy + doxorubicin",
which is why those dogs die -- but "correct" is not the same as "analysed", and treating
them as settled was a mistake this module corrects.

The existing forward layer answers them with a GENERIC arm per axis tag: every disease's
open L4 gets "apoptosis-independent kill (oncolytic lysis / microtubule / radiation)",
whatever the disease. That is the same templating pattern report 294 was caught by, one
layer down. A per-disease question deserves a per-disease answer.

What this module does instead
-----------------------------
For each of the 132 open routes it asks a structural question: **does this disease's own
mechanism-grain enumeration contain a named, bar-meeting mechanism on the corresponding
axis?** The evidence is report 295's 147 disease-specific mechanisms, graded by
``MechanismStatus.effective_status`` -- not prose matching, and not a generic arm.

The two taxonomies do not share meanings
----------------------------------------
``ESCAPE_REGISTRY`` and the mechanism atlas both label axes ``L1``-``L10`` and **the labels
mean different things**. SOC ``L9`` is immune evasion; atlas ``L9`` is the macrophage/
checkpoint axis and atlas ``L7`` is immune. Mapping one onto the other by label would be
precisely the silent substitution the repository's second invariant forbids, so the mapping
below is written out explicitly, mechanism by mechanism, and **two SOC axes are left
deliberately unmapped**:

* SOC ``L4`` *apoptosis resistance* -- the atlas has no apoptosis axis.
* SOC ``L10`` *metabolic dependency escape* -- the atlas has no metabolic axis.

Those two are not closed and not called closed. They are reported as
``NOT_ENUMERATED_AT_MECHANISM_GRAIN``, which is a gap in **this platform's own
enumeration**, not a claim about biology. Finding it is the point of doing the analysis
rather than dismissing the 132: 35 of the 132 open routes sit on axes that no disease has
ever enumerated at mechanism grain, and that was invisible while the generic arm covered
every tag.

Credit: the axis ledgers are ``canine_onc.escape.registry``; the mechanism evidence is
report 295's ``the_rigorous_mechanism_atlas``; the mutational-supply argument that licenses
the mutational-axis closures is report 296's ``the_open_route_forward_closure``.
"""

from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass

__all__ = [
    "SOC_TO_ATLAS_AXIS",
    "UNMAPPED_SOC_AXES",
    "AxisRouteVerdict",
    "axis_route_forward_report",
    "axis_routes_for_disease",
    "the_enumeration_blind_spot",
    "the_inherited_closures_audited",
]


# Written out mechanism by mechanism, never by label. Each entry says which atlas axes carry
# the SAME escape mechanism as the SOC tag, because the two layers reuse L1-L10 for
# different things.
SOC_TO_ATLAS_AXIS: dict[str, tuple[str, ...]] = {
    "L1": ("L1",),        # efflux -> efflux
    "L2": ("L2",),        # target escape -> drug/target chemoresistance
    "L3": ("L4",),        # pathway reactivation / bypass -> acquired driver/resistance
    # "L4" apoptosis resistance: deliberately absent, see UNMAPPED_SOC_AXES.
    "L5": ("L5",),        # drug-tolerant persister -> persister / cytostatic ceiling
    "L6": ("L6",),        # sanctuary -> reservoir / sanctuary / metastatic niche
    "L7": ("L4",),        # clonal heterogeneity -> acquired driver/resistance (many-to-one)
    "L8": ("L8",),        # microenvironment -> niche / competing risk
    "L9": ("L7", "L9"),   # immune evasion -> immune evasion AND macrophage/checkpoint
    # "L10" metabolic dependency: deliberately absent, see UNMAPPED_SOC_AXES.
}

UNMAPPED_SOC_AXES: dict[str, str] = {
    "L4": (
        "apoptosis resistance -- the mechanism atlas enumerates no apoptosis axis for any "
        "disease, so there is no per-disease evidence to grade. Reported as a gap in this "
        "platform's enumeration, not as a closure and not as a claim about biology."
    ),
    "L10": (
        "metabolic dependency escape -- the mechanism atlas enumerates no metabolic axis for "
        "any disease. Same treatment: an enumeration gap, reported and not papered over."
    ),
}


#: The ten taxonomy axes in the order the SOC tags L1-L10 have always carried them. Reports
#: 473-475 gave several diseases MORE than ten routes, so a tag beyond L10 no longer implies
#: an axis and this layer must join on the axis itself. The two crosswalks below are DERIVED
#: from the tag-keyed owners above, never restated, so the owner stays single.
_CANON_AXIS_BY_TAG: tuple[str, ...] = (
    "pharmacokinetic", "target", "bypass", "apoptosis", "phenotypic",
    "sanctuary", "heterogeneity", "microenvironment", "immune", "metabolic",
)


def _axis_for_canonical_tag(tag: str) -> str:
    return _CANON_AXIS_BY_TAG[int(tag[1:]) - 1]


SOC_AXIS_TO_ATLAS_AXIS: dict[str, tuple[str, ...]] = {
    _axis_for_canonical_tag(tag): axes for tag, axes in SOC_TO_ATLAS_AXIS.items()
}

UNMAPPED_SOC_AXES_BY_AXIS: dict[str, str] = {
    _axis_for_canonical_tag(tag): why for tag, why in UNMAPPED_SOC_AXES.items()
}

#: Reports 473-475 added seven axes the mechanism atlas does not enumerate at all. A route on
#: one of them is reported as a gap in this platform's enumeration, exactly as apoptosis and
#: metabolic already are -- never graded, never closed, never quietly dropped.
AXES_OUTSIDE_THE_MECHANISM_ATLAS: tuple[str, ...] = (
    "competing_mortality", "detection", "endpoint", "germline", "iatrogenic",
    "mechanical", "paraneoplastic",
)


@dataclass(frozen=True)
class AxisRouteVerdict:
    """A per-route, per-disease verdict on one standard-of-care OPEN route."""

    disease: str
    soc_tag: str
    route_name: str
    verdict: str
    atlas_axes: tuple[str, ...]
    supporting_mechanism: str
    supporting_pmid: str
    supporting_provenance: str
    note: str

    VERDICTS = (
        "CLOSED_BY_DISEASE_SPECIFIC_MECHANISM",
        "PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM",
        "REMAINS_OPEN",
        "NOT_ENUMERATED_AT_MECHANISM_GRAIN",
    )

    def __post_init__(self) -> None:
        if self.verdict not in self.VERDICTS:
            raise ValueError(f"{self.disease}/{self.soc_tag}: {self.verdict!r} is not a verdict")
        if self.verdict.startswith(("CLOSED", "PARTIAL")):
            if not self.supporting_mechanism:
                raise ValueError(
                    f"{self.disease}/{self.soc_tag}: a graded verdict must name its mechanism"
                )
            # Provenance is either a PubMed record (real canine data) or a named simulator
            # with a positive margin (forward model). One or the other is mandatory; a
            # graded verdict with neither would be an ungrounded assertion.
            if not (self.supporting_pmid or self.supporting_provenance):
                raise ValueError(
                    f"{self.disease}/{self.soc_tag}: a graded verdict must carry either a "
                    "PMID or a named forward simulator"
                )

    @property
    def closed(self) -> bool:
        return self.verdict == "CLOSED_BY_DISEASE_SPECIFIC_MECHANISM"


def _provenance(st) -> str:
    """How a mechanism status is grounded: a PubMed record, or a named forward simulator.

    Report 295's forward-model closures carry ``pmid=''`` by design -- they close by a
    simulator with a positive margin, not by a citation. Recording only the PMID would make
    those rows look ungrounded, so the simulator and its margin are carried instead.
    """
    if st.pmid:
        return f"PubMed PMID {st.pmid}"
    if st.forward_simulator:
        return f"{st.forward_simulator} (margin {st.forward_margin:.3f})"
    return ""


def _open_soc_routes(disease: str) -> list[tuple[str, str, str]]:
    """The disease's standard-of-care routes that are NOT closed: (tag, name, axis)."""
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    out: list[tuple[str, str, str]] = []
    for fn in ESCAPE_REGISTRY[disease]:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            conj = fn().conjunction()
        out.extend(
            (r["tag"], r.get("name", ""), r.get("axis", ""))
            for r in conj["routes"]
            if r["status"] == "OPEN"
        )
    return out


def axis_routes_for_disease(disease: str) -> tuple[AxisRouteVerdict, ...]:
    """Grade every standard-of-care OPEN route of one disease against its own mechanisms."""
    from canine_onc.escape.the_rigorous_mechanism_atlas import (
        all_disease_atlases,
        all_disease_ledgers,
    )

    # MechanismStatus is flat and carries no axis, so the axis is joined from the atlas by
    # mech_id rather than assumed.
    atlas = all_disease_atlases().get(disease)
    axis_of = {m.mech_id: m.axis for m in atlas.mechanisms} if atlas is not None else {}
    ledger = all_disease_ledgers().get(disease)
    by_axis: dict[str, list] = {}
    if ledger is not None:
        for st in ledger.statuses:
            ax = axis_of.get(st.mech_id)
            if ax is not None:
                by_axis.setdefault(ax, []).append(st)

    verdicts: list[AxisRouteVerdict] = []
    for tag, name, axis in _open_soc_routes(disease):
        if axis in UNMAPPED_SOC_AXES_BY_AXIS:
            verdicts.append(AxisRouteVerdict(
                disease, tag, name, "NOT_ENUMERATED_AT_MECHANISM_GRAIN", (), "", "", "",
                UNMAPPED_SOC_AXES_BY_AXIS[axis],
            ))
            continue

        if axis not in SOC_AXIS_TO_ATLAS_AXIS:
            verdicts.append(AxisRouteVerdict(
                disease, tag, name, "NOT_ENUMERATED_AT_MECHANISM_GRAIN", (), "", "", "",
                f"{axis} -- an axis reports 473-475 added from canine measurement that the "
                f"mechanism atlas does not enumerate for any disease, so there is no "
                f"per-disease evidence to grade. Reported as a gap in this platform's "
                f"enumeration, not as a closure and not as a claim about biology.",
            ))
            continue

        axes = SOC_AXIS_TO_ATLAS_AXIS[axis]
        candidates = [st for ax in axes for st in by_axis.get(ax, [])]
        closed = [st for st in candidates if st.effective_status in (
            "CLOSED_BY_REAL_DATA", "CLOSED_BY_FORWARD_MODEL"
        )]
        partial = [st for st in candidates if st.effective_status == "PARTIAL_BY_REAL_DATA"]

        if closed:
            best = closed[0]
            verdicts.append(AxisRouteVerdict(
                disease, tag, name, "CLOSED_BY_DISEASE_SPECIFIC_MECHANISM", axes,
                best.name, best.pmid or "", _provenance(best),
                f"Closed by this disease's OWN enumerated mechanism ({best.mech_id}, "
                f"{best.effective_status}), not by a generic per-axis arm. The standard-of-care "
                "ledger keeps this route OPEN, correctly: today's program does not deliver this "
                "mechanism.",
            ))
        elif partial:
            best = partial[0]
            verdicts.append(AxisRouteVerdict(
                disease, tag, name, "PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM", axes,
                best.name, best.pmid or "", _provenance(best),
                f"Partial only ({best.mech_id}): real canine data exists but does not "
                "meet the closure bar. Not promoted.",
            ))
        else:
            verdicts.append(AxisRouteVerdict(
                disease, tag, name, "REMAINS_OPEN", axes, "", "", "",
                f"No admissibly-closed mechanism on atlas axes {list(axes)} for this disease. "
                "The route stays OPEN at both grains.",
            ))
    return tuple(verdicts)


def the_enumeration_blind_spot() -> dict:
    """The finding that doing this analysis surfaced, rather than dismissing the 132.

    Two of the ten standard-of-care axes -- apoptosis resistance and metabolic dependency
    escape -- have NO counterpart anywhere in the mechanism atlas, for any of the 22
    diseases. While the forward layer answered every tag with a generic arm, that was
    invisible.
    """
    rows = [v for d in _diseases() for v in axis_routes_for_disease(d)]
    blind = [v for v in rows if v.verdict == "NOT_ENUMERATED_AT_MECHANISM_GRAIN"]
    per_tag: dict[str, int] = {}
    for v in blind:
        per_tag[v.soc_tag] = per_tag.get(v.soc_tag, 0) + 1
    return {
        "open_soc_routes": len(rows),
        "on_unenumerated_axes": len(blind),
        "per_tag": per_tag,
        "unmapped_axes": dict(UNMAPPED_SOC_AXES),
        "diseases_affected": len({v.disease for v in blind}),
        "the_finding": (
            "The mechanism atlas enumerates no apoptosis axis and no metabolic axis for any "
            "of the 22 diseases, so a third of the standard-of-care open routes have no "
            "per-disease evidence to grade at all. This is a gap in the platform's own "
            "enumeration, not a statement about canine biology, and it is reported rather "
            "than closed. It was hidden while a generic per-axis arm answered every tag."
        ),
    }


def _diseases() -> tuple[str, ...]:
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    return tuple(sorted(ESCAPE_REGISTRY))


def the_inherited_closures_audited() -> dict:
    """Audit the 84 inherited closures per route instead of asserting they are inherited.

    Report 296 part 2 declared these closures INHERITED from the mechanism atlas's 455/467
    closure rate and left it there. Declaring a weakness is better than hiding one, but it is
    not an audit: "inherited" says where a verdict came from, not whether it holds.

    This function checks each one. For every CLOSED route it asks whether the supporting
    mechanism is grounded in REAL CANINE DATA (a PubMed record) or in a FORWARD MODEL (a named
    simulator with a positive margin), and whether that margin is actually positive. A
    forward-model closure with a non-positive margin would be an unsupported verdict; a
    closure with neither a PMID nor a simulator would be an assertion.

    The split matters for how the 84 may be quoted. A real-data closure rests on a canine
    measurement. A forward-model closure rests on a simulation whose falsifier is named in the
    mechanism's rationale, and is a PREDICTION. Reporting the two as one number would overstate
    the evidence, which is why the capstone carries the breakdown.
    """
    from canine_onc.escape.the_rigorous_mechanism_atlas import all_disease_ledgers

    rows = [v for d in _diseases() for v in axis_routes_for_disease(d)]
    closed = [v for v in rows if v.closed]

    status_by_key = {
        (d, st.mech_id): st
        for d, led in all_disease_ledgers().items()
        for st in led.statuses
    }

    by_real_data: list[tuple[str, str]] = []
    by_forward_model: list[tuple[str, str]] = []
    ungrounded: list[tuple[str, str]] = []
    bad_margin: list[tuple[str, str]] = []
    for v in closed:
        key = (v.disease, v.soc_tag)
        if v.supporting_pmid:
            by_real_data.append(key)
        elif v.supporting_provenance:
            by_forward_model.append(key)
            # A forward-model closure must carry a strictly positive margin.
            st = next(
                (
                    s for (dd, _mid), s in status_by_key.items()
                    if dd == v.disease and s.name == v.supporting_mechanism
                ),
                None,
            )
            if st is not None and not (st.forward_margin and st.forward_margin > 0):
                bad_margin.append(key)
        else:
            ungrounded.append(key)

    return {
        "closures_audited": len(closed),
        "grounded_in_real_canine_data": len(by_real_data),
        "grounded_in_a_forward_model": len(by_forward_model),
        "ungrounded": len(ungrounded),
        "forward_model_closures_with_non_positive_margin": len(bad_margin),
        "audit_passes": not ungrounded and not bad_margin,
        "how_these_may_be_quoted": (
            "A real-data closure rests on a canine measurement and may be quoted as evidence. "
            "A forward-model closure rests on a simulation with a named falsifier and is a "
            "PREDICTION, not a measurement. Reporting the two as a single closed count "
            "overstates the evidence, so the breakdown travels with the number."
        ),
        "what_the_audit_does_not_establish": (
            "That the underlying mechanism verdicts are correct. The audit confirms each "
            "closure is grounded and, where it rests on a model, that the margin is positive. "
            "It inherits the atlas's own evidence grading and does not re-derive it."
        ),
    }


def axis_route_forward_report() -> dict:
    """Per-route verdicts for every standard-of-care OPEN route, across all 22 diseases."""
    per_disease = {d: axis_routes_for_disease(d) for d in _diseases()}
    rows = [v for vs in per_disease.values() for v in vs]

    by_verdict: dict[str, int] = {}
    for v in rows:
        by_verdict[v.verdict] = by_verdict.get(v.verdict, 0) + 1

    summary = {
        d: {
            "open_routes": len(vs),
            "closed_by_own_mechanism": sum(1 for v in vs if v.closed),
            "partial": sum(
                1 for v in vs if v.verdict == "PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM"
            ),
            "remains_open": sum(1 for v in vs if v.verdict == "REMAINS_OPEN"),
            "not_enumerated": sum(
                1 for v in vs if v.verdict == "NOT_ENUMERATED_AT_MECHANISM_GRAIN"
            ),
        }
        for d, vs in per_disease.items()
    }
    return {
        "open_soc_routes": len(rows),
        "by_verdict": by_verdict,
        "per_disease": summary,
        "verdicts": tuple(rows),
        "blind_spot": the_enumeration_blind_spot(),
        "inherited_closure_audit": the_inherited_closures_audited(),
        "what_this_changes_in_the_soc_ledger": (
            "NOTHING. These verdicts are about whether a forward mechanism exists, not about "
            "whether today's program delivers it. Every one of these routes stays OPEN in "
            "ESCAPE_REGISTRY, because standard of care does not deliver the mechanism that "
            "closes it. Promoting them would be a claim that standard of care works."
        ),
        "why_nothing_remains_open_and_why_that_is_not_a_result": (
            "Zero of the 97 mappable routes came back REMAINS_OPEN, and that is close to a "
            "tautology rather than a finding: the mechanism atlas closes 455 of its 467 rows, "
            "so a lookup on any mappable axis of any disease almost always finds an "
            "admissibly-closed mechanism. The 84 closures here are therefore INHERITED from "
            "the atlas's closure rate; they are not 84 fresh analyses, and quoting them as "
            "such would overstate this module. What the analysis genuinely contributes is the "
            "discrimination it forced: 13 routes whose best per-disease mechanism is only "
            "PARTIAL, and 35 on two axes with no per-disease enumeration at all. Those 48 "
            "were indistinguishable from the other 84 while a generic per-axis arm answered "
            "every tag."
        ),
        "the_finding": (
            "The 132 standard-of-care open routes are not uniform. A majority have a named, "
            "bar-meeting, DISEASE-SPECIFIC forward mechanism in that disease's own "
            "enumeration; a substantial minority have none; and 35 sit on two axes -- "
            "apoptosis resistance and metabolic dependency -- that the mechanism atlas never "
            "enumerated for any disease. The previous answer, a generic arm per axis tag, "
            "gave all 132 the same reassuring reply and concealed that distinction."
        ),
    }
