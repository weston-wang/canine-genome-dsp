# Report 393 — "21 of 22" is a forward-tier claim; with licensed agents alone it is 6 of 22

Report 392 found that against histiocytic sarcoma's surviving state the licensed arms deliver *less* kill
than the growth bar, so 69.2% of the killing comes from agents that do not exist as canine therapeutics.
**That raised a question about the other twenty-one diseases that nobody had asked:** are they closed with
deliverable agents, or only once the forward candidates are added?

Running the same decomposition across the whole registry answers it, and **it changes the programme's
headline.**

## The tier audit

| | count |
|---|---|
| closed in the **LICENSED** tier | **6 of 22** |
| closed in the FORWARD tier | 21 of 22 |
| **closed ONLY by forward arms** | **15 of 22** |

The six that hold with licensed agents: **CNS tumour, CTVT, leukemia, pheochromocytoma, pulmonary carcinoma,
thyroid carcinoma.** **Every other closure in this programme depends on an arm that is not a canine
therapeutic.**

So the "twenty-one of twenty-two" I have been reporting all along is a **forward-tier number**, and the
deliverable-tier number is **six**.

**That is not a defect in the simulation — it is the two-tier design working.** Report 333 required
`licensed_only` and `with_forward_candidates` to be reported side by side and never merged, precisely so this
stays visible. **What was missing was the programme-wide tally.** Reporting a closure count without naming
its tier let **the friendlier tier speak for the pair** — the exact failure report 310 described between the
dynamics and the asserted ledger, **repeated one level up.**

## The same seven routes close everywhere

**Twelve diseases share an identical licensed-tier open-route signature** — L1, L3, L5, L6, L7, L8, L10 —
eleven of them forward-only closures and **the twelfth histiocytic sarcoma itself.** All fifteen forward-only
rows fall to zero once the forward layer is added.

A uniform signature across twelve biologically distinct diseases is the pattern this repository already
learned to distrust. Report 333 recorded that a forward GPX4 arm specified with no vulnerability closed **all
119 open routes across 16 diseases**, and the fix was to represent its documented resistance. **The residual
uniformity says the forward layer is still doing nearly all the work, uniformly, and that its vulnerability
modelling deserves the same scrutiny the GPX4 arm received.** Recorded here as an **open methodological
concern, not resolved.**

## Why histiocytic sarcoma is the only row the forward layer cannot close

**It is not special in kind.** Its licensed tier carries the **same seven-route signature** as the eleven
diseases the forward layer does close. It is special in **magnitude**: its bar is **0.190/day against a
programme median of 0.030** — between two and nine times every other row. The forward layer supplies a fixed
band of kill (0.08–0.13/day), and that band clears a 0.030 bar comfortably and a 0.190 bar not at all.

**So the last open row is the row with the highest bar, which is what one should expect, and not evidence of
a distinct biology.**

## Limitations

The audit reads **derived (simulation) status only**; it does not re-run the asserted evidence ledger, so a
disease closed here in the licensed tier is closed *dynamically*, which report 310 established is a different
question from closable-on-evidence. The counts are **stable at 48, 96 and 256 draws** (6 / 21 / 15 at every
value), so they are not sampling artefacts, but "open in any draw" remains a tail criterion. The uniform
signature is reported as a **concern requiring audit**, and this report supplies no diagnosis of it. **No bar
was changed, no arm added, no verdict flipped, and no route closed — one headline is corrected.**

> **Audited at report 394, and the suspicion is withdrawn in its relative form.** The forward arms are NOT
> under-vulnerable relative to the licensed arms (0.50 vs 0.57 declared defeats per arm; 50% vs 46% declaring
> none -- the two measures REVERSE). The separating axis is cns_access (0.72 vs 0.52), not invulnerability.
> But 29 of 63 LICENSED arms declare no trait-defeat, so the exposure is TEN TIMES LARGER in the tier this
> report promoted, and the "6 of 22" headline is itself optimistic.

> **Qualified by report 403.** The "21 of 22" figure this report reasons about is
> conditional on `Arm.cns_access` carrying 0.85 for systemic agents. Report 403
> ported the sibling HS branch's measured per-modality parenchymal access (small
> molecule **0.021**, antibody 0.001, liposome 0.01) and re-derived every verdict:
> **21 closed as shipped → 15 permissive → 2 strict**, the survivors being
> `cns_tumour` and `leukemia`. Report 395's two-meanings finding and report 396's
> 2-to-20 span are resolved by that measurement, at the pessimistic end. The
> reasoning in this report stands on its own terms; the headline it is reasoning
> about does not.
