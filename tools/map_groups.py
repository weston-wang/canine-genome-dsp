"""Emit the grouping data for the 22-disease map: groups, per-disease figures, overlap measures.

Run: PYTHONPATH=src python3 tools/map_groups.py > docs/platform_view/groups.json
Everything here is computed from the package; nothing is transcribed.
"""
import importlib
import itertools
import json
import re
import subprocess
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


# Lines of work, with the organ label each line is known by. THIS IS THE ONE DECLARED TABLE
# feeding the page: the package knows nothing about branches or threads, so the state cannot be
# computed. The branch column beside it IS read from git, so a declaration that has gone stale
# shows as a mismatch on the page rather than passing silently.
#   built       = the line has its own branch, its own escape ledger and a computed verdict
#   in_progress = a line has been started and HAS NO VERDICT OF ANY KIND
LINES = {
    "lymphoma": ("Lymph Node", "built"),
    "hemangiosarcoma": ("Spleen", "built"),
    "histiocytic_sarcoma": ("Histiocyte", "built"),
    "leukemia": ("Blood", "in_progress"),
    "osteosarcoma": ("Bone", "in_progress"),
    "mammary": ("Mammary", "in_progress"),
    "melanoma": ("Oral", "in_progress"),
    "soft_tissue_sarcoma": ("Soft tissue", "in_progress"),
    "mct": ("Mast cell", "in_progress"),
    "urothelial": ("Bladder", "in_progress"),
}


def _remote_branches():
    r = subprocess.run(["git", "branch", "-r", "--format=%(refname:short)"],
                       capture_output=True, text=True, check=False)
    return {b.split("/", 1)[1] for b in r.stdout.split() if b.startswith("origin/")}


def line_state():
    """Declared line state, with each line's branch looked up in git rather than assumed."""
    have = _remote_branches()
    out = {}
    for key, (organ, state) in LINES.items():
        slug = organ.lower().replace(" ", "-")
        branch = f"project/{slug}"
        out[key] = {"organ": organ, "state": state,
                    "branch": branch if branch in have else None}
    return out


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
    lines = line_state()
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
    # How many FINISHED lines sit in the same group as each started line: its donors. A group only
    # earns its keep if a started line can copy from a finished one beside it.
    built_in = {g: sum(1 for k in ms if lines.get(k, {}).get("state") == "built")
                for g, ms in groups.items()}
    donors = {k: built_in[group_of(D[k])] for k, v in lines.items() if v["state"] == "in_progress"}
    print(json.dumps({"diseases": D, "overlap": overlap, "groups": groups,
                      "lines": lines, "donors": donors,
                      "donors_with": sum(1 for n in donors.values() if n),
                      "donors_without": sum(1 for n in donors.values() if not n),
                      "line_counts": {
                          "built": sum(1 for v in lines.values() if v["state"] == "built"),
                          "in_progress": sum(1 for v in lines.values()
                                             if v["state"] == "in_progress"),
                          "none": len(keys) - len(lines),
                          "total": len(keys)},
                      "cns_open_count": sum(1 for k in keys if D[k]["cns_site"])},
                     indent=1, default=str))


if __name__ == "__main__":
    main()
