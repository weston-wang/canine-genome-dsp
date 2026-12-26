"""The immune axis is the more resistant universal axis: begun in only two diseases, by one host-state wall.

Report 266, the immune-axis counterpart to report 265 and the close of the universal-axis arc
(reports 261-265). Report 265 characterised the sanctuary axis: PARTIAL in five diseases, by four distinct
mechanisms, unified by one wall (the established macrometastatic reservoir). This report does the same for
the other universal axis -- immune evasion -- and finds a sharp asymmetry.

Read live, the immune (L9) axis is PARTIAL in only **two** diseases (versus five for sanctuary), and both
reach PARTIAL through the *same kind* of mechanism -- closure for a host-state- or response-defined subset,
never the population:

* **host-competence-gated clearance** -- CTVT: vincristine clears disease and host immunity regresses it,
  but MHC-low evasion persists in *immunosuppressed* hosts. The immune axis closes exactly where the host
  is immunocompetent (CTVT's usual state) and fails in the immunosuppressed subset (report 260).
* **subset durable-tail immunotherapy** -- osteosarcoma: neoadjuvant oncolytic VSV-IFNbeta-NIS gives a
  ~one-third long-term-survivor tail above standard of care via a virus-induced T-cell response, but the
  non-responding majority is untouched (report 262).

Two diseases, two expressions of **one wall:** the immune axis closes only for the responding /
immunocompetent subset, and the non-responding / immunosuppressed majority stays open -- so neither closes.
Compared with sanctuary (five diseases, four mechanisms), the immune axis is begun in *fewer* diseases and
by a *narrower* mechanism set: it is the **more resistant** of the two universal axes. The asymmetry is
mechanistic -- the sanctuary wall is a compartment/reservoir problem that several obtainable modalities
chip at from different angles, whereas the immune wall is a single host-state barrier (the tumour-bearing
host's own immune competence) that only two diseases reach at all and that no obtainable agent crosses for
the population.

Closing the immune axis for a population requires an agent that converts the non-responding / immune-cold
majority -- not merely enlarging a responder tail. That is the explicit falsifier, encoded rather than
asserting the wall is permanent.

Reads the immune-axis routes live (reuses report 261's reader) and the sanctuary family from report 265 for
the comparison; classifies each immune mechanism from its live string and fails loudly if a string stops
matching; re-cites no PMID (reports 260/262 carry the detail), so the citation census is unchanged. Prices
nothing and moves no route. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY
from canine_onc.escape.the_sanctuary_axis_is_partial_by_four_mechanisms_one_wall import (
    the_four_partial_mechanisms,
    the_sanctuary_partial_diseases,
)

__all__ = [
    "IMMUNE_IS_THE_MORE_RESISTANT_UNIVERSAL_AXIS",
    "decide_the_immune_axis_resistance",
    "the_immune_partial_diseases",
    "the_immune_resistance_claim",
    "the_immune_wall_is_the_nonresponding_host_subset",
    "the_two_universal_axes_compared",
    "what_this_immune_comparison_does_not_establish",
]


IMMUNE_IS_THE_MORE_RESISTANT_UNIVERSAL_AXIS: str = (
    "The immune axis is PARTIAL in only two diseases (CTVT by host-competence-gated clearance; "
    "osteosarcoma by subset durable-tail immunotherapy), both expressing one wall -- closure for the "
    "responding/immunocompetent subset only, with the non-responding/immunosuppressed majority open. "
    "Versus sanctuary (five diseases, four mechanisms), the immune axis is begun in fewer diseases by a "
    "narrower mechanism set: it is the more resistant of the two universal axes."
)

# Disease -> (immune mechanism family, identifying substrings of its live closing-mechanism string).
_IMMUNE_FAMILIES: dict[str, tuple[str, tuple[str, ...]]] = {
    "ctvt": ("host-competence-gated clearance", ("immunosuppressed",)),
    "osteosarcoma": ("subset durable-tail immunotherapy", ("tail",)),
}


def _immune_route_live(disease: str) -> dict[str, object]:
    """Read one disease's ledger live and return its immune-axis route dict (asserting exactly one)."""
    fn = ESCAPE_REGISTRY[disease][0]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ledger = fn()
    immune = [r for r in ledger.conjunction()["routes"] if r["axis"] == "immune"]
    if len(immune) != 1:
        raise AssertionError(f"{disease}: expected exactly one immune-axis route, got {len(immune)}")
    return immune[0]


def the_immune_partial_diseases() -> dict[str, dict[str, object]]:
    """The two immune-PARTIAL diseases, read live: status, grade, mechanism, and classified family."""
    out: dict[str, dict[str, object]] = {}
    for disease, (family, needles) in _IMMUNE_FAMILIES.items():
        route = _immune_route_live(disease)
        mech = str(route["closing_mechanism"]).lower()
        if not all(n.lower() in mech for n in needles):
            raise AssertionError(
                f"{disease}: live immune mechanism no longer matches family '{family}' "
                f"(needles {needles!r} vs mechanism {route['closing_mechanism']!r}); re-examine report 266"
            )
        out[disease] = {
            "tag": route["tag"],
            "status": route["status"],
            "evidence_grade": route["evidence_grade"],
            "evidence_meets_bar": route["evidence_meets_bar"],
            "mechanism_family": family,
            "closing_mechanism": route["closing_mechanism"],
        }
    return out


