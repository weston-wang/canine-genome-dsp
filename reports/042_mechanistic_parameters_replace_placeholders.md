# 042 — Replacing the swept placeholders with mechanistic sub-models: two routes sharpen, neither closes

**Claim level:** computationally_predicted. **Answer: the placeholders were the problem, and
removing them narrows L7 by four orders of magnitude and gives L6 a closed form — but both
routes still straddle their thresholds, and the reason L7 does not close is a canine
measurement, not a missing model.**

## What this report tests

Reports 040–041 left eight lymphoma routes PARTIAL and none OPEN. Every one of the eight is
PARTIAL for the same structural reason: its verdict rests on a parameter that is **swept
log-uniformly**, and a sweep wide enough to contain the truth is wide enough to straddle the
threshold. Sweeping a parameter is not a model of it — it is a declaration that no model exists.

So the question this report asks is: **for which of these parameters does a mechanistic model
actually exist?** Two candidates were genuinely determinable rather than merely assumable, and
both are built here.

| route | swept placeholder | mechanistic replacement |
|---|---|---|
| L7 | antigen-negative fraction `f_neg`, swept 1e−4 → 0.5 (**five logs**) | Luria–Delbrück mutation supply + report 039's last-cell criterion |
| L6 | CNS penetration `φ`, **assumed** 0.40 (and 0.50 elsewhere in the same codebase) | two-compartment AUC mass balance, `φ = 1/(1 + k_dec·τ_eq)` |

## L7 — escape-clone frequency is a mutation-supply calculation

`f_neg` is not an unknown of the same kind as a potency. It is the frequency of a pre-existing
variant in a population that grew to its present size by division, and **mutation supply
determines it**. The model is Luria–Delbrück — a named external result, which is what invariant 7
requires for a completeness claim:

```
mean mutant count    ~  mu * N * ln(N)          (inflated by jackpot lineages)
median mutant count  ~  mu * N * ln(N*mu)       (Lea–Coulson)
double mutants       ~  N * mu_a * mu_b * ln(N)**2 / 2
```

At a presenting burden of 1e12 cells (the **top** of the platform's range, i.e. the pessimistic
end) and a per-division loss rate swept over 1e−7 → 1e−6:

| design | escape founders | clone exists across the whole sweep? |
|---|---|---|
| single-antigen effector alone | 2.76e6 – 2.76e7 | yes |
| tandem CD19/CD20 effector alone | 3.82 – 382 | yes |
| single-antigen effector + chemo backbone | 8.29e4 – 8.29e5 | yes |
| **tandem effector + chemo backbone** | **0.11 – 11.4** | **no** |

**Only the combination empties the pool**, and that is the point — the question asked was for
combinations, and this is a claim no single arm can make. Report 039's last-cell criterion then
applies as a **count, never a probability**: below one founder the escape clone does not exist
and nothing has to kill it.

**Pivot (closed form): `mu = 2.955e−7` per division.** Below it, zero founders; above it, the
clone exists. The swept range collapsed from **five logs to one**, and the pivot sits inside that
one log — so the verdict is PARTIAL, and the route now turns on a quantity a classical
fluctuation assay measures in a week.

### The move that would have closed L7, and the measurement that forbids it

The obvious next step is to treat the backbone's arms as independent and multiply their resistant
fractions: a founder would have to survive an alkylator *and* a nucleotide analogue *and* XPO1
inhibition *and* a glucocorticoid. Three or four such factors would drive the founder count far
below one at every mutation rate and close the route outright.

**Canine data forbids it.** In 187 dogs, short PFI during or after first-line CHOP predicted
lower rescue response and shorter post-rescue PFI and survival across CCNU, L-asparaginase/
prednisone **and** rabacfosadine (PMID 38961691) — the tail is **cross-resistant**, so those
fractions are not independent and multiplying them would contradict a measurement. Only the
antigen-loss / chemotherapy-survival independence is claimed here, because those mechanisms share
no pathway, and **even that is an assumption rather than a datum**.

That is worth stating plainly: the thing standing between L7 and a closure is not an absent
model. It is a canine measurement that says no.

## L6 — CNS penetration has a closed form, and three inconsistent guesses did not

The platform held **three different values for one quantity**: 0.40 in the L6 decision, ~0.50 for
a CNS-penetrant nitrosourea in `regimen_margin`, ~0.40 for a glucocorticoid. None derived, and
the verdict moved with whichever was picked.

Writing the brain mass balance with passive symmetric permeation (`PS`) and spontaneous chemical
decomposition (`k_dec`, equal in both compartments) and integrating `0 → ∞`:

```
0 = (PS/V_b)·(AUC_p − AUC_b) − k_dec·AUC_b     =>     φ = 1/(1 + k_dec·τ_eq),   τ_eq = V_b/PS
```

One dimensionless group, `k_dec·τ_eq`. Three consequences invisible in an assumed fraction:

