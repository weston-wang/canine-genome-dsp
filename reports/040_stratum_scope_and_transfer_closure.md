# 040 — Two routes reopened by fixing the platform, not the biology: L5 closes partially, L4 splits by lineage

**Claim level:** computationally_predicted. **Answer: L5 moves OPEN → PARTIAL on a legitimate
class transfer, and L4 splits — CLOSED for the T-lineage stratum on measured canine data,
OPEN for the B-lineage and for the designed B-cell program.**

## Why these two routes were open for the wrong reason

Reports 036–039 left four lymphoma routes unclosed. Two of the four were not blocked by absent
evidence. They were blocked by what this platform could **express**, and by a transfer it was
**declining to make**.

- **L4** — the canine venetoclax data is published as a mean (~288 µM) and an SD (~700 µM) over
  18 dogs (PMID 36433867). Report 031's distribution-free bound said only that the summary
  admits a sensitive subset of **0–85.5%**, which is correct and nearly vacuous. More
  importantly, a closure that held for *part* of the disease could not be written down at all:
  `Provenance` had no scope axis, so a stratum claim had to be reported as if it were
  population-wide, or not at all. **Both are wrong.** That is a software gap, and report 031
  identified it as one.
- **L5** — no canine measurement of a nitrosourea's kill against non-dividing lymphoid cells
  exists, and earlier reports stopped there. But `evidence.py`'s own docstring is explicit:
  *"'not demonstrated in dogs' is **not** a gap on its own. A cross-species / disease / class
  transfer is acceptable *if justified in writing* and graded `TRANSFERRED`."* Declining to
  transfer was a **choice**, and it was the wrong one.

## Fix 1 — scope is now expressible

`Provenance` gains `scope` ∈ {population, stratum, individual}, `scope_fraction` and
`scope_basis`, validated in `__post_init__`: a `stratum` claim **must** carry a fraction in
(0, 1] and a non-blank basis, and a non-stratum claim is **refused** a fraction.
`personalization.scope_is_expressible()` now returns `True`. Every claim written before this
report defaults to `population`, so nothing already on record changed meaning.

This is the structural guard, not a convenience: `is_population_wide` is false for a stratum
claim, so a stratum closure **cannot** be read as the population closure. That is exactly the
overstatement report 032 had to correct across twelve cells, now prevented by construction.

## Fix 2 — the L4 distributional model, and the control that validates it

Potency distributions are positive and right-skewed, so fit a log-normal to the published
moments: `σ² = ln(1 + (s/m)²)`, `μ = ln(m) − σ²/2`. The family is itself a modelling choice, so
a gamma (`k = (m/s)²`, `θ = s²/m`) is fitted to the **same two moments** and a stratum is
claimed only where both agree.

Run on **both lineages of the same study, same assay, same assumed exposure (1–10 µM)**:

| lineage | published | μ | σ | **median** | mean/median | log-normal frac. | gamma frac. | families agree |
|---|---|---|---|---|---|---|---|---|
| B (non-indolent) | 288 ± 700 µM | +4.697 | 1.390 | **109.6 µM** | 2.6× | 0.0004–0.0425 | 0.3062–0.4518 | **no** |
| T | 0.023 ± 0.018 µM | −4.011 | 0.691 | **0.0181 µM** | 1.3× | 1.000–1.000 | 1.000–1.000 | **yes** |

The asymmetry is the point. **A model that returns "closed" for every input is not a model**;
this one returns a closure in one lineage and a refusal in the other from the same source.

### L4 for the T-lineage: CLOSED, stratum-scoped

The measured canine T-lymphocyte EC50 median is **0.0181 µM**, so an achievable 1–10 µM sits
**55–552×** above it and both families put the sensitive fraction at 1.000. The achievable
exposure is this module's weakest input — no canine venetoclax PK study is cited here — and the
derivation is robust to it by **more than two logs**: the stratum still closes at **0.0036 µM**.
Graded `DERIVED` (measured EC50 × assumed exposure), `scope="stratum"`, fraction recorded at the
**floor** of the assumed 20–40% T-lineage share so the claim understates its reach. The share is
a *reporting* figure and appears in no closure test; the closure stands at any non-zero share,
and the share is non-zero by construction because the EC50 was measured in canine T-lineage cells.

`identifiability.T_CELL_OPPORTUNITY` named this *"the most favourable closing parameter anywhere
in this analysis"* and recorded that acting on it needed a T-cell disease universe the platform
does not enumerate. The scope axis supplies the third option — a stratum of canine lymphoma,
which is neither a new disease nor a population overstatement. **Credit for the observation is
that module's.**

### L4 for the B-lineage: still OPEN, and now for a precise reason

The two families disagree by **840×** at the pessimistic end (0.0004 vs 0.3062). A gamma fitted
to these moments has shape **0.169** and piles mass at zero; the log-normal does not. **Two
moments do not pin the left tail, and the left tail *is* the stratum.** No further modelling
substitutes for the 18 per-dog EC50 values that were measured and then compressed away in
reporting. That is a negative result about the **publication**, not about the biology.

