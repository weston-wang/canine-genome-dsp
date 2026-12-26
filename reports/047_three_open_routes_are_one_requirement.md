# Report 047 — The three OPEN lymphoma routes are one requirement, and it is not a potency one

**Status:** computationally_predicted. The coupling is DERIVED over measured canine inputs.
**Not** a clinical recommendation.

The obtainable-program ledger reports L4, L7 and L9 as OPEN with three separate requirements.
Reports 044–046 attacked them separately. **That framing was wrong, and this report retracts a
closure the earlier ones could have claimed.**

## 1. The coupling

TP53 loss is a **founder** lesion in canine lymphoma at **25.6%** (PMID:39922874) — present from
diagnosis, so no earlier detection removes it. A TP53-null cell is simultaneously:

- **apoptosis-resistant** — L4, by definition of the route;
- **resistant to the apoptotic fraction of every DNA-damaging backbone agent** — L7, which is why
  the measured cross-resistant relapse tail (PMID:38961691, 187 dogs) spans CCNU,
  L-asparaginase/prednisone *and* rabacfosadine **together** rather than agent by agent; and
- **blunting an antibody-dependent effector**, which needs the target to execute apoptosis after
  engagement — L9, bounding the measured 0.099/day ceiling (PMID:38662527).

One lesion gates three routes. Three requirements collapse to one.

## 2. The argument I retract

It would be easy, and wrong, to argue: the cross-resistance was measured across **drugs only**, so
a drug-resistant subclone is not thereby radioresistant, and report 045's radiotherapy arm
therefore closes L7 **by irrelevance** — the same argument `efflux_irrelevance` uses for L1.

**That fails.** Efflux is orthogonal to radiation because P-glycoprotein transports xenobiotics
and not photons — there is *no shared node*. Apoptosis resistance is **not** orthogonal to
radiation: interphase death in lymphoid cells runs through p53 → BAX/BAK, the same node the
DNA-damaging drugs depend on. The subclone that defeated the drugs can defeat the apoptotic
fraction of the radiation too.

What survives: radiation is orthogonal on the **efflux** and **antigen** axes, which is what
report 045 actually used it for. Only the extension to apoptosis resistance fails.
`why_radiation_does_not_close_l7_by_irrelevance()` records this so the argument is not made later,
and the coupling claim's own provenance note states that it makes the ledger **harder**.

## 3. The requirement, as one number

If one lesion gates all three, one property closes all three: **kill that does not require MOMP.**

`required_momp_independent_fraction(k) = bar / k`

| total program kill | MOMP-independent fraction required |
|---|---|
| 0.090/day (at the bar) | **1.000** — the entire program |
| 0.270/day (top of backbone sweep) | **0.333** |
| 0.397/day (effector bracket top) | 0.227 |

Monte Carlo over the unmeasured fraction: **PARAMETER_SENSITIVE, 741/2002.** Genuinely undecided
— which is a more honest report than three separate OPEN verdicts implying three separate
experiments.

And the obtainable position is a stark zero. `obtainable_momp_independent_kill()` returns
**0.0/day**:

| arm | MOMP-independent | obtainable | figure |
|---|---|---|---|
| mitotic catastrophe (fraction of RT kill) | yes | **yes** | **unmeasured — swept** |
| oncolytic adenoviral lysis | yes (wholly) | **no** | 0.0255/day (PMID:36600663) |
| L-asparaginase nutrient withdrawal | partly | yes | **0.0** — the one canine combination datum is a measured *negative* for this backbone (MPFS 63 d vs 108 d, PMID:32064697) |

So on **potency**, the coupled requirement is not met by anything a dog can receive today.

## 4. But potency was never the only route — and the MOMP axis turns out not to matter

