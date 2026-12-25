# Report 373 — report 372 left the forward layer out; applied, 15 of the 16 close

This corrects a second omission in as many reports, and it is the exact one the program was warned
against.

Report 372 ran every disease through the simulation and reported **sixteen diseases carrying open
routes**. It ran `PROGRAM_ARM_SETS[disease]()` alone. **The forward layer — the six buildable candidate
arms assembled across reports 280–283 — was never applied.** The audit therefore described a program
nobody proposes: the present-day arms with the forward paths deleted.

Applied:

| | routes traversed |
|---|---|
| base programs | **119** |
| with the forward layer | **6** |
| diseases going from open to zero | **15** |
| diseases still carrying a route | **1** |

The fifteen rescued: agasaca, gastric_intestinal_carcinoma, hemangiosarcoma, hepatocellular_carcinoma,
insulinoma, lymphoma, mammary, mct, melanoma, multiple_myeloma, nasal_carcinoma, oral_scc, osteosarcoma,
soft_tissue_sarcoma, urothelial.

## The single residual, and why it is arithmetic rather than evidence

**Histiocytic sarcoma alone still traverses — six routes: L1, L3, L6, L7, L8, L10.**

The reason is one comparison. Its assigned bar is **0.190/day**, the fastest of the 22. The fastest arm
in its own program delivers **0.20/day** — a margin of **0.01/day**, thin enough that stochastic draws
cross it. And **every arm in the forward layer tops out at 0.13/day, below the bar itself**, so the
layer that rescued the other fifteen **cannot rescue this one**: adding individually too-slow arms does
not raise the ceiling.

**It is a cliff, not a gradient:**

| assumed bar | 0.090 | 0.110 | 0.130 | 0.150 | 0.170 | **0.190** |
|---|---|---|---|---|---|---|
| routes open | 0 | 0 | 0 | 0 | 0 | **6** |

Nothing degrades. One value fails and every other passes. A gradual decay would indicate a missing
mechanism; failing at a single threshold while no available arm reaches it indicates a **margin
problem** — and that distinction decides what would have to be built.

## The uncomfortable part, stated rather than used

**That bar is the one report 348 already flagged as contradicted by the literature, by a factor of
2.11.** So the single open row in the entire 22-disease program rests on the one threshold this package
has itself said the evidence does not support.

**That is not a licence to lower it.** Relaxing a bar until a route closes is precisely the sub-bar
promotion AGENTS.md invariant 7 structurally refuses, and an independently disputed bar does not change
what lowering it *here* would be: **fitting the threshold to the desired verdict.**

**Histiocytic sarcoma's six routes are reported OPEN at the assigned bar.** A test asserts the refusal,
because the temptation is real — one threshold change would clear the whole program.

What this report adds is the **diagnosis**: the residual is a margin of a hundredth per day against a
disputed threshold, not a missing mechanism. And the consequence: **the one thing that would close it is
an arm faster than any this package has priced** — a statement about what to build next, not about what
is known.

## Limitations

96 draws per disease; a rarer traversal would not appear, so the fifteen rescued diseases are "not
traversed at this sampling," not proven closed. The forward arms carry the rates reports 280–283
assigned them, and every limitation of those prices propagates here. The sweep tests six candidate bars,
not a continuum, so the cliff's exact location between 0.170 and 0.190 is unresolved. **No verdict is
changed and no route is promoted.**

> **The residual characterised at report 374.** Three further cohorts (116 dogs; PMIDs 17338159, 32323304,
> 34878710) bound histiocytic sarcoma net progression at ~0.04/day against the assigned 0.190 -- a 4.5 to
> 4.9-fold contradiction, strengthening report 348's 2.11x. The bar was NOT changed: adopting any of those
> bounds would clear the last open row and the whole program, which is why it must be a separate
> re-derivation. A candidate arm is identified (liposomal clodronate, selectivity by phagocytic uptake)
> and prices nothing per day. Six routes remain OPEN at the assigned bar.

> **Mechanism identified at report 378.** The cliff is not the 0.01/day margin reported here. EXACTLY ONE of
> twelve arms clears the bar -- localised radiation at 0.200 -- and it is GEOMETRICALLY RESTRICTED. The fastest
> SYSTEMIC arm is lomustine at 0.170, short by 0.020/day, and the six open routes are precisely those a
> localised beam cannot cover (efflux, bypass, clonal, CNS sanctuary, niche, metabolic plasticity).

> **Withdrawn at report 388.** The premise that "any bound here clears the last open row and the whole
> program" is FALSE. Swept from 0.190 to 0.030, the same six routes stay open at every value; lowering the bar
> to the programme floor closes nothing here.