1. **Spontaneous decomposition does not cancel between compartments.** It is tempting to argue
   that equal hydrolysis in plasma and brain leaves the ratio unchanged. It does not: drug
   entering the brain decomposes *there* before the gradient equilibrates.
2. **Lipophilicity enters only through `τ_eq`.** A highly permeable molecule has `φ → 1` whatever
   its chemical lifetime — which is why nitrosoureas are the alkylators used in human intracranial
   disease, and it is **the same molecular property that closes L1 for this class** (not being an
   efflux substrate) showing up on a second route.
3. **Efflux, not polarity, is the thing to ask about.** `PS` is net permeability; an active
   transporter subtracts from it directly, and is the one mechanism that drives `φ` to the ~0.002
   `regimen_margin` prices for an antibody.

Across `τ_eq` 1–60 min and a chemical half-life of 10–120 min:

```
φ  =  0.194 – 0.994          k_dec·τ_eq  =  0.006 – 4.16
required φ  =  0.333 at the top of the backbone sweep (0.270/day)
            =  1.000 at its floor (0.090/day)
pivot: equilibration slower than 28.9 min fails the requirement at the sweep top
```

The derived bracket **contains** the 0.40 and 0.50 the platform had been assuming — a model that
excluded the old guesses would be suspicious; this one brackets them, with a mechanism, a
unit-bearing pivot and a stated direction of error.

### Why L6 still does not close

Two reasons, and the second binds. **(1) `φ` is a ceiling** — every omitted term (active efflux,
brain-specific metabolism, protein-binding asymmetry, instantaneous intra-compartment mixing) is
generous to the therapy, so the verdict is capped at PARTIAL exactly as report 041 caps its
effector transfer. **(2) The requirement is `bar / systemic kill`**, which is **1.000 at the
backbone sweep floor** — where the backbone sits exactly at the bar, has no margin to lose to any
barrier, and **no penetration whatever suffices**.

So L6 remains a **backbone question wearing a barrier's clothing**. Report 036 found that from the
route's structure; this model confirms it from the kinetics, independently.

## Status after this report

**Unchanged: 2 CLOSED / 8 PARTIAL / 0 OPEN, verdict NOT DURABLE.** What changed is the *kind* of
thing each PARTIAL rests on:

| | before | after |
|---|---|---|
| L7 | `f_neg` swept five logs, no mechanism | `mu` swept one log, named external model, closed-form pivot 2.955e−7, and a **measured** reason it cannot be closed further |
| L6 | `φ` assumed at one of three inconsistent values | `φ = 1/(1 + k_dec·τ_eq)`, exact, pivot τ_eq = 28.9 min, one study retires it |

## The honest general conclusion

Modelling converted unknowns into **measurable quantities with units**. It did not manufacture
measurements, and it cannot. Across reports 034–042 every route that moved did so because a model
*determined* a parameter; every route that did not move is one where the parameter is an
**empirical** quantity — a delivered kill in a dog, a stromal-contact fraction, a per-division
loss rate — that no mechanism fixes.

Asserting closure for those would require inventing a number, which invariant 1 forbids and
`ClosureLedger` structurally refuses. The remaining work is therefore not more modelling of the
same quantities; it is the five experiments the reports name, each of which retires one pivot:

1. a canine **fluctuation assay** for CD19/CD20 loss rate → L7 (pivot 2.955e−7 per division);
2. a canine **brain-to-plasma unbound AUC ratio** for the nitrosourea arm → L6 (pivot τ_eq 28.9 min);
3. a canine cellular-effector **dose-finding study with a log-burden readout** → L4, L9 (pivots 0.198 and 0.180 per day);
4. a **quiescent-vs-cycling** nitrosourea cytotoxicity assay → L5 (pivot ratio 0.189);
5. **flow cytometry for the stroma-contacted fraction** of canine nodal lymphoma → L8 (pivot ~0.63).

## Limitations

- **Independence of the two antigen-loss events is assumed.** A shared transcriptional regulator,
  a deletion spanning both loci, or reversible non-genetic antigen modulation breaks it and
  collapses the double-mutant estimate toward the single-locus one, where the founder pool is
  1e4–1e6 cells and **L7 reopens immediately**. This is the single assumption that would overturn
  the L7 result.
- **Luria–Delbrück models heritable events during division only.** Reversible antigen modulation,
  internalisation and plasticity are outside the model entirely and are **not bounded by it**.
- **The per-division antigen-loss rate is not measured in canine lymphoma** for CD19 or CD20.
- **Neither CNS kinetic parameter is measured in dogs** for this agent. Both are swept.
- `φ` is a **ceiling**; the L6 verdict is capped for that reason, not as a courtesy.
- The 3% resistant-subclone fraction is carried from `cyclical_interception` and is itself an
  assumption, flagged there.
- Nothing here is a clinical recommendation.
