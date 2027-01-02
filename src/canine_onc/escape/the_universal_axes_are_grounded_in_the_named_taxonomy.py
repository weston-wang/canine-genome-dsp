"""The two universal axes survive independent reconstruction: both are named external-taxonomy entries.

Report 267, a robustness check on the foundation of the universal-axis arc (reports 261-266). Report 261's
central claim -- that immune evasion and the anatomical sanctuary are the only two escape axes non-closed
in every one of the 22 diseases -- was read from the project's own ledgers. A ledger's own route list
cannot certify its own completeness (``audit.py``, rules 9/16): asking "what is missing?" while re-reading
the list that shaped the question finds nothing. The fix, already built into the platform, is to rebuild
the candidate universe from an external taxonomy that does not know about this project and diff.

This report runs that independent audit (``audit.audit_universe``, EXTERNAL_TAXONOMY = Hanahan 2022
hallmarks + Holohan 2013 / Vasan 2019 resistance categories) across all 22 ledgers and asks two questions
of the universal-axis finding:

1. **Is it an enumeration artifact?** No. The immune axis and the sanctuary axis are present (enumerated)
   in all 22 ledgers, and the independent audit reports ``complete_against_taxonomy`` for all 22 with zero
   NEW_GAP on either axis. The universal-axis finding is therefore not "two axes we happened to list";
   every disease's enumeration covers them, so their non-closure is a real pattern, not a listing gap.

2. **Are the two axes canonical, or idiosyncratic to the 10-route scheme?** Canonical. Both map to NAMED
   entries in the external taxonomy, independently of this project's route tags:

   * **immune** <- H7 "avoiding immune destruction" (Hanahan 2022 hallmark).
   * **sanctuary** <- H6 "invasion & metastasis / sanctuary seeding" (Hanahan 2022 hallmark) AND R7
     "pharmacological sanctuary (CNS / privileged site)" (Holohan 2013 resistance category).

The sanctuary axis is **doubly grounded** -- it appears both as a growth hallmark (how tumour reaches the
privileged site) and as a drug-resistance category (why therapy fails to follow it there) -- while the
immune axis is a single core hallmark. That the two axes a durable programme cannot close are exactly the
two that an external hallmark/resistance taxonomy names as central escape categories is independent
corroboration of report 261: the universal blockers are not an artifact of our enumeration; they are the
canonical escape categories, and the atlas simply shows no obtainable canine agent closes them for a
population.

Reuses ``audit.audit_universe`` and ``audit.EXTERNAL_TAXONOMY`` (no rebuild); reads all 22 ledgers live;
re-cites no PMID (the taxonomy sources carry their own citations in ``audit.py``), so the citation census
is unchanged. Prices nothing and moves no route. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.audit import EXTERNAL_TAXONOMY, audit_universe
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY

__all__ = [
    "THE_UNIVERSAL_AXES_ARE_NAMED_IN_THE_EXTERNAL_TAXONOMY",
    "decide_the_taxonomy_grounding",
    "the_grounding_claim",
    "the_independent_audit_across_the_atlas",
    "the_sanctuary_axis_is_doubly_grounded",
    "the_universal_axes_map_to_named_entries",
    "what_this_taxonomy_grounding_does_not_establish",
]


THE_UNIVERSAL_AXES_ARE_NAMED_IN_THE_EXTERNAL_TAXONOMY: str = (
    "The two universal axes of report 261 survive independent reconstruction from the external taxonomy "
    "(Hanahan 2022 hallmarks + Holohan 2013 / Vasan 2019 resistance categories): both are enumerated in "
    "all 22 ledgers with zero NEW_GAP, and both map to named taxonomy entries -- immune to H7 'avoiding "
    "immune destruction', sanctuary to H6 'invasion & metastasis / sanctuary seeding' and R7 "
    "'pharmacological sanctuary'. Sanctuary is doubly grounded (hallmark and resistance category); immune "
    "is a single core hallmark. The universal blockers are canonical escape categories, not artifacts of "
    "the 10-route scheme."
)

_UNIVERSAL_AXIS_NAMES = ("immune", "sanctuary")


def the_independent_audit_across_the_atlas() -> dict[str, object]:
    """Run audit_universe on all 22 ledgers; summarise coverage of the two universal axes."""
    n = 0
    immune_present = 0
    sanctuary_present = 0
    complete = 0
    gap_immune = 0
    gap_sanctuary = 0
    for disease in ESCAPE_REGISTRY:
        fn = ESCAPE_REGISTRY[disease][0]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ledger = fn()
        audit = audit_universe(ledger)
        n += 1
        axes = set(audit["ledger_axes"])
        immune_present += "immune" in axes
        sanctuary_present += "sanctuary" in axes
        complete += bool(audit["complete_against_taxonomy"])
        for gap in audit["new_gaps"]:
            gap_immune += gap["axis"] == "immune"
            gap_sanctuary += gap["axis"] == "sanctuary"
    return {
        "n_diseases": n,
        "immune_axis_present": immune_present,
        "sanctuary_axis_present": sanctuary_present,
        "complete_against_taxonomy": complete,
        "new_gap_on_immune": gap_immune,
        "new_gap_on_sanctuary": gap_sanctuary,
        "universal_axes_are_not_an_enumeration_artifact": (
            immune_present == n and sanctuary_present == n and gap_immune == 0 and gap_sanctuary == 0
        ),
    }


def the_universal_axes_map_to_named_entries() -> dict[str, tuple[dict[str, str], ...]]:
    """Map each universal axis to its external-taxonomy candidate entries (tag, name, source)."""
    out: dict[str, tuple[dict[str, str], ...]] = {}
    for axis in _UNIVERSAL_AXIS_NAMES:
        entries = tuple(
            {"tag": c.tag, "name": c.name, "source": c.source}
            for c in EXTERNAL_TAXONOMY
            if c.axis == axis
        )
        if not entries:
            raise AssertionError(f"universal axis {axis!r} has no entry in EXTERNAL_TAXONOMY; re-examine 267")
        out[axis] = entries
    return out


def the_sanctuary_axis_is_doubly_grounded() -> dict[str, object]:
    """Sanctuary maps to both a Hanahan hallmark and a Holohan resistance category; immune to one hallmark."""
    mapped = the_universal_axes_map_to_named_entries()
    sanctuary_sources = {e["source"].split(":")[0] for e in mapped["sanctuary"]}
    immune_sources = {e["source"].split(":")[0] for e in mapped["immune"]}
    return {
        "sanctuary_sources": sorted(sanctuary_sources),
        "immune_sources": sorted(immune_sources),
        "sanctuary_is_hallmark_and_resistance": (
            any("Hanahan" in s for s in sanctuary_sources)
            and any(s in ("Holohan2013", "Vasan2019") for s in sanctuary_sources)
        ),
        "immune_is_a_single_hallmark": (
            len(mapped["immune"]) == 1 and any("Hanahan" in s for s in immune_sources)
        ),
    }


def the_grounding_claim() -> Claim:
    """The claim: the two universal axes are enumerated everywhere and named in the external taxonomy."""
    audit = the_independent_audit_across_the_atlas()
    doubly = the_sanctuary_axis_is_doubly_grounded()
    return Claim(
        name="the two universal axes survive independent reconstruction from the named external taxonomy",
        statement=(
            "Running the independent audit (audit_universe against EXTERNAL_TAXONOMY = Hanahan 2022 "
            "hallmarks + Holohan 2013 / Vasan 2019 resistance categories) across all "
            f"{audit['n_diseases']} ledgers, the immune and sanctuary axes are enumerated in every disease "
            f"({audit['immune_axis_present']}/{audit['n_diseases']} and "
            f"{audit['sanctuary_axis_present']}/{audit['n_diseases']}) with "
            f"complete_against_taxonomy for {audit['complete_against_taxonomy']}/{audit['n_diseases']} and "
            "zero NEW_GAP on either axis, so report 261's universal-axis finding is not an enumeration "
            "artifact. Both axes map to named taxonomy entries -- immune to H7 'avoiding immune "
            "destruction', sanctuary to H6 'invasion & metastasis / sanctuary seeding' and R7 "
            "'pharmacological sanctuary'. Sanctuary is doubly grounded (a Hanahan hallmark and a Holohan "
            f"resistance category: {doubly['sanctuary_is_hallmark_and_resistance']}); immune is a single "
            f"core hallmark ({doubly['immune_is_a_single_hallmark']}). The universal blockers are the "
            "canonical escape categories an external taxonomy names, independently of the 10-route scheme."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 267 by running audit.audit_universe (EXTERNAL_TAXONOMY: Hanahan2022 "
                "hallmarks + Holohan2013/Vasan2019 resistance) across all 22 registry ledgers live and "
                "mapping the two universal axes to their taxonomy candidate entries"
            ),
            note=(
                "An independent-reconstruction robustness check reusing the platform's external-taxonomy "
                "audit; corroborates report 261, adds no new measurement, sets no numeric bound, moves no "
                "route."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the external taxonomy is the named Hanahan2022/Holohan2013/Vasan2019 set encoded in "
                "audit.EXTERNAL_TAXONOMY; a different taxonomy could draw the axis boundaries differently"),
                ("that 'grounded' means the axis matches a named taxonomy entry by mechanism/axis, as "
                "audit_universe matches; it is corroboration of the enumeration, not a new closure"),
            ),
        ),
        tags=("report-267", "robustness", "external-taxonomy", "universal-axes", "independent-audit"),
    )


def what_this_taxonomy_grounding_does_not_establish() -> tuple[str, ...]:
    """Limits of the grounding, stated before anything is read out of it."""
    return (
        ("That any universal axis is closed. The grounding corroborates that the two axes are real and "
        "canonical; it says nothing about closing them and moves no route."),
        ("That the taxonomy is the only valid one. The axes are matched against the named "
        "Hanahan2022/Holohan2013/Vasan2019 set; a different external taxonomy could partition escape "
        "categories differently and change which axes count as universal."),
        ("That 'complete_against_taxonomy' means the ledgers are biologically complete. It means every "
        "taxonomy axis is enumerated somewhere in each ledger, not that each is closed or exhaustively "
        "detailed."),
        ("That the grounding is a new measurement. It reuses audit_universe over existing ledgers and the "
        "committed EXTERNAL_TAXONOMY; it introduces no new biological value and re-cites no PMID."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_taxonomy_grounding() -> dict[str, object]:
    """The decision: the two universal axes are enumerated everywhere and named in the external taxonomy."""
    audit = the_independent_audit_across_the_atlas()
    doubly = the_sanctuary_axis_is_doubly_grounded()
    return {
        "n_diseases": audit["n_diseases"],
        "not_an_enumeration_artifact": audit["universal_axes_are_not_an_enumeration_artifact"],
        "complete_against_taxonomy": audit["complete_against_taxonomy"],
        "sanctuary_is_doubly_grounded": doubly["sanctuary_is_hallmark_and_resistance"],
        "immune_is_a_single_hallmark": doubly["immune_is_a_single_hallmark"],
        "route_moved": False,
    }
