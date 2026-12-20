# Report 194 — The composition rescues report 141's operator, and the dose cap takes it back

**Corrected by report 195: the stated limit "no canine pharmacokinetics for any Piezo1 agonist" was wrong in kind — the exposure data are measured and were not looked up. Yoda1's kinetic solubility (1220 nM) sits 2.44-fold above its best EC50 (500 nM), so across a swept plasma free fraction the molecule is 41–410× short of its own EC50 and the blood–nerve barrier never becomes the binding step. The 0.3059 requirement below is unchanged; the proposed molecule is refuted, the chemotype is not.**

**Also corrected by report 196: the claim that a Piezo1 agonist is the node the operator requires named no external taxonomy, so it carried no exhaustiveness. Against the immunogenic-cell-death consensus (PMID 32209603) the uncapped class has at least a second member — cardiac glycosides — which passes the plasma gate and fails at the blood–nerve barrier instead. The requirement is a four-term conjunction, and no candidate satisfies more than two.**

**Status: computationally_predicted. L6 remains PARTIAL. The lymphoma programme remains NOT
DURABLE. Report 193's framing is corrected. Nothing is promoted.**

## Report 193 priced the wrong requirement

Report 193 computed everything against `(1-p)^n · burden < 1`, the criterion
`required_per_fraction_marking_probability` implements. **Report 141 had already rejected that
criterion**, in its own docstring:

> A first pass at this treats a marked cell as a dead cell and asks only how many cycles leave no
> cell unmarked … That conflates two steps. A marked cell is *cleared by the effector at a finite
> rate*, and the population *grows throughout*.

The superseded criterion grants perfect, permanent clearance of every marked cell and no growth, so
it demands near-universal marking. The correct per-cycle operator is report 141's:

```
N  ->  N * [ (1 - p) + p * exp(-r * dt) ] * exp(g * dt)
```

| | threshold on the marked fraction |
|---|---|
| report 193 (superseded product) | **0.9749** |
| report 141's operator, daily interval, floor rate | **0.3059** |

A **3.19-fold** difference, and in the direction that favours the arm. Report 193's two factual
findings stand and are load-bearing here — the endpoint-class defect in the total-body budget, and
the corrected budget of 9.2–10 Gy. Its headline, that the obstruction is a per-fraction marking
probability needing 0.975, does not.

## The composition reverses report 141's refusal

Report 141's central result was that at a weekly interval and the floor effector rate the multiplier
is **1.0449** — above one, so the compartment grows and repetition cannot help. Report 141 priced a
single node at report 137's floor of about 0.49, because reports 190 and 192 did not yet exist.

With report 192's composition of the radiation floor and report 190's measured ultrasound node:

| | weekly multiplier, floor effector rate |
|---|---|
| report 141, single node | 1.0449 — **grows** |
| composed, worst correlation | **0.5895** — shrinks |
| composed, independent | **0.4926** — shrinks |

**The weekly schedule now shrinks the compartment.** That is a genuine reversal of report 141's
finding, produced by exactly the combination the standing instruction asks for, and it is the first
time in this sequence that a schedule has been made viable rather than merely priced.

## And report 193's dose cap reinstates it

The composition needs the radiation node, and radiation is the one node with an integral-dose
budget — report 193's corrected 9.2–10 Gy buys 4–5 fractions at 2 Gy. The schedule is therefore
forced into two phases. At the binding floor effector rate:

| schedule | capped phase | burden after | logs removed | uncapped phase |
|---|---|---|---|---|
| worst corr., 4 fx, weekly | ×0.5895 | 3.02e5 | 0.92 | ×1.4716 **regrows** |
| worst corr., 5 fx, weekly | ×0.5895 | 1.78e5 | 1.15 | ×1.4716 **regrows** |
| independent, 4 fx, weekly | ×0.4926 | 1.47e5 | 1.23 | ×1.4716 **regrows** |
| independent, 5 fx, weekly | ×0.4926 | 7.25e4 | 1.54 | ×1.4716 **regrows** |
| independent, 5 fx, daily | ×0.8421 | 1.06e6 | 0.37 | ×1.0203 **regrows** |

Phase two carries the ultrasound node alone at its measured 0.24, whose multiplier at the floor rate
is above one at every interval. **The compartment shrinks while the dose budget lasts and then
recovers.** At the *ceiling* effector rate a daily interval does finish — which is precisely why the
rate is load-bearing, and report 120's least-accessible rule puts the floor rate in charge.

## What the route needs, as a number

Solving `[(1-p) + p·exp(-r·dt)]·exp(g·dt) = 1` at the floor effector rate gives the marked fraction
an **uncapped** node must exceed to hold the compartment on its own:

| interval | required | measured node | shortfall |
|---|---|---|---|
| 1 d | **0.3059** | 0.24 | **1.27×** |
| 2 d | 0.3407 | 0.24 | 1.42× |
| 3 d | 0.3763 | 0.24 | 1.57× |
| 7 d | 0.5188 | 0.24 | 2.16× |

**1.27-fold is the smallest shortfall recorded anywhere in this eighty-four-report sequence.**

## A candidate uncapped node, and its own escape route

