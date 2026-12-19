"""Command-line entry point for the canine oncology combination platform.

    canine-onc catalog       # validate DATA_CATALOG.json + THERAPY_CATALOG.json
    canine-onc cancers       # list common+uncommon cancers; audit therapy coverage
    canine-onc combos        # Pareto-rank lymphoma pairwise combinations
    canine-onc synergy-demo  # synthetic synergy-metric recovery (software check)
    canine-onc escape        # escape-closure conjunction (never odds) + audits

All quantitative outputs are unvalidated computational hypotheses, not clinical
recommendations. See VALIDATION.md and LIMITATIONS.md.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from canine_onc import cancers as cancer_registry
from canine_onc import catalog as cat
from canine_onc import lymphoma, synergy
from canine_onc.combination import CombinationDiscoveryEngine
from canine_onc.synergy import HillCurve


def _cmd_catalog(args: argparse.Namespace) -> int:
    data = cat._load(args.data)
    therapy = cat._load(args.therapy)
    dp = cat.validate_data_catalog(data)
    tp = cat.validate_therapy_catalog(therapy)
    print(f"DATA_CATALOG  v{data.get('version')}: {len(data.get('datasets', []))} datasets, "
          f"{'OK' if not dp else str(len(dp)) + ' problems'}")
    for p in dp:
        print("  -", p)
    print(f"THERAPY_CATALOG v{therapy.get('version')}: {len(therapy.get('therapies', []))} "
          f"therapies, {'OK' if not tp else str(len(tp)) + ' problems'}")
    for p in tp:
        print("  -", p)
    return 1 if (dp or tp) else 0


def _cmd_cancers(args: argparse.Namespace) -> int:
    profiles = cancer_registry.cancer_profiles(args.cancers)
    therapy = cat.load_therapy_catalog(args.therapy)
    known_drugs = {t["name"] for t in therapy["therapies"]}

    common = [p for p in profiles if p.category == "common"]
    uncommon = [p for p in profiles if p.category == "uncommon"]
    print(f"Canine cancer registry v{cancer_registry.load_cancer_catalog(args.cancers)['version']}: "
          f"{len(profiles)} cancers ({len(common)} common, {len(uncommon)} uncommon)\n")

    for group, title in [(common, "COMMON"), (uncommon, "UNCOMMON")]:
        print(f"== {title} ==")
        for p in group:
            drivers = ", ".join(sorted({a.gene for a in p.recurrent_alterations})[:5])
            exp = sum(1 for a in p.recurrent_alterations if a.evidence_level == "experimental")
            print(f"  {p.name}")
            print(f"      drivers: {drivers}  ({exp} PMID-backed)")
            print(f"      SOC: {p.standard_of_care.name} "
                  f"[{', '.join(p.standard_of_care.modalities)}]")
        print()

    # therapy-coverage audit: do named drugs resolve in THERAPY_CATALOG?
    missing: dict[str, set[str]] = {}
    for p in profiles:
        named = set(p.candidate_targeted_therapies) | set(p.standard_of_care.agents)
        unresolved = {d for d in named if d and d not in known_drugs}
        if unresolved:
            missing[p.cancer_id] = unresolved
    total_named = sum(
        len(set(p.candidate_targeted_therapies) | set(p.standard_of_care.agents)) for p in profiles
    )
    total_missing = sum(len(v) for v in missing.values())
    print(f"Therapy-coverage audit: {total_named - total_missing}/{total_named} named drug slots "
          f"resolve in THERAPY_CATALOG.")
    for cid, drugs in sorted(missing.items()):
        print(f"  not-yet-catalogued for {cid}: {sorted(drugs)}")
    return 0


def _build_engine(therapy_path: str) -> CombinationDiscoveryEngine:
    therapy = cat.load_therapy_catalog(therapy_path)
    profiles = cat.therapy_catalog_to_profiles(therapy)
    network = lymphoma.druggable_network()
    known = {lymphoma.CHOP.name: lymphoma.CHOP.agents}
    return CombinationDiscoveryEngine(
        drugs=profiles,
        network=network,
        driver_pathways=lymphoma.pathway_membership_with_drug_targets(),
        known_protocols=known,
    )


def _cmd_combos(args: argparse.Namespace) -> int:
    engine = _build_engine(args.therapy)
    candidates, result = engine.rank()
    front0 = set(result.fronts[0])
    novel = engine.novel_frontier()

    print(f"Pairwise combinations evaluated: {len(candidates)}")
    print(f"Pareto front (front 0): {len(front0)} combinations\n")
    print("Rank  A x B                                   compl  cover  evid  tox  unc  note")
    for pos, i in enumerate(result.order[: args.top], 1):
        c = candidates[i]
        o = c.objectives
        note = f"reproduces {c.reproduces_protocol}" if c.reproduces_protocol else "NOVEL" \
            if i in front0 else ""
        print(f"{pos:>4}  {c.drug_a:>18} x {c.drug_b:<18} "
              f"{o['mechanistic_complementarity']:.2f}  {o['pathway_coverage']:.2f}  "
              f"{o['evidence_quality']:.2f}  {o['overlapping_toxicity']:.2f}  "
              f"{o['uncertainty']:.2f}  {note}")

    print(f"\nNovel Pareto-front hypotheses (not in CHOP): {len(novel)}")
    for c in novel:
        print(f"  - {c.drug_a} + {c.drug_b}")

    if args.out:
        out = {
            "candidates": [
                {"drug_a": c.drug_a, "drug_b": c.drug_b, "objectives": c.objectives,
                 "reproduces_protocol": c.reproduces_protocol,
                 "pareto_rank": int(result.rank[i])}
                for i, c in enumerate(candidates)
            ],
            "pareto_front_size": len(front0),
            "novel_frontier": [f"{c.drug_a}+{c.drug_b}" for c in novel],
        }
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(json.dumps(out, indent=2))
        print(f"\nWrote {args.out}")
    return 0


def _cmd_synergy_demo(args: argparse.Namespace) -> int:
    ca = HillCurve(ec50=2.0, hill=1.5)
    cb = HillCurve(ec50=3.0, hill=2.0)
    da = np.array([0.0, 1, 2, 4, 8.0])
    db = np.array([0.0, 1, 3, 9.0])
    print("Injected    ZIP-score  label")
    for inter, truth in [(0.6, "synergy"), (0.0, "additive"), (-0.6, "antagonism")]:
        resp = synergy.synthetic_dose_matrix(ca, cb, da, db, interaction=inter, seed=0)
        out = synergy.zip_delta_score(da, db, resp)
        label = synergy.classify(out["score"], "excess", tol=0.5)
        ok = "OK" if label == truth else "MISMATCH"
        print(f"{truth:>10}  {out['score']:>8.2f}  {label}  [{ok}]")
    return 0


def _print_ledger(led, verbose: bool) -> None:
    conj = led.conjunction()
    print(f"\n{led.program}")
    print(f"  VERDICT: {conj['verdict']}  "
          f"({conj['n_closed']}/{conj['n_routes']} routes closed; decidable, not odds)")
    if conj["open_routes"]:
        print(f"  OPEN routes : {', '.join(conj['open_routes'])}")
    if conj["partial_routes"]:
        pr = ", ".join(f"{p['tag']}({';'.join(p['sites_open'])})" for p in conj["partial_routes"])
        print(f"  PARTIAL     : {pr}")
    if verbose:
        for r in conj["routes"]:
            grade = r["evidence_grade"] or "-"
            print(f"    [{r['status']:>7}] {r['tag']:<4} {r['name']}  "
                  f"axis={r['axis']} grade={grade}")


def _escape_one_cancer(cancer: str, verbose: bool) -> int:
    from canine_onc.escape import (
        audit_universe,
        candidate_margin_checks,
        ledgers_for,
    )

    try:
        ledgers = ledgers_for(cancer)
    except KeyError as exc:
        print(str(exc).capitalize())
        return 2

    title = ledgers[0].cancer
    print("=" * 78)
    print(f"ESCAPE-CLOSURE CONJUNCTION -- {title}")
    print("A program holds IFF every escape route is CLOSED. A single OPEN or PARTIAL")
    print("route makes the conjunction OPEN. This is a decidable verdict, never a probability.")
    print("Method ported from claude/canine-hs-analysis-graft. See docs/CANINE_ONC_ESCAPE_STATUS.md.")
    print("=" * 78)

    for led in ledgers:
        _print_ledger(led, verbose)

    print("\n" + "-" * 78)
    print("INDEPENDENT AUDIT (universe rebuilt from an EXTERNAL taxonomy):")
    rep = audit_universe(ledgers[-1])
    print(f"  taxonomy: {rep['taxonomy']}")
    print(f"  ledger axes: {', '.join(rep['ledger_axes'])}")
    if rep["complete_against_taxonomy"]:
        print("  complete against this taxonomy: YES (no new axis demanded). "
              "Completeness is only against the NAMED taxonomy; a different one may add axes.")
    else:
        print(f"  NEW GAPS: {[g['tag'] + ':' + g['axis'] for g in rep['new_gaps']]}")

    # the derived kill-vs-bar margin layer is lymphoma-only for now (only there is a
    # growth bar and a branch-derived kill rate anchored).
    if any("lymphoma" in led.cancer for led in ledgers):
        print("\n" + "-" * 78)
        print("DERIVED KILL-vs-BAR MARGINS (closure decided by arithmetic, not assertion):")
        for m in candidate_margin_checks():
            verdict = "clears bar" if m.clears_bar else "does NOT clear bar"
            print(f"  {m.agent:<22} kill {m.kill_rate_per_day:.3f}/day  "
                  f"vs bar {m.bar.rate_per_day:.3f}/day  -> margin {m.margin_per_day:+.3f}/day  [{verdict}]")
        print("  NOTE: a positive margin on one axis is NOT a closed conjunction -- it says")
        print("  nothing about the CNS sanctuary or the persister duty-cycle (both still OPEN).")

    print("\n" + "-" * 78)
    print(f"HEADLINE (honest) for {title}:")
    any_closed = any(led.is_closed() for led in ledgers)
    if not any_closed:
        print("  no enumerated program closes the conjunction -- open escape routes remain")
        print("  (see OPEN/PARTIAL above). A durable response is NOT established with the")
        print("  enumerated obtainable agents; the open routes are the testable next targets.")
    else:
        print("  at least one program closes every route against the named taxonomy (see above).")
    return 0


def _cmd_escape(args: argparse.Namespace) -> int:
    from canine_onc.escape import available_cancers, methodological_ledger

    if args.cancer == "list":
        print("Cancers with an enumerated escape universe:")
        for c in available_cancers():
            print(f"  - {c}")
        print("\nOthers in CANCER_CATALOG are NOT yet enumerated (data-gated; never fabricated).")
        return 0

    targets = available_cancers() if args.cancer == "all" else [args.cancer]
    rc = 0
    for cancer in targets:
        rc = _escape_one_cancer(cancer, args.verbose) or rc

    # the methodological self-audit is about the platform, not a cancer: print once.
    print("\n" + "=" * 78)
    print("METHODOLOGICAL SELF-AUDIT (can the software look good without being good?):")
    _print_ledger(methodological_ledger(), args.verbose)
    return rc


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="canine-onc", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("catalog", help="validate catalogs")
    c.add_argument("--data", default="DATA_CATALOG.json")
    c.add_argument("--therapy", default="THERAPY_CATALOG.json")
    c.set_defaults(func=_cmd_catalog)

    c = sub.add_parser("cancers", help="list common+uncommon cancers; audit therapy coverage")
    c.add_argument("--cancers", default="CANCER_CATALOG.json")
    c.add_argument("--therapy", default="THERAPY_CATALOG.json")
    c.set_defaults(func=_cmd_cancers)

    c = sub.add_parser("combos", help="Pareto-rank pairwise combinations")
    c.add_argument("--therapy", default="THERAPY_CATALOG.json")
    c.add_argument("--top", type=int, default=15)
    c.add_argument("--out", default=None, help="write full ranking JSON here")
    c.set_defaults(func=_cmd_combos)

    c = sub.add_parser("synergy-demo", help="synthetic synergy recovery check")
    c.set_defaults(func=_cmd_synergy_demo)

    c = sub.add_parser("escape", help="escape-closure conjunction (never odds) + audits")
    c.add_argument("--cancer", default="lymphoma",
                   help="cancer to decide; 'list' shows enumerated cancers, 'all' runs every one")
    c.add_argument("--verbose", action="store_true", help="list every route and its grade")
    c.set_defaults(func=_cmd_escape)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
