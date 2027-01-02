#!/usr/bin/env python3
"""Reproducible Phase-1 canine-lymphoma experiments.

Runs two deterministic experiments and writes artifacts to ``results/``:

1. ``synergy_validation.json`` -- software validation that each synergy metric
   recovers the SIGN of an injected interaction on a SYNTHETIC dose matrix, and
   that the self-combination sham test is Loewe-additive (CI~1) while Bliss
   reports apparent synergy. This verifies the math; it is NOT biological
   validation (no canine data is involved).

2. ``lymphoma/combination_ranking.json`` -- Pareto ranking of pairwise
   combinations from THERAPY_CATALOG.json over the curated lymphoma network.
   Every row is an UNVALIDATED computational hypothesis.

Usage:  PYTHONPATH=src python3 scripts/run_phase1_lymphoma.py
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from canine_onc import catalog as cat
from canine_onc import lymphoma, synergy
from canine_onc.combination import CombinationDiscoveryEngine
from canine_onc.synergy import HillCurve

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def synergy_validation() -> dict:
    ca = HillCurve(ec50=2.0, hill=1.5)
    cb = HillCurve(ec50=3.0, hill=2.0)
    da = np.array([0.0, 1, 2, 4, 8.0])
    db = np.array([0.0, 1, 3, 9.0])

    recovery = []
    for inter, truth in [(0.6, "synergy"), (0.0, "additive"), (-0.6, "antagonism")]:
        resp = synergy.synthetic_dose_matrix(ca, cb, da, db, interaction=inter, seed=0)
        zip_out = synergy.zip_delta_score(da, db, resp)
        # Bliss/HSA excess at the most-informative interior cell
        i, j = 2, 2
        fa_a, fa_b = resp[i, 0], resp[0, j]
        bliss = float(synergy.bliss_excess(fa_a, fa_b, resp[i, j]))
        hsa = float(synergy.hsa_excess(fa_a, fa_b, resp[i, j]))
        recovery.append({
            "injected": truth,
            "zip_score": zip_out["score"],
            "zip_label": synergy.classify(zip_out["score"], "excess", tol=0.5),
            "bliss_excess_interior": bliss,
            "hsa_excess_interior": hsa,
        })

    # Sham self-combination: Loewe must be additive, Bliss apparently synergistic.
    c = HillCurve(ec50=2.0, hill=2.0)
    dose_each, total = 1.0, 2.0
    fa_combo = float(c.effect(total))
    fa_single = float(c.effect(dose_each))
    sham = {
        "loewe_CI": float(synergy.loewe_combination_index(c, c, dose_each, dose_each, fa_combo)),
        "bliss_excess": float(synergy.bliss_excess(fa_single, fa_single, fa_combo)),
        "interpretation": "Loewe CI~1 (correctly additive); Bliss>0 (shape-blind apparent synergy).",
    }
    return {"recovery": recovery, "sham_self_combination": sham}


def combination_ranking() -> dict:
    therapy = cat.load_therapy_catalog(ROOT / "THERAPY_CATALOG.json")
    profiles = cat.therapy_catalog_to_profiles(therapy)
    engine = CombinationDiscoveryEngine(
        drugs=profiles,
        network=lymphoma.druggable_network(),
        driver_pathways=lymphoma.pathway_membership_with_drug_targets(),
        known_protocols={lymphoma.CHOP.name: lymphoma.CHOP.agents},
    )
    candidates, result = engine.rank()
    front0 = set(result.fronts[0])
    novel = engine.novel_frontier()
    return {
        "n_pairs": len(candidates),
        "pareto_front_size": len(front0),
        "ranking": [
            {
                "rank_position": pos + 1,
                "drug_a": candidates[i].drug_a,
                "drug_b": candidates[i].drug_b,
                "pareto_front": int(result.rank[i]),
                "objectives": candidates[i].objectives,
                "reproduces_protocol": candidates[i].reproduces_protocol,
            }
            for pos, i in enumerate(result.order)
        ],
        "novel_frontier": [f"{c.drug_a}+{c.drug_b}" for c in novel],
        "disclaimer": "UNVALIDATED computational hypotheses; not clinical recommendations.",
    }


def main() -> None:
    (RESULTS / "lymphoma").mkdir(parents=True, exist_ok=True)
    sv = synergy_validation()
    (RESULTS / "synergy_validation.json").write_text(json.dumps(sv, indent=2))
    cr = combination_ranking()
    (RESULTS / "lymphoma" / "combination_ranking.json").write_text(json.dumps(cr, indent=2))
    print("synergy recovery:")
    for r in sv["recovery"]:
        print(f"  injected={r['injected']:>10}  zip={r['zip_score']:+.2f} ({r['zip_label']})"
              f"  bliss={r['bliss_excess_interior']:+.3f}")
    print(f"sham self-combination: Loewe CI={sv['sham_self_combination']['loewe_CI']:.3f}, "
          f"Bliss excess={sv['sham_self_combination']['bliss_excess']:+.3f}")
    print(f"combinations: {cr['n_pairs']} pairs, front0={cr['pareto_front_size']}, "
          f"novel={len(cr['novel_frontier'])}")
    print("wrote results/synergy_validation.json, results/lymphoma/combination_ranking.json")


if __name__ == "__main__":
    main()