Report 190 established that the mechanoptotic node is *acoustically saturated*: at a mechanical-index
ratio of 0.966 to the lowest **beneficial** nerve dose there is no headroom to raise `p` with sound.
But the mechanism has a pharmacological substitute.

According to PubMed, Jiang et al., *Adv Sci* 2024;11(14):e2305489
([DOI](https://doi.org/10.1002/advs.202305489), PMID 38311578) report that low-frequency sonophoresis
inhibits migration and raises apoptosis, that the selective Piezo1 inhibitor GsMTx-4 and Piezo1
knockdown both abolish the effect, and that **"the effects of LFS can be imitated by Yoda1, an
agonist of Piezo1 channels"**, confirmed in a patient-derived xenograft implantation model.
Pourteymour et al., *Cell Mol Life Sci* 2024;81(1):331
([DOI](https://doi.org/10.1007/s00018-024-05372-3), PMID 39107572) dosed ApoE-null mice
systemically with Yoda1 and report raised phagocytic activity, foam-cell apoptosis and lesion
regression. Knoblauch et al., *ACS Omega* 2023;8(19):16975-86
([DOI](https://doi.org/10.1021/acsomega.3c00705), PMID 37214705) report Yoda1 sensitising
glioblastoma to TRAIL, with temozolomide-**resistant** lines carrying *higher* Piezo1 and proving
*more* susceptible.

A Piezo1 agonist has no acoustic dose cap, no field geometry and no illumination depth. That is the
shape of node the operator requires, and it is the first candidate in this sequence that is neither
focal nor barrier-blocked by construction.

**It also carries a pre-existing escape route, which this report prices rather than omits.** Ye et
al., *Exp Hematol Oncol* 2021;10(1):9 ([DOI](https://doi.org/10.1186/s40164-021-00200-x), PMID
33546774) report PIEZO1 recurrently mutated in **17% of 53 peripheral T-cell lymphomas**, and Shi et
al., *Chin J Cancer Res* 2023;35(5):536-49
([DOI](https://doi.org/10.21147/j.issn.1000-9604.2023.05.10), PMID 37969960) report recurrent PIEZO1
mutation in angioimmunoblastic T-cell lymphoma. A node whose mechanism requires functional Piezo1 is
exposed to **L2 target loss in a named fraction of cases before any treatment**. In that stratum the
node contributes nothing and the daily multiplier is **1.0942** — pure growth at the bar. Under
report 120's rule the mutated stratum sets the requirement.

## Monte Carlo

Sweeping the uncapped node's marked fraction from the measured 0.24 to PMID 34589605's
transfection-assisted 0.52, 2002 samples per corner. The thresholds sit inside the bracket, so it
can refuse and can admit — report 150's requirement:

| corner | closed fraction | verdict |
|---|---|---|
| floor rate, daily | **0.7013** | PARAMETER_SENSITIVE |
| floor rate, 2-day | 0.5500 | PARAMETER_SENSITIVE |
| floor rate, 3-day | 0.4216 | PARAMETER_SENSITIVE |
| floor rate, weekly | 0.0035 | PARAMETER_SENSITIVE |
| ceiling rate, daily | 1.0000 | ROBUSTLY_CLOSED |
| ceiling rate, 2-day | 1.0000 | ROBUSTLY_CLOSED |
| ceiling rate, 3-day | 0.9530 | PARAMETER_SENSITIVE |
| ceiling rate, weekly | 0.1429 | PARAMETER_SENSITIVE |

0.7013 at the binding rate is the most favourable Monte Carlo result this sequence has produced
there. It is not a closure.

## Limits

Eight stated in `what_the_schedule_does_not_establish()`. The load-bearing ones:

1. **No canine pharmacokinetics for any Piezo1 agonist, and no blood-nerve-barrier penetration
   demonstrated for one in any species.** This is the same unpriced delivery term that refused the
   antibody and opsonin nodes in this compartment, and nothing here pays it. It is the single
   largest reason this is a lead and not a result.
2. The agonist's marked fraction in lymphoma is **not measured in any species**; the 0.24–0.52
   sweep is the load-bearing step.
3. The PIEZO1 fraction is human **T**-lineage; canine neurolymphomatosis here is predominantly
   **B**-lineage, so 0.17 transfers across species *and* lineage.
4. The mutated stratum is priced at zero node contribution — the pessimistic end. PMID 34589605's
   Piezo1-knockdown arm would bound the residue properly; the percentage is not in hand.
5. Report 141's growth bar is a whole-animal rate. Report 191 rescoped the burden but not growth.
6. A daily interval means a daily two-hour acoustic exposure or daily systemic dosing for the
   length of the uncapped phase, with no canine tolerability cited, and report 193's
   immunosuppression coupling still uncomputed.

## Verdict

`program_closure_summary()` is read, not asserted: closed 9, partial `('L6',)`, open `()`, verdict
**NOT DURABLE**. The schedule shrinks the compartment by up to 1.54 logs while the dose budget
lasts and recovers afterwards. What would close it is now a conjunction of two specific, testable
things: an uncapped marking node above 0.3059 at a daily interval, and evidence that its mechanism
survives in PIEZO1-mutated disease.
