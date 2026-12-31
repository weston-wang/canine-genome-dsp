"""Emit the grouping data for the 22-disease map: groups, per-disease figures, overlap measures.

Run: PYTHONPATH=src python3 tools/map_groups.py > docs/platform_view/groups.json
Everything here is computed from the package; nothing is transcribed.
"""
import importlib
import itertools
import json
import re
import sys

from canine_onc.escape.registry import available_cancers, ledgers_for
from canine_onc.escape.simulation_derived_closure import growth_bar_for


def _module(name: str):
    full = f"canine_onc.escape.{name}"
    importlib.import_module(full)
    return sys.modules[full]


HARM = _module("the_decision_path_is_gated_on_harm")
VERD = _module("the_verdict_path_now_carries_the_arm")

SURG = re.compile(r"\b(excision|resection|lobectomy|ectomy|amputation|nodulectomy|surgery|surgical)\b", re.IGNORECASE)
RAD = re.compile(r"\b(radiotherap|radiation|stereotactic|fractionated|megavoltage|radioiodine|samarium)\b", re.IGNORECASE)


def _jaccard(a, b):
    A, B = set(a), set(b)
    return len(A & B) / len(A | B) if A | B else 0.0


def collect():
    out = {}
    for d in sorted(available_cancers()):
        routes, sites, programs = set(), set(), []
        status = {"CLOSED": 0, "PARTIAL": 0, "OPEN": 0}
        for ledger in ledgers_for(d):
            programs.append(ledger.program)
            for c in ledger.closures:
                routes.add(c.route.name.strip().lower())
                sites |= {s.strip().lower() for s in (c.sites_open or ())}
                status[c.status.name] += 1
        try:
            arms = sorted({a.name for a in VERD.wired_program_arms(d)})
        except (KeyError, LookupError, AttributeError, StopIteration):
            arms = []
        try:
            cov = HARM.arm_harm_coverage(d)
            priced, total = cov["arms_priced"], cov["arms_total"]
        except (KeyError, LookupError, AttributeError):
            priced = total = None
        first = programs[0] if programs else ""
        modality = "operation" if SURG.search(first) else ("radiotherapy" if RAD.search(first) else "drug")
        out[d] = {
            "bar": round(float(growth_bar_for(d)), 3),
            "routes": sorted(routes), "sites": sorted(sites), "programs": programs,
            "status": status, "arms": arms, "priced": priced, "arms_total": total,
            "modality": modality,
            "cns_site": any(re.search(r"cns|brain|lepto|intracran|spinal|csf", s) for s in sites),
        }
    return out


def group_of(rec):
    if rec["modality"] == "radiotherapy":
        return "radiotherapy"
    if rec["modality"] == "operation":
        return "operation"
    return "drug_fast" if rec["bar"] >= 0.09 else "drug_slow"


def main():
    D = collect()
    keys = sorted(D)
    pairs = list(itertools.combinations(keys, 2))
    shared_arms = set(D[keys[0]]["arms"])
    shared_routes = set(D[keys[0]]["routes"])
    for k in keys:
        shared_arms &= set(D[k]["arms"])
        shared_routes &= set(D[k]["routes"])
    overlap = {
        "pairs": len(pairs),
        "routes_mean": round(sum(_jaccard(D[a]["routes"], D[b]["routes"]) for a, b in pairs) / len(pairs), 3),
        "routes_max": round(max(_jaccard(D[a]["routes"], D[b]["routes"]) for a, b in pairs), 2),
        "routes_shared_by_all": len(shared_routes),
        "sites_mean": round(sum(_jaccard(D[a]["sites"], D[b]["sites"]) for a, b in pairs) / len(pairs), 3),
        "arms_mean": round(sum(_jaccard(D[a]["arms"], D[b]["arms"]) for a, b in pairs) / len(pairs), 3),
        "arms_shared_by_all": len(shared_arms),
    }
    groups = {}
    for k in keys:
        groups.setdefault(group_of(D[k]), []).append(k)
    print(json.dumps({"diseases": D, "overlap": overlap, "groups": groups,
                      "cns_open_count": sum(1 for k in keys if D[k]["cns_site"])},
                     indent=1, default=str))


if __name__ == "__main__":
    main()
