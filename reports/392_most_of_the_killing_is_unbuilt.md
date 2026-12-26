# Report 392 — the licensed tier does not hold this state, and most of the killing is a proposal

Report 391 concluded the last open row stays open because "every agent reaches it and none can be given long
enough," and pointed at lomustine's hepatotoxicity as why a 900-day course cannot be delivered. **Executing
that report's own forward path showed it was aimed at the wrong arm, twice.**

## Removing the hepatotoxic arm changes nothing

Deleting lomustine from the twelve-arm set leaves the kill against the surviving state **identical**, the net
**identical**, the residual at two years **identical** and the shortest eradicating duration **identical**.

The reason is structural: the surviving state is **chemo-resistant**, and lomustine is flagged
`defeated_by_chemo_resistance`, so **it contributes exactly 0.0000/day to this state.** Hepatoprotection for a
lomustine course is a real clinical finding — it is simply **not a forward path for this row**, because the
arm it protects already contributes zero here.

## Most of the killing is a proposal

Decomposing the worst-case draw arm by arm:

| contribution | tier | arm |
|---|---|---|
| 0.0680/day | **FORWARD** | quadruple checkpoint blockade |
| 0.0340/day | FORWARD | triple adhesion blocker |
| 0.0319/day | licensed | liposomal clodronate |
| 0.0257/day | FORWARD | non-substrate cytotoxic |
| 0.0190/day | FORWARD | alpha-emitter radioimmunotherapy |
| 0.0108/day | licensed | MEK inhibitor (trametinib class) |
| 0.0108/day | FORWARD | autophagy blocker |

| tier | delivered kill | net vs 0.190 bar | holds the state? |
|---|---|---|---|
| **licensed only** | **0.0617/day** | **+0.1283/day** | **no — it GROWS** |
| with forward candidates | 0.2002/day | −0.0102/day | yes |

**In the licensed tier the state does not slowly decay — it grows.** Only once the forward candidates are
added does the net turn negative. **69.2% of the killing against this state is done by agents that do not
exist as canine therapeutics**, and the single largest contributor — a forward quadruple checkpoint blockade
at 0.0680/day — **on its own exceeds the entire licensed tier.**

That also explains an arithmetic artefact worth recording rather than hiding: asking for the licensed tier's
shortest eradicating duration raises an **overflow** in the matrix exponential, because the state grows
exponentially and no duration eradicates it. **The overflow is the answer.**

## The two-tier discipline earned its keep

Report 333 insisted `licensed_only` and `with_forward_candidates` be reported side by side and **never
merged**, because a closure needing a forward arm is not the same claim as one reached with licensed agents.
**This row is the case that vindicates it.** Merged, the row reads as a slow-decay residual needing a longer
course. Separated, it reads correctly: **in the deliverable tier the state escapes outright**, and the decay
report 391 described exists only in a tier that is **two-thirds unbuilt**.

## The row in one sentence

**The licensed tier does not hold this state at all; the forward tier holds it only over a course longer than
any canine evidence supports; and the largest single contributor to that course is a quadruple checkpoint
blockade that does not exist for dogs.** The blocker is **not toxicity, not duration, and not a missing
mechanism — it is that most of the regimen is unbuilt.** That is why the route is reported OPEN, and it is
the most precise statement of the gap this programme has produced.

## Limitations

The decomposition is **per-arm kill computed in isolation and summed**, which is how the simulation composes
arms; it therefore assumes **additivity and no interaction**, the assumption report 042 flagged and this
report does not revisit. Contributions are read at the **worst-case apoptotic retention (0.50)**, so they are
the least favourable figures rather than typical ones. The "unbuilt" label follows the programme's own
`FORWARD` marking — it records that no licensed canine agent is priced for that arm, **not that no such agent
could exist**. **No arm was added, no flag changed, no bar moved, and no route closed.**

> **Generalised at report 393.** This finding is not confined to histiocytic sarcoma. Across the registry, the
> licensed tier closes only 6 of 22 diseases; 15 of 22 are closed ONLY by forward arms. The programme headline
> of "21 of 22" is a FORWARD-TIER number.
