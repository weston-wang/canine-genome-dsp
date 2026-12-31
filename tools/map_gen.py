import importlib
import json
import sys

from canine_onc.escape.registry import available_cancers, ledgers_for
from canine_onc.escape.routes import ClosureStatus


def mod(n):
    full = f"canine_onc.escape.{n}"; importlib.import_module(full); return sys.modules[full]
harm = mod("the_decision_path_is_gated_on_harm")
verd = mod("the_verdict_path_now_carries_the_arm")

out = {"diseases": [], "totals": {"CLOSED":0,"PARTIAL":0,"OPEN":0},
       "routes_total":0, "no_claim":0, "no_claim_open":0}
for d in sorted(available_cancers()):
    rec = {"key": d, "programs": [], "closed":0, "partial":0, "open":0,
           "no_claim":0, "no_claim_open":0, "computed":None, "gate":None,
           "arms_total":None, "arms_priced":None}
    for L in ledgers_for(d):
        p = {"program": L.program, "CLOSED":0, "PARTIAL":0, "OPEN":0}
        for c in L.closures:
            s = c.status.name; p[s] += 1; rec[s.lower()] += 1
            out["totals"][s] += 1; out["routes_total"] += 1
            if c.evidence is None:
                rec["no_claim"] += 1; out["no_claim"] += 1
                if c.status is ClosureStatus.OPEN:
                    rec["no_claim_open"] += 1; out["no_claim_open"] += 1
        rec["programs"].append(p)
    try:
        rec["computed"] = bool(verd.closure_verdict(d))
    except (KeyError, LookupError, AttributeError, StopIteration) as e:
        rec["computed"] = f"err:{type(e).__name__}"
    try:
        cov = harm.arm_harm_coverage(d)
        rec["arms_total"] = cov["arms_total"]; rec["arms_priced"] = cov["arms_priced"]
    except (KeyError, LookupError, AttributeError):
        pass
    try:
        rec["gate"] = str(harm.gated_verdict(d))
    except (KeyError, LookupError, AttributeError):
        pass
    out["diseases"].append(rec)
print(json.dumps(out, indent=1, default=str))
