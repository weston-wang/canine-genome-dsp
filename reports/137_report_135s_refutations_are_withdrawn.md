# Report 137 — Report 135's two refutations are withdrawn: the estimator is censored

**Status:** computationally_predicted (retraction/correction). **Route status unchanged: L6 PARTIAL.**
Programme verdict: **NOT DURABLE.**
**Module:** `canine_onc.escape.l6_marking_identifiability`
**Corrects:** report 135 / CP-110 (marked corrected, not deleted — the disposition report 130 used
for report 129 / CP-104).

## The error

Report 135 took the published ecto-calreticulin statistic — a **median** fluorescence fold of
1.5–2.4 (PMID 31807524) — and inferred a *marked fraction* from it with a two-population
log-normal mixture. Its insight was right and is kept: the published statistic is a **rank
statistic**, and a rank statistic constrains the mixture. The inference it then drew is wrong, in
two independent ways. Both were found by **forward-simulating the platform's own estimator**, not
by re-reading the argument.

### First inversion — 0.5 is the estimator's blind spot, not a bound on the biology

`implied_marked_fraction` solves `fold = spread ** Φ⁻¹(0.5/(1−p))`, an equation derived **under the
assumption p < 0.5**. Above one half the population median lies *inside* the marked population and
the observed fold stops carrying information about `p` at all.

Forward-solving the mixture at known `p` and inverting with the platform's own function:

| true marked fraction | median fold observed | estimator returns | |
|---|---|---|---|
| 0.10 | 1.0258 | 0.1000 | recovers |
| 0.25 | 1.0817 | 0.2500 | recovers |
| 0.40 | 1.1929 | 0.4000 | recovers |
| 0.49 | 1.4563 | 0.4900 | recovers |
| 0.55 | 4.7036 | **0.5000** | saturated |
| 0.70 | 5.4118 | **0.5000** | saturated |
| 0.90 | 5.8491 | **0.5000** | saturated |
| 0.99 | 5.9862 | **0.5000** | saturated |

**One distinct value** is returned across every true fraction from 0.55 to 0.99. A marked fraction
of 0.55 and one of 0.99 are indistinguishable. Report 135 read the saturation value as a ceiling.

The requirement — 0.5386–0.5792 — **lies inside the censored region**. That is the worst place a
decision boundary can sit: no value of the published statistic decides it either way.

### Second inversion — overlap *raises* the floor, so clean separation is anti-conservative here

`implied_marked_fraction`'s docstring states that treating the marked population as cleanly
separated is "conservative in the direction that matters: overlap would lower the implied fraction,
never raise it." Tested:

| marked-population geometric spread | implied fraction |
|---|---|
| 1.0 (clean separation) | 0.5013 |
| 1.3 | 0.5291 |
| 1.8 | 0.6276 |
| 2.5 | 0.7065 |
| 3.5 | 0.7614 |

Monotonically **increasing**. The mechanism is immediate once stated: a marked cell that overlaps
the unmarked distribution carries little extra signal, so **more** marked cells are needed to move
the median the same distance.

Clean separation therefore yields the **lowest** admissible marked fraction. That is conservative
for a *closure* claim — which is what the machinery was built for — and anti-conservative for the
*refutation* report 135 made with it. **The same conservatism direction cannot serve both.**

## What the statistic actually says

Read correctly, the estimator returns a **floor**. At a four-fold marked-cell signal with clean
separation the floor is **0.5013** — just past the censoring point and still *below* the most
forgiving requirement of 0.5386. It crosses that requirement at a marked-population spread
somewhere between 1.3 and 1.8.

So the honest reading is neither that the requirement fails nor that it is met: it **cannot be
decided** from a median, and whether the floor clears it turns on a spread the source study does
not report.

## What is withdrawn

| finding | claimed | defect | corrected to |
|---|---|---|---|
| `implied_ever_meets_requirement` is False | the measured fold can never supply the required fraction | compares a censored estimate against a requirement inside the censored region | not identifiable from a median |
| `sweep_flow_spread` → ROBUSTLY_OPEN 0/2002, declared load-bearing | the falsifier cannot succeed at any spread | all 2002 evaluations sat at the censoring point | not a robustness verdict |
| `disseminated_stratum_is_refuted` → REFUTED, shortfall fold 2.0 | the dominant stratum, 3 of 4 canine reports, refuted on in-species dose data | the shortfall divides the requirement by the censoring point | **UNIDENTIFIED**, not REFUTED |

## What still stands

Report 135's **canine total-body dose arithmetic is untouched**: 4.5 Gy barely lethal
(PMID 10360586), 10 Gy uniformly lethal (PMID 9039935), two marking fractions available, a
per-fraction requirement above 0.9999. What is withdrawn is the *comparison* of that requirement
against a censored estimate, not the budget. Its phosphatidylserine negative result stands. Its
rank-statistic insight stands and is what this report builds on.

## This is not a closure

**Withdrawing a refutation returns a stratum to open, never to closed.** An unidentifiable quantity
is not a closed one; invariant 7 closes a route only on a named mechanism whose evidence meets the
bar, and "consistent with meeting the requirement" is not that. L6 remains **PARTIAL** and the
programme remains **NOT DURABLE**. The net effect on the ledger is that L6 stops carrying two
refutations it never earned, and the requirement is restated as the open question it is.

## A seventh form for the defect class

`audit_dependent_quantities` enumerates six forms of dependent-quantity defect and covers three
syntactically, noting the rest are semantic. This adds a seventh: **a parameter swept against a
quantity whose estimator is censored at the decision boundary.**

- *Signature*: a sweep returns a unanimous verdict and every sample sits at the estimator's
  saturation value rather than spanning a range.
- *Why it evades the detector*: the detector looks for rate-shaped literals, duplicated ownership
  and prose/code divergence. Censoring is a property of an estimator's derivation, not of any
  literal in the file.
- *Cheap check*: report the number of **distinct values** a sweep's inner function saw, not only
  the fraction that closed. A sweep whose estimator returned one value 2002 times tested nothing.
- *Honest note*: naming the form does not detect it. This instance was found by forward-simulating
  an estimator, which the audit does not do automatically.

## What would decide the open question

A percent-positive gate rather than a median fold; or the marked population's own geometric spread
reported alongside the fold, which makes the mixture identifiable; or any per-cell distribution
rather than a summary rank statistic. None of these is a new experiment in a new species — they are
different reductions of data the source assay already produces.

## Falsifiers

- If the mixture is shown to be identifiable from a median alone under some stated assumption this
  report missed, the first withdrawal fails.
- If overlap can be constructed to *lower* the implied fraction for an observed fold, the second
  withdrawal fails.
- If a reported marked-population spread places the floor below 0.5386, the disseminated stratum is
  refuted after all — on evidence, this time, rather than on a censoring point.
