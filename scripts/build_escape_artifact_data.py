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


def route_rows() -> list[dict[str, object]]:
    """Every enumerated route, one row per cancer x programme x route."""
    from canine_onc.escape import registry

    rows: list[dict[str, object]] = []
    for disease in sorted(registry.available_cancers()):
        for led in registry.ledgers_for(disease):
            for closure in led.closures:
                evidence = closure.evidence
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
