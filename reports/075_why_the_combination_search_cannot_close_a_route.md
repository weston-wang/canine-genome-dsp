# 075 — Why the combination search cannot close a route

**Status:** computationally_predicted (a negative result about the platform's own model).
No route status changes. Ledger: 3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN → **NOT DURABLE**.

---

## 0. Four searches, four requirements, no closure

Reports 072–074 searched for a combination that closes the open lymphoma routes, three
different ways:

| report | search | result |
|---|---|---|
| 072 | all 511 arm subsets | 0 eradicate; requirement 0.00799478/day into the CNS adherent compartment |
| 073 | all 64 escape corners | 26 fail, all carrying antigen loss; requirement 0.115967/day from one arm |
| 074 | against canine-measured effector rates | reachable only on a 7-day schedule at retention ≥ 0.9899 |

Each pass returned a *sharper requirement* rather than a closure. That pattern is itself
evidence, and this report says what it is evidence of.

## 1. The simulator has exactly one trait flux

`simulate_program` runs `for traits in trait_states()` and solves each of the 32 trait
combinations as an **independent** 2×2 system. The generator is

```
[[g - k_cyc - alpha,  beta],
 [alpha,             -k_q - beta]]
```

The only off-diagonal terms in the entire model are `alpha` and `beta` — quiescence
exchange. There is **no flux between trait states**: no acquisition of drug resistance
under treatment pressure, no antigen loss during therapy, no reversion. `chemo_resistant`,
`antigen_negative`, `adherent` and `plastic` are initial conditions and nothing else.

## 2. Which makes the residual a step function

A state that does not found at *t* = 0 can never arise; one that does grows exponentially
from its first cell. So the residual is discontinuous in the founder frequency. The
double-escape state founds when
`initial_cells × (mu² ln(N)²/2) × ∏(trait frequencies) = 1`, i.e. at

> **mu_antigen = 7.034550 × 10⁻⁷** — inside the (1e-7, 1e-6) bracket the ensembles draw over.

| mu / threshold | founders | residual |
|---|---|---|
| 0.999 | 0.9980 | 79.77 |
| 1.001 | 1.0020 | **12,708.53** |

**A 0.2% change in a swept parameter moves the residual 159-fold.** That is not numerical
noise to smooth away; it is the signature of a model with no trait dynamics, interacting
with `program_simulation`'s (correct) refusal to grow a fractional founder.

## 3. What the model is, and is not

It represents **the outgrowth of pre-existing subclones**. It does not represent **escape**
— the acquisition of a resistant or antigen-negative phenotype under treatment pressure.

That distinction is the whole answer. A combination that *suppresses the emergence* of
antigen loss — which is what closing L2 under pressure would mean — **cannot be expressed
in this model at all.** Reports 072–074 each asked a combination to out-kill a state whose
size is fixed entirely by a founder count at *t* = 0. The searches were sound and the
arithmetic holds, but the object being searched cannot express the mechanism a closure
would need.

## 4. What would have to exist first

> **Trait-state flux in `simulate_program`**: per-day transition rates between trait
> combinations under treatment, so an arm can be credited with *suppressing a transition*
> rather than only killing its product.

That is a model extension, not a parameter sweep. Until it exists, no combination search
over this simulator can return CLOSED for a route whose mechanism is acquisition — which
is L2, L7 and L9 by construction, and L5 and L10 in part.

This also reframes reports 072–074's requirements honestly. They are correct statements
about **eradicating pre-existing escapees**, and they are not statements about durability
under pressure. The distinction was not drawn in those reports and is drawn here.

## 5. Why this is reported rather than worked around

The directive this work serves asks for closure by combination, with simulation built
where measurement is absent. Three passes of exactly that produced three requirements and
no closure. The fourth pass found the reason, and the reason is not something more
simulation of the same kind can fix: adding arms, sweeping harder or lengthening the
horizon all act on the same escape-free model.

Promoting a route to CLOSED on these results would mean asserting that a combination
closes a route when the model used to show it contains no representation of that route's
mechanism. That is the failure mode invariant 1 exists to prevent, and report 066
established that an articulate false closure passes the type guards — so refusing it is a
judgement, not something `ClosureLedger` would catch.

## 6. Limitations

The absence of trait flux is a design choice with a real justification: transition rates
between trait states under canine treatment are not measured, and inventing them is what
invariant 1 forbids. This report does not claim the simulator is wrong — it claims the
simulator answers a narrower question than the one being asked of it, and that the
narrower answer has been mistaken for the wider one across three reports including two of
mine. A flux-bearing extension would need its rates swept over brackets wide enough to be
honest, and would very likely return PARAMETER_SENSITIVE for the same reasons.
