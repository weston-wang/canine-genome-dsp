# Report 269 — The four nearest-miss targets hold sub-bar after a targeted 2026 re-examination

**Claim level:** computationally_predicted (negative result; cross-cut over live ledgers against current
literature; sets no clearance value, moves no route).
**Scope:** the four report-268 nearest-miss targets.
**Module:** `canine_onc.escape.the_nearest_miss_targets_hold_after_a_2026_reexamination`.

## The question

Report 268 named the four highest-value targets — the diseases whose OPEN universal axis already carries a
MEASURED-but-sub-bar nearest-miss. The obvious follow-up: does the most recent (2025–2026) canine
literature push any of the four over the closure bar? This report re-examines each against current evidence
and records the result. It is a **negative result**: none closes; the two-axis blockade is not relieved.

*Evidence below is from PubMed; DOIs are linked. The module names the evidence by kind only (no PMID in the
package), so the citation census is unchanged.*

## Target-by-target

### hemangiosarcoma / immune — sub-bar
The anti-eVim + doxorubicin vaccine result is now a full peer-reviewed publication (Engbersen et al. 2025,
*Int J Mol Sci*, n=23): 1-year survival **44% vs 14%** (p=0.0344) and a positive 1-year restricted-mean
difference (+81 d, p=0.02), but **median overall survival 235 vs 136 d was not significant**
([DOI](https://doi.org/10.3390/ijms26189096)). A durable *minority*, not population closure. A separate
oncolytic-virus result is a single case (n=1, >7-year survival; Labé et al. 2025, *Vet Sci*,
[DOI](https://doi.org/10.3390/vetsci12100921)). A 2026 review concludes immunotherapy "[has] not
demonstrated consistent clinical benefit" (Queiroga et al. 2026, *Animals*,
[DOI](https://doi.org/10.3390/ani16050778)).

### mast-cell tumour / immune — sub-bar
The pivotal anti-PD-1 (gilvetmab) study gives a subset response (MCT ORR **46%**, median TTP not reached;
Chon et al. 2026, *J Vet Intern Med*, [DOI](https://doi.org/10.1093/jvimsj/aalaf093)). A **new 2026**
study adding hypofractionated radiotherapy to gilvetmab (n=18; Martin, Thamm, Weishaar 2026, *Vet Comp
Oncol*) reports ORR 50% but 72% progression, median PFI 116 d, and concludes verbatim it "**did not provide
durable tumour control**" ([DOI](https://doi.org/10.1111/vco.70110)). A rational escalation, measured,
still sub-bar.

### melanoma / immune — sub-bar
The same pivotal study gives anti-PD-1 ORR **~20%** with median TTP 56 d (Chon et al. 2026,
[DOI](https://doi.org/10.1093/jvimsj/aalaf093)); a 2026 review frames gilvetmab benefit as a subset effect
under conditional licensure (Chon, Greene, Stock 2026, *JAVMA*,
[DOI](https://doi.org/10.2460/javma.26.06.0517)).

### urothelial / sanctuary — sub-bar
Two 2026 radiotherapy reports improve the **local / obstructive** compartment but do not cross the distant
sanctuary: hypofractionated RT for canine UC (n=18, **metastatic disease excluded**; local response 82%,
median OS 565 d; Gutti et al. 2026, *Vet Radiol Ultrasound*,
[DOI](https://doi.org/10.1111/vru.70196)), and RT for UC urinary obstruction (n=25, obstruction relief
60%, median OS 134 d, frequent re-obstruction; Burtz et al. 2026, *J Vet Intern Med*,
[DOI](https://doi.org/10.1093/jvimsj/aalaf093)).

### Mechanistic note — the host-state wall (report 266)
A 2025 study shows corticosteroid pre-treatment (common in these patients) attenuates PD-1/PD-L1 blockade
in dogs (Zimmermann et al. 2025, *Front Immunol*, [DOI](https://doi.org/10.3389/fimmu.2025.1544949)) — the
immune axis is gated by host state, not only by the agent, consistent with report 266.

## Verdict

All four nearest-miss targets remain **OPEN and sub-bar**; **no route moves.** Two of the four saw new 2026
rational escalations (RT + anti-PD-1 for MCT; RT for UC) that improved a proximal endpoint but explicitly
failed durable or distant control — measured refutations that *strengthen* the OPEN grading. The two-axis
blockade is not relieved by the latest canine evidence. This is a first-class negative result; it closes
nothing.

## Limitations

- A negative result against current (2025–2026) evidence — not a proof the targets can never close; a
  future bar-meeting agent would move a route.
- The escalations' proximal benefits (local control, response rate, 1-year tail) are real; they simply do
  not meet the population-level closure bar.
- The twelve nothing-engaged diseases (report 268) were not re-examined — they have no measured
  universal-axis engagement to re-examine.
- The module names evidence by kind; full citations are here, so the module adds and re-cites no PMID.
- Full limits in `what_this_reexamination_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_nearest_miss_targets_hold_after_a_2026_reexamination import (
    decide_the_reexamination)
d = decide_the_reexamination()
assert d["all_still_sub_bar"] is True and d["n_routes_moved"] == 0
```

According to PubMed; DOIs linked above. Reuses `the_nearest_miss_targets` (report 268) for the four targets
read live.
