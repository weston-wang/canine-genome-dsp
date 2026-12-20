# Report 159 — The permeability bracket is a range across regions, and eradication takes its minimum

> **Report 210 narrows this report's averaging audit.** `regional_averaging_audit()` still returns `no_closure_predicate_averages_penetration = True` and is NOT withdrawn. Report 210 found it is name-based — it matches assignment targets containing `mean`, `midpoint` or `average` near `phi`, `penetration` or `permeab` — and so cannot see an unnamed aggregation. `l6_combination_pivot` sums `kill_per_day * cns_access` over arms into a variable called `delivered`, which aggregates over the four L6 strata and carries none of those tokens. The audit's True is sound on its own scope and silent on that form.


**Claim level:** computationally_predicted (structural result, derived from measured inputs)
**Route:** L6 (sanctuary), lymphoma. **Route status: unchanged, PARTIAL. Programme verdict: NOT DURABLE.**

## What this report tests

Report 157 reduced L6's refusal to a single corner of sixteen and named two ways out of it:
a higher backbone kill rate, or a permeability multiplier above a crossover it computed. Report 158
closed the first — the backbone floor is a measured non-responder stratum, four refractory dogs in
thirty-one (PMID 17338160), and no simulation makes those dogs respond. This report closes the
second, and it closes it by examining what the permeability bracket actually is.

## The finding: the bracket is cross-regional, and that phrase had not been read

The polyamine-IgG multiplier enters the platform from PMID 8627316 as a 111–349-fold bracket. The
paper's phrasing is **"111- to 349-fold for nerve and different brain regions"**. That is a range
*across anatomical sites*, not an uncertainty interval for one compartment. Eight reports have used
the bracket as though the question were "which end is the truth". Both ends are true, of different
places.

The same paper settles the structure for a smaller protein. For polyamine-SOD it reports the two
barriers separately:

| Barrier | Permeability-surface area product increase |
|---|---|
| Blood–**nerve** barrier | 21.1-fold |
| Blood–**brain** barrier, thalamus | 17.6-fold |
| Blood–**brain** barrier, caudate-putamen | 23.6-fold |

**The nerve figure sits inside the brain's regional range.** So the spread is not nerve-versus-brain;
it is region-versus-region. And it widens sharply with molecular size: 1.34-fold across regions for
SOD (32 kDa), 3.06-fold for albumin (66 kDa), 3.14-fold for IgG (150 kDa). A larger molecule is not
merely less permeable on average — it is more *unevenly* permeable. Which is precisely why the choice
of operator over regions is decisive for an antibody and nearly irrelevant for SOD.

## The decisive question: which operator does eradication take?

Residual burden across regions is

    N(t) = Σᵢ Nᵢ · exp(−(φᵢ·k − g)·t)

Every region decays — or grows — at its own rate, so as *t* increases the term with the smallest φᵢ
dominates the sum absolutely: the ratio of any other term to it falls exponentially to zero. The last
surviving cell is in the worst-penetrated region, and it reseeds from there.

**Eradication therefore takes the minimum of φ over regions, never a mean.** This is report 120's
rule — the least accessible sub-population sets the requirement — in spatial rather than cell-state
form. For the compartment L6 names it is the operative one, because report 124 established from
PMID 36329600 that the canine CNS form is diffuse and intravascular, in meningeal *and* parenchymal
vessels, rather than focal.

## The numbers, at the pessimistic resident phagocytic rate (0.3304/day, report 133's floor)

| Region | Multiplier | Penetration φ | Kill (per day) | Net rate (per day) |
|---|---|---|---|---|
| Worst | 111× | 0.2220 | 0.07335 | **−0.01665 — the burden grows** |
| Best | 349× | 0.6980 | 0.23062 | +0.14062 |

Guarded bar: 0.099/day.

Residual burden, from an equal split of 10⁹ cells:

