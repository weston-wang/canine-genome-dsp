# Report 458 — The per-row threshold was false precision

**Status:** completed. Report 457 flagged a four-way tie at 0.636 as "the next thing an auditor of this program should pull on." **This report pulls on it, and finds two defects in this program's own published numbers — one of which is worse than the tie.** The per-row threshold report 451 published to three decimal places has a **seed-to-seed spread of 0.080**, and **does not reproduce at its own draw count.**

## Defect one: the tie is real templating

Stripping **every** disease-specific arm from the four tied rows — keeping only the six arms shared by all 22 — returns **the same threshold to three decimal places**. The disease's own arms contribute essentially nothing, so the threshold is a property of the **shared forward catalogue** plus the growth bar, which those four also share at 0.030. **The four are one finding reported four times.**

That is **not** true of the other four open rows with a priced threshold: strip their disease-specific arms and melanoma, MCT, hemangiosarcoma and soft-tissue sarcoma become **unreachable at any access up to 1.000**. Their own arms carry real weight. **So the templating is local to the four, not general.**

## Defect two: the number itself is not stable

Re-bisecting the same quantity at the draw count report 451 used gives **0.706, not the published 0.636**. It also drifts monotonically with the draw count and has not converged:

| draws | 64 | 128 | 256 | 512 | **published** |
|---|---|---|---|---|---|
| threshold | 0.654 | 0.706 | **0.706** | 0.724 | **0.636** |

And at the published draw count of 256, across three seeds it reads **0.706, 0.750, 0.670 — a spread of 0.080, which is larger than the discrepancy with the published figure.** The quantity is a Monte Carlo estimate presented as a determinate threshold. **Reporting it to three decimal places is false precision, and this report retracts that precision.**

## What that costs

Report 457 said the eight rows are "not identical underneath — five distinct values." Against a spread of 0.080 that claim is too strong. The gaps 0.636→0.690 (**0.054**) and 0.917→0.953 (**0.036**) are both **inside the noise**; only the gap from the low group to the high group, **0.227**, survives it. **The eight rows resolve into two strata, not five values:**

| stratum | rows |
|---|---|
| ≈ 0.64–0.69 | agasaca, gastric-intestinal carcinoma, mammary, oral SCC, **melanoma** |
| ≈ 0.92–0.95 | MCT, hemangiosarcoma, soft-tissue sarcoma |

Report 457's conclusion is therefore **partly vindicated and partly wrong**: the rows are genuinely not all identical, because two strata is more than one, but **five distinct values was an artefact of reading noise as signal.** Report 454's "0.636 specification" should be read as roughly **0.7 ± 0.08**, and report 451's per-row table as two strata rather than eight numbers.

## What it does not cost

**None of the qualitative conclusions move.** Thirteen of 22 still close. Either stratum is still far above every measured non-substrate compound — temozolomide reaches 0.33, and 0.561 with the most favourable ultrasound factor — so **the specification is still unmet by a wide margin at any point in the spread.** And report 455's requirement is untouched, because it was a leave-one-out over **verdict counts** rather than a bisection: counts of closed rows are integers read off a fixed configuration, not a threshold located by search.

## Why this was not caught earlier

**Every bisection in this arc was run at a single seed**, and a single seed makes a stochastic quantity look determinate. The detector suite pins constant shapes, name collisions, duplicate ownership, declared bounds and literal comparisons — **none of which can see that a published float is noise. That is a gap in the detectors**, not merely a lapse in one report.

## Limitations

Three seeds estimate a spread badly; **0.080 is itself uncertain and the true spread could be larger.** The drift with draw count may converge somewhere above 0.724, which would move both strata upward and **would not rescue the published figure.** Declaring two strata rather than five values uses the seed spread as a resolution, which assumes the spread is comparable across rows — **it was measured on two of the eight.** And this report does not re-run every bisection in the arc at multiple seeds; it establishes that **one** of them is noise-dominated and that the others were produced the same way.

## And the detectors immediately answered back

This report's first draft copied **0.561** — report 454's best enhanced access — as a bare literal into its own return dict. The prose-ownership detector caught it at once: its defect shape is a value **quoted in prose, owned by no constant, and copied as a bare literal**, and report 454's prose had satisfied the first two for four reports without tripping anything. **This report supplied the third.** The literal was replaced with the product of report 454's own two owned factors rather than repinned, which is what the audit's own history says to do with a genuine instance.

So the section above needs qualifying: the detectors cannot see that a published float is **noise**, but they can and did see that one was **copied** — in the very report complaining about them, within minutes of its being written.

> **The headline of thirteen is retracted in report 459.** Re-deciding all 22 across five seeds splits them
> **ten closed at every seed, nine open at every seed, and three seed-dependent** — and the three are exactly
> the three report 454 claimed to close. The flipping **converges away from closure** (3/5 → 2/5 → 1/5 → 1/5
> as draws rise) while controls hold 5/5, and at 1024 draws **seed 1, which ran every report in this arc,
> leaves all three open. The program stands at 10 of 22.** The nine open rows are unaffected and the finding
> about them is stronger, having survived a test the closures did not.
