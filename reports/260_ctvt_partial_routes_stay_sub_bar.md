# Report 260 — CTVT's three PARTIAL routes, re-grounded in current evidence, still do not close

**Claim level:** computationally_predicted (literature re-grounding; sets no clearance value, moves no
route).
**Disease:** CTVT (canine transmissible venereal tumour) — the programme's positive control.
**Verdict unchanged:** 7/10 CLOSED, 3 PARTIAL, OPEN. **Module:**
`canine_onc.escape.ctvt_partial_routes_stay_sub_bar`.

## Why this report

CTVT is the method's positive control: vincristine monotherapy cures the immunocompetent host, so
`ctvt_ledger` closes 7 of 10 routes on MEASURED complete-remission data and stays OPEN only on a
documented rare-failure minority — L1 (P-gp/ABCB1 efflux), L6 (metastatic reservoir), L9 (immune
evasion). As the first disease worked after lymphoma, the obvious question is whether current evidence
or an obtainable combination closes any of the three. It does not.

## The evidence, by route (according to PubMed)

- **L1 — P-gp / ABCB1 efflux.** Vincristine CR 93.1 % (4–6 doses) to 98.9 % (8); doxorubicin,
  lomustine and radiation are second-line options, but "extensive cohort studies are required to
  confirm their efficacy in achieving remission in vincristine-resistant cases" (Pimentel et al., Vet
  Comp Oncol 2025, [DOI](https://doi.org/10.1111/vco.13038), PMID 39805316). The resistant minority
  has a molecular basis (GNG4/XPO1/KCNJ3 up), "preliminary and require[s] validation in larger
  cohorts" (López-Valbuena et al., Res Vet Sci 2026, [DOI](https://doi.org/10.1016/j.rvsc.2026.106197),
  PMID 42001618). Only toceranib synergises with vincristine, in vitro (Franco Molina et al., Front
  Vet Sci 2022, [DOI](https://doi.org/10.3389/fvets.2022.972185), PMID 36061122).
- **L6 — metastatic reservoir.** Low metastatic potential, vincristine effective across anatomical
  sites (Pimentel et al., Animals 2025, [DOI](https://doi.org/10.3390/ani15121675), PMID 40564228);
  but a brain-and-ocular metastatic CTVT reached complete response, relapsed in those sites, and was
  euthanised, metastases confirmed histologically (Ferreira et al., J Small Anim Pract 2000,
  [DOI](https://doi.org/10.1111/j.1748-5827.2000.tb03187.x), PMID 10812546).
- **L9 — immune evasion.** MHC-low evasion documented; TGF-β depressed specifically in
  vincristine-resistant animals, tying the evasion to the resistant minority (Ballestero Fêo et al.,
  Vet Comp Oncol 2018, [DOI](https://doi.org/10.1111/vco.12388), PMID 29508538).

## Why none closes

- **L1** — for vincristine monotherapy the efflux escape is real. A non-ABCB1-substrate salvage
  (lomustine, radiation) bypasses it *by mechanism* — a P-gp pump cannot protect against a non-
  substrate — but the meta-analysis states the resistant-subset remission is unconfirmed by cohort
  data. Mechanism + an explicitly unconfirmed series is the favourable-but-unconfirmed state the
  ledger already calls PARTIAL; it does not meet the bar for *cure of the resistant case*.
- **L6** — the CNS/ocular metastatic stratum carries a MEASURED refutation (PMID 10812546): initial
  complete response, then sanctuary relapse and death. No obtainable systemic agent is shown to clear
  that sanctuary.
- **L9** — evasion is load-bearing where host immunity is impaired, and no obtainable agent is shown
  to restore it in the immunosuppressed host.

## A cross-disease pattern

L6 is PARTIAL in **both** lymphoma and CTVT for the same reason — a CNS / peripheral-nerve sanctuary
that no obtainable systemic agent clears, each with a MEASURED refutation (lymphoma PMID 40702997;
CTVT PMID 10812546). The recurring irreducible route across these diseases is the **sanctuary**, not
the primary tumour.

## Verdict

CTVT holds at **7/10 CLOSED, 3 PARTIAL, verdict OPEN** — the positive control is intact. No route
moves; no clearance value is set. Even for the one reliably curable disease the method does not
manufacture a tenth closure the evidence does not earn. (The repo's pre-existing 2026 CTVT PMIDs
42001618 and 42339102 were independently re-verified against PubMed as real.)

## Limitations

- The salvage combination may well cure resistant cases; the cohort evidence to confirm it does not
  yet exist, so the bar is not met. Mechanistic efflux bypass alone is not cure.
- L6's MEASURED in-stratum refutation keeps it PARTIAL however favourable the primary-site response.
- CTVT is curable in the immunocompetent host; the PARTIAL routes are the documented rare-failure
  minority.
- The cross-disease sanctuary observation prices nothing.
- Full limits in `what_this_grounding_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.ctvt_partial_routes_stay_sub_bar import decide_the_ctvt_grounding
d = decide_the_ctvt_grounding()
assert d["n_closed"] == 7 and d["verdict"] == "OPEN"
assert d["partial_tags"] == ("L1", "L6", "L9")
assert d["salvage_meets_the_bar"] is False and d["route_moved"] is False
```

Credit: `ctvt_escapes.ctvt_ledger` (read live); literature PubMed-verified (PMIDs above).
