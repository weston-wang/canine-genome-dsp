# 034 — Adopting the branches' criterion: closure decided by model + sweep

> **Superseding note (report 201).** Result 1 below is a *refutation* rule: a reported finite
> MST is positive evidence of an open route. Report 105 restated it in L6's closure requirement
> as its converse -- "report 034 permits only a censored shape to close" -- which does not
> follow from it and which no other route in the programme is held to. Report 201 withdrew that
> converse and re-stated Result 1 as the `RefutationTest` it always was. Sixteen prose sites
> across eight modules still carry the converse framing; they are counted in report 201 and
> deliberately left as written.

**Claim level:** computationally_predicted. **Verdict tally unchanged: 156 OPEN / 71 PARTIAL / 23 CLOSED.**
No cell changed status. What changed is the *basis*: seven diseases move from "open for want of a
measurement" to **"open, demonstrated by model, and here is the fold-shortfall."**

## What was wrong with the old output

Invariant 7 has always permitted closure by *"a named mechanism whose evidence meets **real data
OR a rigorous model**"*, and `Grade.DERIVED` means *derived from measured/transferred **inputs***
— a statement about the inputs, not the conclusion. Earlier reports read it as data-only and so
kept answering "not measured in a dog". That is the wrong output for a computational programme.
Both margin-based reference branches decide differently:

- `canine-hs-analysis-graft`: `ClosureKind.MARGIN = "computed kill margin exceeds the growth bar"`
- `duplicate-codex-prefix-branch-lt1qh6`: an explicit ~0.090/day bar with potencies **swept**

This report adopts that criterion.

## The model

Burden grows exponentially at net rate `r`; death at `L` logs of expansion; `T = ln(10)·L/r`.
Inverting against a **measured** matched treated/untreated median-survival pair:

```
untreated net  r_b = g           = ln(10)·L / T_b
treated   net  r_t = g − k       = ln(10)·L / T_t
achieved kill  k                 = ln(10)·L·(1/T_b − 1/T_t)
```

`L` is unmeasured, so it is swept log-uniformly over **2–6 logs** — wider than the 3–5 usually
assumed — with unanimity-only verdicts (`escape.robustness`). Note that a 3× range is only
**0.48 decades**, which `robust_verdict` would normally call too narrow to decide; that
downgrade is deliberately not applied, because by Result 1 the sign is independent of `L` over
all of `(0, ∞)` — the sweep checks the implementation against the algebra rather than carrying
the argument. `decades_swept` is reported so the width is visible, and any future sweep over a
parameter that *does* enter the sign must pass through `robust_verdict` with a real
`min_decades`.

## Result 1 — a finite treated survival can never clear the bar, at any swept value

```
margin = k − g = − ln(10)·L / T_t   <  0   for every finite T_t, at every L
```

The sweep is unanimous because **the swept parameter does not enter the sign**. Intuitively: if
kill exceeded growth the burden would fall without bound and survival would not be finite. So a
reported finite MST **is positive evidence of an open route**, not an absence of evidence. This
is the HS branch's numerical finding (−0.049/day parenchyma, −0.036/day CSF) derived in general.

## Result 2 — the fold-shortfall is free of the unknown

```
fold required = g / k = T_t / (T_t − T_b)        ← L cancels
```

So every anchored disease carries an exact, measured-input-only statement of how much more kill
its program needs:

| Disease | untreated MST | treated MST | bar /day | kill /day | margin /day | **kill needed** |
|---|---|---|---|---|---|---|
| multiple myeloma | 60 | 540 | 0.1535 | 0.1364 | −0.0171 | **1.12×** |
| histiocytic sarcoma | 30 | 106 | 0.3070 | 0.2201 | −0.0869 | **1.39×** |
| osteosarcoma | 135 | 321 | 0.0682 | 0.0395 | −0.0287 | **1.73×** |
| mast cell tumour | 75 | 118 | 0.1228 | 0.0448 | −0.0781 | **2.74×** |
| urothelial carcinoma | 143 | 199 | 0.0644 | 0.0181 | −0.0463 | **3.55×** |
| nasal carcinoma | 244 | 335 | 0.0377 | 0.0103 | −0.0275 | **3.68×** |
| hepatocellular carcinoma | 270 | 1460 | — | — | — | *refused, see below* |

(Rates are quoted at the sweep midpoint, L = 4; the **fold** column is L-independent.)

All seven sweeps: **0 of 2002 samples clear the bar** → `ROBUSTLY_OPEN`.

## Result 3 — the model refuses where the data cannot support it, and lands on the right disease

A **censored** treated median is a *lower bound* on survival, so it cannot establish a finite net
growth rate. `ANCHORED_SURVIVAL` carries that flag, and the module refuses to conclude when it is
set. Exactly one disease is flagged: **hepatocellular carcinoma after curative-intent lobectomy** —
independently the one disease in the ledger carrying a genuine CLOSED cell on local control
(L8, no local recurrence after resection). The model reproducing that boundary unprompted is a
consistency check on the method, and a test asserts it.

## Cross-check against the branch

Two unrelated derivations of the histiocytic-sarcoma margin:

| Route to the number | Margin |
|---|---|
| HS branch — priced agents against a derived growth bar | −0.049/day (parenchyma), −0.036/day (CSF) |
| This module — inversion of measured median survivals | −0.087/day |

Same sign, same order of magnitude, no shared inputs. A test asserts the sign and bracket.

## What this does and does not buy

**Does:** converts a verdict of "unevidenced" into a *demonstrated* negative margin; gives every
anchored disease an actionable multiplier; makes the standard uniform with the branches.

**Does not:** close anything. By Result 1 a survival anchor can never close a route, so closure
still requires censored/cure data or an independently derived agent kill rate above the bar. The
twelve cells corrected in report 032 stay OPEN — but now because the margin is *shown* negative,
not because a number was missing.

## Where it is surfaced

The program-level margin is carried **inside the per-disease record the explorer headline is
built from**, not in a side list — the specific failure report 033 found in the HSA branch, whose
`conjunction()` headline omitted the conditions gating its own closures.

## Limits

- Exponential net growth and a fixed lethal burden threshold. Gompertzian slowing would lower the
  late bar and make closure **easier**, so the model errs conservative in the direction that matters.
- Untreated arms for histiocytic sarcoma, osteosarcoma and myeloma are `consensus:`-graded, not
  PMID-anchored; their fold figures inherit that grade.
- The model prices a **whole program** against the bar: it bounds the conjunction, not the
  individual routes, so it is reported at ledger level and attached to no single route.
- Only 7 of 22 diseases have a matched survival pair. The other 15 need anchors before the
  criterion reaches them.

## Artifacts

`src/canine_onc/escape/model_closure.py` (new), 5 tests, explorer integration.
264 passed / 2 skipped; ruff clean on touched files.