| Day | Worst region | Best region | Worst region's share |
|---|---|---|---|
| 30 | 8.24 × 10⁸ | 7.36 × 10⁶ | 99.11% |
| 90 | 2.24 × 10⁹ | 1.59 × 10³ | 99.9999% |
| 180 | 1.00 × 10¹⁰ | 5.09 × 10⁻³ | 100.0000% |
| 365 | 2.18 × 10¹¹ | 2.56 × 10⁻¹⁴ | 100.0000% |

## Averaging manufactures closure, in the forbidden direction

| Operator | φ | Kill (per day) | Clears the guarded bar? |
|---|---|---|---|
| Arithmetic mean | 0.4600 | 0.15198 | **yes** |
| Geometric mean | 0.3936 | 0.13006 | **yes** |
| **Minimum** | **0.2220** | **0.07335** | **no** |

A mean-based model would have reported closure of a compartment in which the tumour is expanding.
Even the geometric mean — the more conservative of the two — clears comfortably. The burden weight on
the *best* region at which even a mean stops clearing is **0.1631**: a mean keeps clearing until more
than 84% of the burden sits in the region the drug cannot reach.

This is why the operator is not a matter of taste. Averaging a spatially varying penetration errs
toward closure every time.

## The audit: does anything in the package do this?

`regional_averaging_audit()` scans every module for a mean, midpoint or average of a
penetration-like quantity, with two discriminations that keep the answer honest:

1. **A mean a paper reports and the platform stores is a measurement, not an averaging operation.**
   PMID 28912896's 19 ± 11% focused-ultrasound enhancement is unpacked in three places in
   `l6_barrier_modulation`. The paper averaged; the package did not. And that module already applies
   report 120's least-accessible rule against that very spread rather than treating the mean as a
   reach.
2. **Silence is not a disclaimer.** A site counts as declared non-load-bearing only if the source says
   so in words.

**Result: four sites, three read from a source, one computed here — `phi_midpoint` in
`lymphoma_closure_program`, which is labelled "reported, not load-bearing; the bracket decides".
Zero undeclared.** No closure predicate in the package averages a penetration.

So this report is a **confirmation of existing practice plus a guard against a future regression**,
not a correction of a live error. That is the honest finding and it is recorded as such.

## What this means for L6

Both of report 157's exits are now closed, and by the same structure: **each required taking the
favourable end of a range whose unfavourable end is populated** — report 158's by dogs that do not
respond, this one's by brain regions that do not admit the molecule. The 111-fold floor is the
correct floor.

The sweep over the worst region's multiplier returns PARAMETER_SENSITIVE at 0.7423 across 2002
samples. It is informative under report 150's rule — the crossover lies inside the measured bracket,
so the sweep could have refused and did refuse in a quarter of draws — and it asks the right
question: whether the *least* permeable region clears, not whether *some* region does.

**No rate assigned. No route moved. L6 remains PARTIAL. Programme verdict: NOT DURABLE.**

## Limitations

See `what_the_regional_argument_does_not_show()`. The five that matter:

1. **Which region is which.** The abstract gives no per-region IgG table, so this report cannot say
   the L6 compartment *is* the 111-fold region. It argues the minimum governs whatever the
   assignment — weaker, and safer, than naming the region.
2. **The equal burden split** is illustrative. The dominance result holds for any non-zero share in
   the worst region; the reported cell counts do not.
3. **Rat to dog.** The multipliers are rat measurements. What transfers is the structural point that
   an antibody's permeability varies by region — a property of barrier anatomy, not of species.
4. **Growth at the bar in a sanctuary.** If growth is slower there, the worst region's net rate is
   less negative, which narrows the gap without removing it.
5. **This is not the only spatial constraint.** Report 126's coverage ceiling concerns geometry and
   is untouched; this concerns permeability heterogeneity *within* the covered volume.

## Credit

The multiplier bracket is report 155's; the penetration coefficient and the corner are report 157's;
the resident phagocytic bracket is report 133's; the distributed-geometry finding is report 124's;
the least-accessible rule is report 120's; the uninformative-sweep rule is report 150's. All are
imported, not restated. New here are the two polyamine-SOD figures read directly off PMID 8627316
and the operator result.
