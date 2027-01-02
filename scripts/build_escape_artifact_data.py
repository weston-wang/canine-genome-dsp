"""Regenerate the two datasets behind the public escape-closure report.

The report at https://claude.ai/artifact/6TpJfiQNPS9kkvXCfAqEcd reads two JSON files:

* ``routes.json``  -- one row per (cancer, programme, route), the whole enumerated
  escape universe with its verdict and the evidence behind it;
* ``forward.json`` -- one row per cancer, its open routes bucketed by how far a
  forward arm reaches, and the routes that block it outright.

Both are derived entirely from ``canine_onc.escape.registry``, which is the owner of
the verdicts: reading the ``*_escapes`` modules directly understates closures, because
the registry applies the program-composition wrappers on top.

Run::

    PYTHONPATH=src python3 scripts/build_escape_artifact_data.py --out-dir /tmp/artifact

then upload the two files as artifact assets and point the datasets at them.

Limitations: this writes a snapshot. It carries no closure argument of its own and
decides nothing -- every status and every forward grade is read from the package.
"""

from __future__ import annotations

import argparse
import importlib
import json
import pathlib

#: Plain-English name for each escape axis, for readers who are not oncologists.
#:
#: This is a LABELLING of the existing taxonomy, not a new judgement: the axis set is owned by
#: the route modules and this dict only renames each one. It is exhaustive by test -- a new axis
#: with no entry here fails ``test_report_478_every_axis_has_a_plain_english_name`` rather than
#: silently rendering as a bare identifier. Nothing here restates a mechanism, because
#: paraphrasing a cited measurement into plainer words is how a claim drifts from its source.
PLAIN_AXIS: dict[str, str] = {
    "pharmacokinetic": "The drug never arrives",
    "target": "The target changes or disappears",
    "bypass": "The tumour reroutes around the block",
    "apoptosis": "The cell refuses to die",
    "phenotypic": "The cell changes what it is",
    "sanctuary": "Somewhere the treatment cannot reach",
    "heterogeneity": "The cells are not all alike",
    "microenvironment": "The neighbourhood shields the tumour",
    "immune": "The tumour hides from the immune system",
    "metabolic": "The cell rewires its fuel supply",
    "competing_mortality": "Something else takes the dog first",
    "detection": "We cannot see it in time",
    "endpoint": "We are measuring the wrong thing",
    "germline": "It is written in the breed's DNA",
    "iatrogenic": "The treatment itself does harm",
    "mechanical": "A physical structure gives way",
    "paraneoplastic": "The tumour poisons the body from a distance",
}

#: Plain-English reading of each closure status.
PLAIN_STATUS: dict[str, str] = {
    "CLOSED": "Shut",
    "PARTIAL": "Partly shut",
    "OPEN": "Still open",
}

#: Plain-English reading of how far the forward arm for a route reaches.
PLAIN_ARM: dict[str, str] = {
    "closable_now": "Could be given today",
    "real_path": "Buildable, not yet available",
    "speculative": "Named, but nothing to build on",
    "no_path": "Nothing pointed at it",
    "none": "No arm recorded",
}


def _arm_grades() -> dict[str, dict[str, str]]:
    """disease -> route tag -> forward-arm grade, from the forward table (its owner)."""
    from canine_onc.escape.the_forward_paths_cover_every_disease import (
        every_disease_forward_table,
    )

    out: dict[str, dict[str, str]] = {}
    for disease, buckets in every_disease_forward_table()["rows"].items():
        per_tag: dict[str, str] = {}
        for grade in ("closable_now", "real_path", "speculative", "no_path"):
            for tag in buckets.get(grade, ()):
                per_tag[tag] = grade
        out[disease] = per_tag
    return out


def _harm_by_route() -> dict[tuple[str, int, str], dict[str, object]]:
    """Report 479's treatment-harm row for each open route, keyed (disease, programme, tag).

    Read from the harm table rather than recomputed, so the page cannot disagree with the module.
    """
    from canine_onc.escape.the_cure_is_priced_for_every_open_route import open_route_harm_table

    return {
        (str(r["disease"]), int(r["programme_index"]), str(r["tag"])): r
        for r in open_route_harm_table()["rows"]
    }