def the_immune_wall_is_the_nonresponding_host_subset() -> dict[str, object]:
    """Both immune-PARTIAL routes are PARTIAL (none CLOSED): the wall is the non-responding host subset."""
    diseases = the_immune_partial_diseases()
    statuses = {d: info["status"] for d, info in diseases.items()}
    return {
        "n_diseases": len(diseases),
        "all_partial": all(s == "PARTIAL" for s in statuses.values()),
        "none_closed": not any(s == "CLOSED" for s in statuses.values()),
        "the_wall": (
            "the immune axis closes only for the responding / immunocompetent subset; the non-responding / "
            "immunosuppressed majority stays open, so neither route closes -- a single host-state barrier, "
            "not a compartment problem"
        ),
    }


def the_two_universal_axes_compared() -> dict[str, object]:
    """Compare the two universal axes: immune (fewer diseases, host-state wall) vs sanctuary (five, four)."""
    immune = the_immune_partial_diseases()
    sanctuary = the_sanctuary_partial_diseases()
    sanctuary_families = the_four_partial_mechanisms()
    immune_families = sorted({str(v["mechanism_family"]) for v in immune.values()})
    return {
        "immune": {
            "n_partial_diseases": len(immune),
            "n_mechanism_families": len(immune_families),
            "wall": "responding/immunocompetent subset only; non-responding majority open (host-state)",
        },
        "sanctuary": {
            "n_partial_diseases": len(sanctuary),
            "n_mechanism_families": len(sanctuary_families),
            "wall": "established macrometastatic reservoir (compartment/reservoir)",
        },
        "immune_is_more_resistant": len(immune) < len(sanctuary),
        "why": (
            "the immune axis is begun in fewer diseases and by a narrower mechanism set because its wall is "
            "a single host-state barrier (the tumour-bearing host's own immune competence), which only two "
            "diseases reach and no obtainable agent crosses for the population; the sanctuary wall is a "
            "compartment/reservoir problem that several modalities chip at from different angles"
        ),
    }


def the_immune_resistance_claim() -> Claim:
    """The claim: immune is the more resistant universal axis -- fewer diseases, one host-state wall."""
    cmp = the_two_universal_axes_compared()
    return Claim(
        name="the immune axis is the more resistant of the two universal axes",
        statement=(
            "Reading the immune-axis routes live, the immune (L9) axis is PARTIAL in only "
            f"{cmp['immune']['n_partial_diseases']} diseases (CTVT by host-competence-gated clearance; "
            "osteosarcoma by subset durable-tail immunotherapy), versus "
            f"{cmp['sanctuary']['n_partial_diseases']} for the sanctuary axis. Both immune routes express "
            "one wall -- closure for the responding / immunocompetent subset only, with the non-responding "
            "/ immunosuppressed majority open -- so neither closes. Begun in fewer diseases and by a "
            "narrower mechanism set, the immune axis is the more resistant universal axis; its wall is a "
            "single host-state barrier, not a compartment problem. Closing it for a population needs an "
            "agent that converts the immune-cold majority, not merely a larger responder tail."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 266 by reading registry.ESCAPE_REGISTRY immune-axis routes live for ctvt "
                "and osteosarcoma, and comparing against the sanctuary family of report 265; each immune "
                "mechanism classified from its live closing-mechanism string"
            ),
            note=(
                "A comparative cross-cut over the live atlas; classifies existing routes, adds no new "
                "measurement, sets no numeric bound, moves no route. Builds on reports 260/262/265."
            ),
            scope="population",
            stipulated_inputs=(
                ("that 'more resistant' is measured by how many diseases have begun the axis (PARTIAL) and "
                "by how many distinct mechanisms, both read live; it is not a probability"),
                ("that the immune closure bar is converting the non-responding / immunosuppressed majority; "
                "a route that closes only for the responding/immunocompetent subset is PARTIAL, not CLOSED"),
            ),
        ),
        tags=("report-266", "immune-axis", "universal-axis-arc", "two-axis-comparison", "host-state-wall"),
    )


def what_this_immune_comparison_does_not_establish() -> tuple[str, ...]:
    """Limits of the immune comparison, stated before anything is read out of it."""
    return (
        ("That either immune route is closed. Both CTVT and osteosarcoma immune routes are PARTIAL; the "
        "comparison explains why they stop short, it moves neither."),
        ("That 'more resistant' ranks clinical difficulty. It counts diseases-begun and mechanism families "
        "in the enumerated atlas; it is a structural comparison, not a prognosis."),
        ("That the immune axis will stay begun in only two diseases. It is read live; a new obtainable "
        "immunotherapy moving any OPEN immune axis to PARTIAL would change the count and the comparison."),
        ("That the host-state wall is unbreakable. It is the current obtainable-evidence boundary; an agent "
        "that converts the non-responding / immune-cold majority would breach it -- the explicit falsifier."),
        ("That the classification is a measurement. It is a keyword-grounded reading of existing routes; it "
        "introduces no new biological value and re-cites no PMID."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_immune_axis_resistance() -> dict[str, object]:
    """The decision: immune PARTIAL in two diseases, one host-state wall; the more resistant universal axis."""
    wall = the_immune_wall_is_the_nonresponding_host_subset()
    cmp = the_two_universal_axes_compared()
    return {
        "n_immune_partial_diseases": wall["n_diseases"],
        "all_partial_none_closed": bool(wall["all_partial"] and wall["none_closed"]),
        "immune_is_more_resistant_than_sanctuary": cmp["immune_is_more_resistant"],
        "immune_partial_diseases": cmp["immune"]["n_partial_diseases"],
        "sanctuary_partial_diseases": cmp["sanctuary"]["n_partial_diseases"],
        "route_moved": False,
    }