A state no cell occupies cannot mediate escape, whatever its net growth rate.
`coupled_state_founder_count()` counts the occupants of the worst state — chemo-resistant **and**
antigen-negative at full valency **and** quiescent **and** adherent **and** TP53-null. TP53 enters
as a **measured founder frequency**, i.e. a multiplier on an existing population, not an acquired
mutation supply term — the conservative treatment, since it does not shrink with burden.

| construct | founders of the worst state | margin |
|---|---|---|
| bivalent (CD19/CD20) | **0.6157** | only **0.2** orders below one cell — marginal, not safe |
| **trivalent** | **5.67e-6** | **5.2 orders** below one cell |

That 0.2-versus-5.2 contrast is the quantitative reason the bivalent program kept returning
PARAMETER_SENSITIVE while the trivalent one does not.

**The decisive stress test.** The 64-state simulation previously swept `momp_retention` only down
to 0.50 — at most a halving. Pushed to a **near-total MOMP block (0.01–0.30)**, i.e. the L4 axis
at its most extreme, with the trivalent construct, the **conservative sub-bar** oncolytic reading,
and **no radiotherapy**:

| duration | result |
|---|---|
| 365 d | 2 of 3 seeds ERADICATED_IN_ALL; third 1022/1024, worst residual **1.677 cells** |
| **450 d** | **ERADICATED_IN_ALL, 1024/1024 × 3 seeds** (worst 0.0386) |

The worst state's kill falls to 0.0102/day against the 0.090/day bar — net **+0.0798/day**, firmly
growing — and it does not matter, because the state is not founded. **The MOMP block does not
change the answer, because the closure never rested on apoptotic competence.**

The model structurally forbids `momp_retention = 0`. That guard is defensible rather than
convenient: TP53 loss removes the *transcriptional* induction of BAX/PUMA, but the proteins
remain, and glucocorticoid BIM induction through NR3C1 is substantially p53-independent — which
the obtainable ledger's own L4 text already states. A complete block is not the biology.

## 5. Verdict

- On **potency**, L4/L7/L9 are **one OPEN requirement**, not three, and no obtainable arm meets it
  (0.0/day of MOMP-independent kill). This is a *consolidation* of the ledger's three gaps, and it
  identifies one measurement that would settle all three.
- On **count**, all three close for a trivalent construct by a 5.2-order margin, robust to a
  near-total MOMP block, at 450 d, taking the pessimistic oncolytic reading and no radiotherapy.
- **The obtainable-program ledger is unchanged and still governing: 2 CLOSED / 8 PARTIAL /
  0 OPEN, NOT DURABLE.** I did not promote a route. Report 047 makes the potency side *harder*
  than reports 044–046 left it, by withdrawing an irrelevance argument.

## 6. Falsification — now one experiment instead of three

Measure the **MOMP-independent fraction of kill** in canine lymphoid cells: treat TP53-null and
TP53-wild-type canine lymphoma lines with the backbone and with radiation, and compare surviving
fraction. A fraction ≥0.333 at a 0.270/day backbone closes L4, L7 and L9 together on potency. A
fraction below it leaves all three open on potency, and the closure then rests entirely on the
founder count — which is testable separately by sequencing relapse samples for co-occurrence of
TP53 loss with antigen loss and chemo-resistance.

Consolidating three requirements into one is the practical result here: the ledger previously
named three experiments, and it now names one, with a second that checks the fallback.

## Limits carried forward

- The coupling is **DERIVED, not MEASURED**. No canine study has shown that TP53-null lymphoma
  cells resist radiation specifically; the argument is mechanistic over measured inputs.
- The MOMP-independent fraction is **unmeasured in dogs** for every arm, and swept.
- The founder multipliers assume **independence at initialisation**. A founder clone already
  TP53-null *and* chemo-resistant, or quiescence induced *by* therapy rather than pre-existing,
  breaks the multiplication — the same load-bearing assumption report 046 flagged.
- The bivalent margin is **0.2 orders of magnitude**. That is not a safety factor, and the
  bivalent construct should not be read as closing this state.
- Every limit of reports 044–046 stands.
