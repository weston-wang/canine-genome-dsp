# 080 — Buying back two of the four necessary properties

**Status:** computationally_predicted. Ledger unchanged: 3 CLOSED / 6 PARTIAL / 1 OPEN →
**NOT DURABLE**. The requirement fell 37%. It was not met.

---

## 0. Report 079 read as a dead end. It was not quite one.

Report 079 found four arm properties individually necessary — antigen independence,
quiescence retention, niche retention, CNS access — with **zero of nine priced arms** carrying
all four, and a qualifying arm needing **0.175/day**. That is a dead end only if the four are
immutable features of the *arm*. Two of them are not: they are features of the **tumour
state**, and an arm can change a state instead of killing in it.

* **Antigen loss need not be permanent.** `escape_flux` was forward-only for antigen loss, a
  gap report 076 named explicitly. Genetic deletion is irreversible; epigenetic silencing is
  not; a real antigen-negative compartment is a mixture.
* **Niche retention is an off-rate.** Report 079's CXCR4 mobilisation saturated at 5.03× — but
  only because what it exposed was antigen-negative, and the arms reaching the exposed state
  are exactly the ones antigen loss defeats.

Those two observations compose. The composition is this report.

## 1. The model change, and that it changes nothing by default

`FluxRates.antigen_reexpression_per_day` is new and **defaults to 0.0**, so every figure in
reports 072–079 is bit-identical (pinned by test: the nine priced arms still read
10.07620924839952). The rate is the product of the epigenetically silenced share and the
de-repression rate — a single binary trait cannot separate the two mechanisms, so the product
is what is swept. **No canine study reports either factor.** It is swept over four orders of
magnitude, never asserted.

It is deliberately **not** replication-coupled: de-repression does not require a division, so
unlike the mutational fluxes it is not multiplied by the birth rate and it acts on quiescent
cells too. Pinned by test.

## 2. Nominal behaviour: a sharp flip, then saturation

Nine priced arms, nominal rates:

| re-expression (/day) | residual | closes | dominant state |
|---|---|---|---|
| 0 | 10.0762 | no | `systemic:chemo_resistant+**antigen_negative**+adherent+plastic` |
| 1e−4 | 9.9549 | no | same |
| 1e−3 | 8.9515 | no | same |
| **1e−2** | **4.2065** | **yes** | `CNS:chemo_resistant+adherent+plastic` |
| 3e−2 | 2.9419 | yes | same |
| ≥0.1 | 2.8977 | yes | same |

The antigen-negative trait leaves the dominant state. But **nominal closure is not swept
closure**, and under the sweep the gain caps hard:

| configuration | closing fraction (2,000 draws) | worst residual | dominant |
|---|---|---|---|
| neither | 0.3510 | 1.08e6 | `systemic:…+antigen_negative+adherent+plastic` |
| mobilisation ×1000 alone | 0.5035 | 2.81e5 | `systemic:…+antigen_negative+plastic` |
| re-expression 0.10 alone | 0.5135 | 1.35e5 | `CNS:chemo_resistant+adherent` |
| **both (×100)** | **0.8475** | 2,611.7 | `CNS:chemo_resistant` |
| **both (×1000)** | **0.8820** | 131.45 | `CNS:chemo_resistant` |

Each alone plateaus near half the draws. Together they reach 0.88, and the binding state
shrinks from four traits to two.

## 3. The finding: the modifiers are super-additive

At **matched** 2,000-draw resolution, the rate a qualifying arm needs:

| configuration | rate needed | reduction |
|---|---|---|
| neither | 0.1514/day | — |
| re-expression only | 0.1282/day | 15.3% |
| mobilisation only | 0.1376/day | 9.1% |
| **both** | **0.0774/day** | **48.9%** |

> 15.3% + 9.1% = 24.4% if they simply added. Together they buy **48.9% — twice the sum.**

The mechanism is explicit, not mysterious: **mobilisation moves a cell to where the
antigen-directed arms reach it, and re-expression is what makes those arms work when it
arrives.** Neither half is worth much without the other, which is why the pair beats the sum.
(The four figures above are quoted for the *ratio*. Their absolute values are 13–29% low —
see §4 — so the ratio is the claim, not the magnitudes.)

## 4. The verified requirement

| draws | rate | result |
|---|---|---|
| 2,000 | 0.0774 | apparent pivot |
| 20,000 | 0.0774 | 19,993/20,000 |
| 20,000 | 0.0900 | 19,997/20,000 |
| 20,000 | 0.1000 | 19,999/20,000 |
| **20,000 × 3 seeds** | **0.1100** | **20,000/20,000 each** (worst 0.879, 0.720, 1.44) |

> **0.110/day, against report 079's 0.175/day — a 37.1% reduction.**

The 2,000-draw bisection was **29% low**. That is now the fifth resolution catch in this
programme, and the second where the verified figure needed both more draws *and* more seeds.

## 5. A CNS chemotherapeutic cannot clear a CNS chemo-resistant residual

Report 079 found the windowed intrathecal arm worth 0.13% and attributed it to the residual
not being in the CNS. With both modifiers active the residual **is** in the CNS — and the arm
is worth **exactly nothing**: identical closing fractions to four decimals across a ten-fold
rate range, and identical to giving no arm at all.

The reason is sharper than report 079's. Intrathecal cytarabine and methotrexate **are
chemotherapy**, so `defeated_by_chemo_resistance` is True, and the binding state is
`CNS:**chemo_resistant**`. That is the model being right, not the model being blunt. What is
needed instead is a CNS-accessing arm that chemo-resistance does *not* defeat — in the priced
table, the tandem CD19/CD20 effector (0.1410/day, antigen-dependent, which re-expression
addresses), the oncolytic virus (0.0255/day), and the mitotic share of radiation (0.0096/day,
on a ceiling).

## 6. Where this leaves the program

| | report 079 | report 080 |
|---|---|---|
| necessary properties | four, all on one arm | **two can be bought** with transition-modifying arms |
| rate a qualifying arm needs | 0.175/day (1.944× bar) | **0.110/day (1.22× bar)** |
| closing fraction, no new arm | 0.3510 | **0.8475** |
| binding state | `systemic:` four traits | `CNS:chemo_resistant` |
| verdict | OPEN | **OPEN** |

**L4 stays OPEN.** The requirement fell by more than a third and the binding state collapsed
from four traits to two, but no arm in the catalogue supplies 0.110/day with that profile, and
both modifiers rest on quantities no canine study reports.

## 7. Limitations

The re-expression rate is unmeasured in any species cited here; a canine study of CD20
re-expression under epigenetic de-repression would ground it, and none exists — searches for
canine CD20 downregulation and epigenetic reversal returned nothing. Treating the
antigen-negative compartment as uniformly reversible is optimistic: a genetically deleted clone
never re-expresses, and only the sweep's low end represents that, not its structure. The
mobilisation fold is swept (report 079) and the ×100 used for the headline pivot is large; the
canine AMD3100 evidence is for normal CD34⁺ progenitors, not lymphoma. Closure is this
package's per-state criterion, under which a total residual of 1.44 cells spread across states
each below one cell counts as closed — pre-existing policy (report 039), flagged here rather
than changed, and worth noting because one of the three verifying seeds sits there.