def route_rows() -> list[dict[str, object]]:
    """Every enumerated route, one row per cancer x programme x route."""
    from canine_onc.escape import registry

    arms = _arm_grades()
    harm = _harm_by_route()
    rows: list[dict[str, object]] = []
    for disease in sorted(registry.available_cancers()):
        for index, led in enumerate(registry.ledgers_for(disease)):
            for closure in led.closures:
                evidence = closure.evidence
                cost = harm.get((disease, index, closure.route.tag))
                rows.append(
                    {
                        "disease": disease,
                        "cancer": disease,
                        "program": led.program,
                        "tag": closure.route.tag,
                        "axis": closure.route.axis,
                        "route": closure.route.name,
                        "mechanism": closure.route.mechanism,
                        "status": closure.status.name.capitalize(),
                        "closing_mechanism": closure.closing_mechanism,
                        "evidence_grade": (
                            evidence.provenance.grade.name if evidence else None
                        ),
                        "evidence_source": (
                            evidence.provenance.source if evidence else None
                        ),
                        # Kept for the report's own history: every universe is now
                        # disease-specific, so this is False for every row. The field
                        # stays so the page can still say the template is gone.
                        "templated": False,
                        # Plain-English labels, so the report reads without a glossary.
                        # Each is a lookup on a field owned elsewhere, never a paraphrase
                        # of a mechanism or of a cited measurement.
                        "plain_axis": PLAIN_AXIS[closure.route.axis],
                        "plain_status": PLAIN_STATUS[closure.status.name],
                        # Report 479: what the treatment that would close this route costs.
                        # None for a route that is not open, and for an open route whose
                        # programme contains a modality with no published canine rate -- the
                        # page must show "not known" there, never a small number.
                        "treatment_mortality": (
                            cost["treatment_mortality"] if cost else None
                        ),
                        "harm_undetermined_because": (
                            ", ".join(
                                list(cost["unpriced"]) + list(cost["blocking_organs"])
                            )
                            or None
                        )
                        if cost and not cost["determined"]
                        else None,
                        "break_even_tail_days": (
                            cost["break_even_tail_days"] if cost else None
                        ),
                        "lethal_window_days": cost["lethal_window_days"] if cost else None,
                        "needs_repeat_anaesthesia": bool(cost["has_radiotherapy"])
                        if cost
                        else False,
                        "arm": arms.get(disease, {}).get(closure.route.tag, "none"),
                        "plain_arm": PLAIN_ARM[
                            arms.get(disease, {}).get(closure.route.tag, "none")
                        ],
                    }
                )
    return rows


def forward_rows(routes: list[dict[str, object]]) -> list[dict[str, object]]:
    """Per cancer: its forward arms by grade, and the routes nothing addresses."""
    from canine_onc.escape import registry
    from canine_onc.escape.the_forward_paths_cover_every_disease import (
        every_disease_forward_table,
    )

    table = every_disease_forward_table()
    buckets_by_disease = table["rows"]
    not_durable = set(table["not_durable_even_aggressively"])

    by_tag = {(r["disease"], r["tag"]): r for r in routes}
    out: list[dict[str, object]] = []
    for disease in sorted(registry.available_cancers()):
        # Confirm the module exists; the table is the owner of the grading.
        with_module = True
        try:
            importlib.import_module(
                f"canine_onc.escape.the_{disease}_open_routes_have_aggressive_closure_paths"
            )
        except ModuleNotFoundError:
            with_module = False
        buckets = buckets_by_disease.get(disease, {})
        blocking = []
        for tag in list(buckets.get("speculative", ())) + list(buckets.get("no_path", ())):
            route = by_tag.get((disease, tag))
            if route is not None:
                blocking.append(
                    {"tag": tag, "axis": route["axis"], "route": route["route"]}
                )
        out.append(
            {
                "disease": disease,
                "cancer": disease,
                "has_forward_module": with_module,
                "closable_now": sorted(buckets.get("closable_now", ())),
                "real_path": sorted(buckets.get("real_path", ())),
                "speculative": sorted(buckets.get("speculative", ())),
                "no_path": sorted(buckets.get("no_path", ())),
                "n_closable_now": len(buckets.get("closable_now", ())),
                "n_real_path": len(buckets.get("real_path", ())),
                "n_speculative": len(buckets.get("speculative", ())),
                "blocking_routes": blocking,
                "durable_if_every_real_path_delivered": disease not in not_durable,
                # No cancer in this package is durable under today's standard of care.
                "durable_today": False,
            }
        )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", required=True, help="directory to write the JSON into")
    args = parser.parse_args()

    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    routes = route_rows()
    forward = forward_rows(routes)
    (out / "routes.json").write_text(json.dumps(routes, indent=0), encoding="utf-8")
    (out / "forward.json").write_text(json.dumps(forward, indent=0), encoding="utf-8")

    n_blocked = sum(1 for f in forward if f["blocking_routes"])
    print(f"routes.json  {len(routes)} rows")
    print(f"forward.json {len(forward)} rows, {n_blocked} cancers with a blocking route")


if __name__ == "__main__":
    main()