No human venetoclax potency is imported to fill the gap, and this is the module's sharpest
boundary. Human DLBCL potency is nanomolar against a **measured** canine mean of 288 µM:
transferring it would substitute a foreign number for a **contrary native** one, which invariant
2 forbids outright. *Extrapolate where there is no data* and *overwrite data you dislike* are
different operations, and only the first is available. L5 below is the first; L4-for-B is the
second, and is refused.

### Why the T closure does **not** move the designed program

The program in `lymphoma_closure_program` is a **B-lineage** program: its anti-CD20 mAb arm has
no target on a T-cell clone, and its L2 route is CD20 loss. A T-lineage L4 closure therefore
belongs to a **different program over a different stratum**, whose other nine routes this report
does not re-decide. Borrowing it would be the precise error invariant 7 forbids. **The designed
program's L4 stays OPEN.**

## Fix 3 — L5 by transfer: OPEN → PARTIAL

Nitrosoureas are cell-cycle **nonspecific**: they form DNA adducts and interstrand crosslinks
independently of cycle phase, which is the pharmacological reason they are the alkylators of
choice in low-growth-fraction human intracranial tumours. Quiescent-cell cytotoxicity is
*reduced* — crosslink repair has more time, and no replication-fork collapse amplifies the
lesion — but not abolished. Transferred as a bound, **0.10–0.50 of cycling kill**, with the
direction written down (floor 0.10, ceiling 0.50) and graded `TRANSFERRED`.

Against the arm's class-level cycling kill of 0.15/day:

```
persister kill  kp = 0.0150 – 0.0750 /day
requirement     kp ≥ 0.0284 /day      (3 logs in 180 d at a wake rate of 0.01/day)
pivot           quiescent:cycling ratio = 0.189
sweep           PARAMETER_SENSITIVE  →  PARTIAL
```

**L5 moves OPEN → PARTIAL.** The route now turns on one number: whether a nitrosourea's
quiescent:cycling kill ratio in canine lymphoid cells exceeds **0.189**. That is a single
cytotoxicity assay, not a trial. The transfer is legitimate because **no canine number exists for
this quantity at all** — it fills a void and bounds it rather than contradicting a native value.
The chain is two transfers deep (the cycling kill it scales is itself a borrowed class figure,
already flagged in `delivery_calibration` as the weakest input of the designed-program sum),
which is why the claim is graded `TRANSFERRED` rather than `DERIVED`.

## A numerical error this work caught in itself

The gamma CDF was first implemented with a series expansion used at every argument. The series
converges only for `x < k + 1`; deep in the tail `exp(−x)` underflows while the sum diverges, and
the function silently returned **0**. On the first T-lineage run that produced a spurious
"sensitive fraction 0.0000" at 10 µM — a **false negative**, the direction of error that
manufactures a refusal. Replaced with the standard split (series below `k + 1`, modified-Lentz
continued fraction above) and now checked against the exponential closed form at shape 1 across
seven points. A model that is wrong in its tail is worse than no model, because the tail is where
every stratum lives.

## Effect on the designed lymphoma program

| route | before 040 | after 040 |
|---|---|---|
| L1, L2 | CLOSED | CLOSED |
| L3, L6, L8, L10 | PARTIAL | PARTIAL |
| **L5** | **OPEN** | **PARTIAL** (pivot: quiescent:cycling ratio > 0.189) |
| L4 | OPEN | OPEN for the B-lineage program; **CLOSED for the T-lineage stratum** |
| L7, L9 | OPEN | OPEN |

**Verdict unchanged: NOT DURABLE.** The conjunction still fails. What changed is that one route
moved on modelling alone, one route split into a closure and a precisely-stated refusal, and the
platform can now record a claim that is true of part of a population without lying about the
whole of it.

## Limitations

- The achievable venetoclax exposure (1–10 µM) is **assumed** and swept one log; no canine PK
  study is cited by this platform. It is not load-bearing for the T-lineage (two logs of slack)
  and it is not what refuses the B-lineage (the families disagree at every exposure in the sweep).
- The T-lineage share (20–40%) is **assumed**, is swept, and enters no closure test.
- The nitrosourea cycling kill of 0.15/day is a **borrowed class-level figure**, not a measurement
  of this agent in this disease. The L5 pivot moves inversely with it.
- A stratum closure is **not** a population closure. For dogs outside the stratum, L4 is exactly
  as open as it was.
- Nothing here is a clinical recommendation.

## What would falsify or settle this

1. **The 18 per-dog venetoclax EC₅₀ values behind PMID 36433867** — they already exist. They
   replace the B-lineage estimate with a count and settle L4-for-B in either direction.
2. **A quiescent-vs-cycling nitrosourea cytotoxicity assay in canine lymphoid cells** — one
   readout above or below 0.189 decides L5.
3. **A canine venetoclax PK study** — replaces the assumed exposure in both lineages.
4. **A canine immunophenotype series reporting the B:T split** — makes the T-stratum's reach a
   measured fraction rather than a swept assumption.
