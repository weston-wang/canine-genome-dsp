# 035 — Beyond small molecules: immune effectors priced at the growth bar

**Claim level:** computationally_predicted. **Verdict tally unchanged: 156 OPEN / 71 PARTIAL / 23 CLOSED.**

## The gap this closes

The platform's immune analysis was real but **unpriced**. `immune_coupling` grades all 22
diseases for immune evidence, `immune_dynamics` models the suppressive ceiling, report 030
analysed trafficking-effector + checkpoint, and the therapy catalog carries six
non-small-molecule agents (anti-PD-1 gilvetmab, anti-PD-L1 c4G12, dCelyvir oncolytic
adenovirus, caninized anti-CD20 mAb, Oncept DNA vaccine, anti-CD20 CAR-T).

But the **priced** lymphoma catalogue — the one actually run against the 0.090/day bar — holds
11 agents of which **10 are small molecules**. Cell therapy, checkpoint blockade, vaccines and
virotherapy survived only as prose inside OPEN cells: named, never run against the bar.

The reason was defensible and insufficient. `regimen_margin` prices an agent as a constant
`potency × access × duty`, which is wrong for a cell therapy: effectors expand, peak, then
contract. Using the peak flatters it, using the mean buries it. The fix is to model the
time-dependence, not to omit the modality.

## The model

```
k(t) = k_peak · 2^(−t/τ)          τ = persistence half-life
antigen-positive compartment nets  g − k(t)
antigen-negative compartment nets  g           (the effector is blind to it)
```

### Result A — a one-shot effector has a finite log-kill budget

`∫k dt = k_peak·τ/ln2`, so `L_max = k_peak·τ/(ln2·ln10)`. Potency and persistence trade linearly.

### Result B — control is a window, and the persistence it needs explodes near the bar

`k(t) > g` only while `t < τ·log₂(k_peak/g)`. Net logs delivered inside that window, with
`x = k_peak/g`:

```
ΔL = (g·τ / (ln2·ln10)) · (x − 1 − ln x)
τ_required(L) = L·ln2·ln10 / (g·(x − 1 − ln x))
```

Near the bar `x − 1 − ln x ≈ (x−1)²/2`, so **required persistence scales as (x−1)⁻²**:

| k_peak / bar | τ needed for 3 logs |
|---|---|
| 1.1× | **11,344 days** |
| 1.5× | 563 days |
| 2.0× | 173 days |
| 3.0× | 59 days |
| 5.0× | 22 days |

The caninized anti-CD20 antibody — the **only** canine-lymphoma immune effector with a measured
potency, 0.099/day (PMID 38662527) — sits at **1.10×**. So "it clears the bar" is not the
reassurance it looks like: delivering 3 logs would need a 31-year persistence half-life.
Sweeping τ across 1–1000 days (3 decades) gives **ROBUSTLY_OPEN, 0/2002**.

### Result C — antigen loss is potency-independent

```
t_return = ln(1/f_neg) / g
```

Neither `k_peak` nor `τ` appears. **No engineering of an antigen-targeted effector — better
construct, better costimulation, longer persistence — changes the time to antigen-negative
relapse.** At `f_neg = 1%` and the lymphoma bar that is **51 days**; at one cell in 10,000,
102 days. It is a structural escape, not a potency shortfall.

This is precisely what was measured: the first-in-canine anti-CD20 CAR-T **drove CD20-negative
outgrowth and did not persist** (PMID 41376156), and CD20 loss with exons 4–5 absent is
observed in canine lymphoma (PMID 32002286). The model says that outcome was not bad luck or
an underpowered construct — it is what the structure forces.

**The design rule that follows:** L2 closes only via a second, antigen-**independent** arm
covering the negative compartment above the bar. That is exactly what the tandem CD19/CD20
construct attempts — and it is in vitro only (PMID 42480604).

## What the catalogue deliberately refuses to price

Adding a potency where none is measured is what invariant 1 forbids, so the catalogue abstains
and the model instead reports what each would *have* to achieve:

| Agent | Why unpriced |
|---|---|
| anti-CD20 CAR-T (canine) | the one canine report is a measured **negative** (PMID 41376156) |
| tandem CD19/CD20 CAR | in vitro only (PMID 42480604) |
| gilvetmab / c4G12 checkpoint | no canine *lymphoma* data; also not an effector — it relieves a cap on one, so has no stand-alone kill rate |
| bendamustine lymphodepletion | preconditioning, not an effector; 11-dog pilot, persistence still limited (PMID 42969556) |
| dCelyvir oncolytic adenovirus | canine data is in glioma, not lymphoma (PMID 36600663) |

## Honest limits

- Single-exponential contraction, no expansion phase. Adding expansion raises early kill and
  *shortens* the window, so omitting it is generous to the therapy.
- Kill first-order in effector level, no saturation. `immune_dynamics` models the suppressive
  ceiling; including it only lowers `k_peak`.
- The anti-CD20 0.099/day is a **normal-B-cell depletion** rate used as a tumour-kill ceiling —
  generous, and stated as such in the catalogue caveat.
- Result C's independence from `k_peak` survives any positive growth rate of the
  antigen-negative compartment, so a fitness cost to antigen loss does not rescue the arm.
- This prices an **effector arm**, not a program. Reported at ledger level, attached to no
  route cell, for the reason report 034 gives.

## Artifacts

`src/canine_onc/escape/cell_therapy.py` (new), 6 tests (270 passed / 2 skipped), exports wired.
