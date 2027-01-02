# 031 — Personalized medicine: a real gap, but not the kind that closes routes

**Claim level:** computationally_predicted (the bound, the invariance argument); completed (software).
**Verdict tally: unchanged at 144 OPEN / 83 PARTIAL / 23 CLOSED across 250 cells.** Nothing closed.

Prompted by "did you consider personalized medicine?" — the same challenge that exposed the
immunotherapy gap in report 029. It exposed a real gap again. The gap is a **different
shape**, and saying so precisely is the substance of this report.

## Immunotherapy was a missing modality. This is not.

Report 029's gap was **coverage**: agents existed that reached an axis the 19-agent
catalogue could not reach, so adding them moved L9 and L6 from `Coverage.ABSENT` to `DIRECT`.

Personalized medicine adds **no agent**. The deployed canine platform (PMID:33025640) runs
ex vivo chemosensitivity on doxorubicin, vincristine, cyclophosphamide, lomustine and
rabacfosadine — **all five already in `THERAPY_CATALOG.json`** (verified by test against the
catalog loader). It changes *which catalogued agent a given dog receives*.

**Selection invariance.** Personalization is a selection operator on an existing agent set,
so the axes that set can reach are invariant under it. No member of a five-cytotoxic panel
is an efflux inhibitor or a persister-directed agent, so **L1 and L5 remain ABSENT however
well one chooses among them.** Coverage is a property of the set; personalization does not
enlarge the set.

## The real gap is scope, and the platform cannot express it

`escape.evidence.Grade.MEASURED` already reads *"measured in the case under analysis"* — the
vocabulary anticipates patient scope. But `Provenance` carries `grade`, `source`, `note` and
`transfer_direction` and **no scope field**. So all 250 ledger cells silently read "the
case" as *the disease*, and a closure measured in one dog would grade identically to one
measured across a population.

`PatientScope` (POPULATION / STRATUM / INDIVIDUAL) names the missing axis. A test asserts
`scope_is_expressible() is False` and is written to **fail loudly** when the field is added,
so the defect cannot be silently half-fixed.

The repo already does *coarse* personalization without naming it: venetoclax is priced
"T-cell only", which is a STRATUM-scoped claim wearing POPULATION clothing.

## What the canine evidence actually shows

| | Finding |
|---|---|
| **PMID:33025640**, n=261 | Per-drug random forests on ex vivo chemosensitivity + immunophenotype predict VCOG response. **Test-set ROC-AUC > 0.65** for most models. |
| **PMID:41929729**, n=1 | Ex vivo testing selected lomustine as rescue → second complete remission → **relapse 38 days** after the first dose → dog died. |

**Use 0.65, not 0.95.** The paper also reports "overall ROC-AUC > 0.95", but that is computed
over the training data as well and does not estimate out-of-sample discrimination. Per
invariant 6, 0.65 is the number that must face a baseline. A test asserts this.

The second row is this platform's thesis in one case: **personalization improved response
and did not deliver durability.** A better-chosen agent moves the dog *within* the existing
axis coverage; it does not close an escape route.

## Where it genuinely bites

It dissolves the exact limitation report 030 hit. There, Monte Carlo could not repair "2 of
7 dogs responded", because that is a fact about which dogs were observed, not about a
parameter. Re-scoping the claim to one dog dissolves it — and replaces it with a
**selection** problem: can you tell in advance which dog? ROC-AUC 0.65 is the measured
answer: barely. The problem is converted into a measurable one, which is progress, not
closure.

## An honest negative on summary statistics

Canine lymphoma is predominantly B-cell and the venetoclax L4 lead is refused on a
population figure: non-indolent B-cell EC₅₀ **288 ± 700 μM** vs T-cell **0.023 ± 0.018 μM**
(PMID:36433867, 18 dogs). An SD 2.4× the mean of a non-negative quantity signals heavy right
skew. `admissible_sensitive_fraction` bounds the implication distribution-free, from the
first two moments alone (Cauchy–Schwarz):

```
E[X·1{X>t}] ≥ μ − t·p        and        E[X·1{X>t}]² ≤ E[X²]·P(X>t)
⇒  (μ − t·p)² ≤ (σ² + μ²)(1 − p)
```

| Threshold | Max admissible sensitive fraction |
|---|---|
| EC₅₀ ≤ 0.023 μM | **≤ 85.5%** |
| EC₅₀ ≤ 0.15 μM | **≤ 85.5%** |
| EC₅₀ ≤ 1.0 μM | ≤ 85.6% |

The reported summary is compatible with **anywhere from 0% to ~85%** of B-cell dogs sitting
below a reachable concentration.

**Read the direction carefully.** This is an *upper* bound. It cannot prove a sensitive
subset exists — only that the published summary does not settle the question in either
direction. The individual EC₅₀s were measured per dog and then compressed into mean ± SD,
which destroys precisely the information personalization needs. **No route moves on this.**

Note also that venetoclax is not on the ImpriMed panel, so the deployed platform would not
answer this question even where it is available.

## Limits

- The 0–85% bound is a statement about *published summary statistics*, not about biology.
- Selection invariance is an argument about mechanism classes, not an empirical claim that
  personalization is useless; it demonstrably improves response selection.
- `PatientScope` is declared but **not yet threaded through `Provenance`** — naming a defect
  is not fixing it. No cell is re-scoped in this report.
- Adaptive therapy (dose modulation to let sensitive clones suppress resistant ones) is the
  one personalization-adjacent idea that *would* be a genuine L7 mechanism class. A PubMed
  search returned no canine literature, so it is recorded as **proposed**, not available.

## Artifacts

`src/canine_onc/escape/personalization.py` (new); 6 tests in `tests/test_onc_escape.py`
(130 escape tests; 253 passed / 2 skipped overall; ruff clean).
