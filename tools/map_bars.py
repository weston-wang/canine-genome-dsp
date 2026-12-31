import json

from canine_onc.escape.registry import available_cancers
from canine_onc.escape.simulation_derived_closure import growth_bar_for

bars={}
for d in sorted(available_cancers()):
    try:
        bars[d] = round(float(growth_bar_for(d)), 4)
    except (KeyError, LookupError, ValueError, TypeError):
        bars[d] = None
print(json.dumps(bars, indent=1))
