# Report 175 — The chemotype carried back to free plasma: no ceiling refuses the arm, and that is not closure

**Status:** computationally_predicted (CP-151). Extends CP-150.
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.l6_chemotype_penetration` — 15 exports, 6 tests.

## Why this report exists

Report 174 converted the relief depth into a free *brain* concentration — 10.1–16.9 nM at best-in-class
potency — and named the canine CNS free concentration as the binding question. Rather than naming a PK
study, this report prices what the chemotype's own physical chemistry implies and sweeps the one
quantity structure cannot predict.

## 0. The caveat that comes first

Eight potent allosteric SHP2 inhibitors from ChEMBL **CHEMBL3864** (IC50 1.5–10 nM) were run through
logD (v1.8.0) and most-basic-pKa (v1.4.0) models. **All eight came back flagged
`out_of_domain_flag: true`**, and two of eight additionally carry `low_confidence_flag: true`. That is
the model stating these molecules sit outside its training distribution. Everything below is graded
**`ASSUMED`** and is a structural read-across, not a measurement. No conclusion rests on any single
value; only the width of the cluster is used.

## 1. The chemotype is a *weak* base — which cuts against expectation

| property | bracket | median |
|---|---|---|
| logD @ pH 7.4 | 0.99 – 2.87 | 2.23 |
| most basic pKa | 7.41 – 8.30 | 7.66 |
| neutral fraction @ pH 7.4 | 0.112 – 0.496 | 0.355 |

Every pKa sits within one unit of physiological pH. The spiro-amine on this scaffold is a weak base, so
11–50% of the compound is present as the neutral, membrane-crossing species. A strong base at pKa 10
would present **0.0025** — about **142-fold less**. The classic strong-base penalty on passive
transcellular flux does not apply here, and logD 0.99–2.87 is inside the window CNS programmes aim for
rather than above it.

## 2. What structure cannot predict is swept

`Kp,uu` — unbound brain-to-plasma partitioning — is set by active efflux, and no combination of logD and
pKa determines it. There is no efflux measurement for this chemotype in any species, so it is swept
across the full range the literature spans:

| `Kp,uu` | reading | required **free plasma** |
|---|---|---|
| 0.02 | strong P-gp substrate | **506 – 843 nM** |
| 0.05 | moderate P-gp substrate | 203 – 337 nM |
| 0.10 | weak P-gp substrate | 101 – 169 nM |
| 0.30 | largely unrestricted | 34 – 56 nM |
| 1.00 | no net efflux | 10 – 17 nM |

The analysis **stops at free plasma deliberately**. Converting to total plasma needs a plasma free
fraction that is not in hand, and assuming one would throw away the point of stopping where the data stop.

## 3. A nuance the table hides

Every corner of that table is an ordinary oral exposure — but the table fixes potency at best-in-class.
Sampling potency (1.5–10 nM) **and** `Kp,uu` (0.02–1.0) **jointly**, n = 20000: median required free
plasma **233 nM**, range 10.8–5038 nM, and **86%** of draws within 1 µM — so **14% are not**. The joint
worst corner (10 nM IC50 × `Kp,uu` 0.02) asks more than an ordinary exposure. The table alone would
have read as uniformly comfortable; it is not.

## 4. What this establishes

**No step from inhibitor to brake relief is refused by a ceiling.** Report 171 withdrew the capacity
refusal as a dimensional artefact; report 174 found no phosphatase-independent floor; this report finds
no penetration ceiling at best-in-class potency across the whole efflux range.

**This is not closure, and the distinction is the point.** "No step is refused" asserts the *absence of
a blocking ceiling*. Closure requires bar-meeting evidence for a *named mechanism*. What is missing is
specific and short:

1. a canine `Kp,uu` for a potent SHP2 inhibitor; and
2. a canine measurement of the synaptic brake, whose 12.16-fold magnitude this entire chain inherits
   from human cells and to which the requirement scales directly.

`program_closure_summary()` is unchanged: 9 closed / L6 partial / 0 open → **NOT DURABLE**.

## What this does not show

1. **Every value is flagged out of domain** by its own model, two also low-confidence. A clean-looking
   cluster does not make a read-across right.
2. **`Kp,uu` is swept, not predicted**, and dog's BBB transporter complement differs from human.
3. **It stops at free plasma** on purpose; total plasma needs a free fraction that is not in hand.
4. **A weak base avoids the passive-flux penalty, not efflux.** P-glycoprotein recognises the primary
   amine regardless of how weakly basic it is — which is exactly why the sweep reaches 0.02.
5. **Selectivity and tolerability of sustained 87–92% SHP2 engagement are untouched**, and for a
   phosphatase of SHP2's signalling breadth that is a real question.
6. **The 12.16-fold brake magnitude is human transfer input.** No canine measurement exists.
7. **It closes nothing.** L6 stays PARTIAL; the programme stays NOT DURABLE.

## Falsification

- A canine `Kp,uu` below ~0.012 for a 1.5 nM SHP2 inhibitor would push the free plasma requirement past
  1 µM and make penetration the binding constraint.
- A measured canine synaptic brake materially above 12.16-fold would raise every requirement in
  reports 171, 174 and 175 proportionally.
- Efflux data showing this chemotype is not a P-gp substrate would collapse the sweep to its favourable
  end and leave the brake magnitude as the sole remaining unknown.
