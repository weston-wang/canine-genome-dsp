# Report 056 — L7's ROBUSTLY_OPEN was an artifact of a point value

**Status:** computational result. **L7 moves OPEN → PARTIAL.** L4 is now the only OPEN route.
**Module:** `canine_onc.escape.l7_stratification`
**Corrects:** `_decide_l7`

---

## 1. The citation refutes the use it was put to

`_decide_l7` swept the backbone against a resistant subclone assumed to retain a **constant
0.30** of backbone sensitivity, and returned ROBUSTLY_OPEN because `0.30 × k < 0.090` across the
whole backbone range. The constant carried a citation: PMID 38961691.

According to PubMed, Parker et al., *J Vet Intern Med* 38(4):2282–2292, 2024 — 187 dogs pooled
from six studies — reports that first-line CHOP progression-free interval is **significantly
associated with** rescue response rate, rescue PFI and post-rescue survival, across lomustine,
L-asparaginase/prednisone and rabacfosadine ([DOI](https://doi.org/10.1111/jvim.17139)).

**An association is a statement that the quantity varies between dogs and that the variation
tracks an observable.** A constant denies exactly that. The study cited to fix retained
sensitivity at a point value is the same study ruling out the zero-spread reading — and
zero-spread is the only reading under which the closeable stratum is empty.

## 2. What changes when the point becomes a distribution

Required retained sensitivity is `bar/k`: **1.000** at the backbone floor of 0.090/day,
**0.333** at the top of 0.270/day. Drawing retained sensitivity from a Beta with the **same mean
of 0.30**, and `k` log-uniform across the backbone sweep:

| heterogeneity (κ) | P(an individual dog closes) |
|---|---|
| fixed at 0.30 (κ = ∞) | **0.0000** |
| 200 | 0.0071 |
| 20 | 0.0609 |
| 5 | 0.1317 |
| 1 | 0.2197 |

**A point value returns a flat no. The same mean with any finite spread returns a non-empty
closeable stratum** — 0.7% to 25% of dogs depending on heterogeneity.

The mean is deliberately held at the cell's own assumed 0.30. Raising it too would prove
nothing; holding it fixed shows the verdict was decided by the point-value **form**, not by any
disagreement about the central estimate.

## 3. Why PARTIAL, and why that is still weak

`ClosureStatus.PARTIAL` means closed at some conditions and not others, and requires the bar be
met *somewhere*. It is: in the stratum where the subclone retains at least `bar/k`, the backbone
clears the bar. It is not met everywhere, so the route is **not CLOSED**, and
`sweep_l7_by_retained_sensitivity` returns **PARAMETER_SENSITIVE** — the sweep's parameter is the
individual dog's retained sensitivity, which genuinely varies between dogs.

**PARTIAL here must not read as success.** It says the bar is cleared for some dogs, identified
by an observable — not that the program holds. The conjunction still fails, and this route still
contributes a non-empty set of uncovered dogs to that failure.

## 4. The part that is actually useful

**The stratifying variable is first-line CHOP PFI, which is known *before* rescue begins.** This
is not a retrospective relabelling; it is a decision rule available at the moment the decision is
made. L7 becomes a question about which dog is in front of you rather than one verdict over all
dogs.

It also composes with the existing candidate rather than competing with it: PFI selects *which*
dogs are covered; MRD-timed interception (molecular relapse detected 42–168 d early,
PMID 42847792) changes *how much* kill is needed in the rest.

**What this does not establish:** the size of the spread. The study reports associations, not a
distribution of retained sensitivity, so κ stays swept and the stratum is reported as a range
rather than a figure.

## 5. State

| | before | after |
|---|---|---|
| CLOSED | L1, L2, L9 | L1, L2, L9 |
| PARTIAL | L3, L5, L6, L8, L10 | L3, L5, L6, **L7**, L8, L10 |
| OPEN | L4, L7 | **L4** |
| verdict | NOT DURABLE | NOT DURABLE |

**L4 is now the only OPEN lymphoma route**, and report 055 located its tie precisely: two
defensible readings of the same two moments answer it oppositely, and three individual EC₅₀
values discriminate them.

The pattern across reports 051–056 is one error repeated in four places: **a quantity that
varies between dogs was priced as a single number.** The antibody ceiling (a response rate where
a death rate was needed), the oncolytic's obtainability (licensure where evidence was the bar),
L4's requirement (a sufficient condition where a necessary one was needed), and now L7's retained
sensitivity (a point where a distribution was needed). Each was caught by re-reading what a cited
source actually says.
