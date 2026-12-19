# Report 131 — The effector-modifying term the simulator never had

**Route:** L6 (sanctuary), canine lymphoma
**Status change:** none. L6 remains PARTIAL; lymphoma conjunction remains **NOT DURABLE**.
**Claim level:** computationally_predicted (new machinery + negative result)
**Module:** `canine_onc.escape.effector_modifier_term`

---

## 1. A gap this platform recorded and left open

`cd47_phagocytic_arm.the_repolarising_partner_is_canine_tolerated_and_unpriceable` wrote down a
structural defect in the platform's own simulator:

> the program model cannot express effector-modifying therapy of any kind: repolarisation,
> checkpoint relief acting on the effector rather than the target, or cytokine support.
> **Every such agent is currently invisible to the simulator**, so the census that ran on it
> could not have seen them either.

Report 130 then narrowed L6 to precisely that class. Having established that convection has a
penetration front — so report 126's corollary still refuses every transport-limited arm — the
only arms left are those that need not be carried to the target: **an effector already resident
at every cuff, acted on by an agent that reaches the effector rather than the tumour.** The
simulator could not represent one. This report supplies the term.

## 2. Why multiplicative, not additive

An effector modifier kills nothing. Pricing it as an additive arm would mean inventing a kill
rate it does not have — which is exactly why the platform declined to price it. The correct form
is multiplicative on another arm's effector:

```
k_modified = k_base · M
```

`k_base` is an existing priced arm rate (imported from report 122, not restated) and `M` is a
measured ratio. Nothing is invented.

## 3. Where M comes from, in the dog

According to PubMed, **PMID 34438760** (Vázquez et al., *Animals* 11(8):2301, 2021,
[DOI](https://doi.org/10.3390/ani11082301)) counted five macrophage markers in **25 dogs** with
nodal lymphoma by immunohistochemistry, ten high-power fields per sample, with Poisson GLMs.
**All 11 B-cell cases were DLBCL** — this platform's index subtype. The published post-hoc
estimates are on the **log link**, so they are log fold-changes directly. Within B-cell disease,
high grade against low grade:

| marker | estimate (log) | fold |
|---|---|---|
| CD163⁺ (M2) | +0.557 | **1.745× more** M2 |
| iNOS⁺ (M1) | −0.383 | **0.682×**, i.e. less M1 |

So the M1:M2 ratio in high-grade canine DLBCL is **0.391** of its low-grade value, and restoring
the low-grade profile multiplies that ratio by **2.560**.

That is not an assumed drug effect. **It is the span the disease itself exhibits between its own
grades, in dogs, measured.** It is used as a *bound* on what a repolarising agent could
plausibly recover, because an agent moving the pool beyond the disease's own range would be an
extrapolation.

The same paper's Spearman matrix supports the premise that this is a *shift* rather than
independent growth of two pools: CD204⁺ against iNOS⁺ is **−0.449** (p<0.05), the only negative
correlation in the matrix, against +0.725, +0.668 and +0.572 for the others. If M1 and M2 rose
together there would be nothing to convert and the multiplicative term would be the wrong model.

## 4. The candidate agent and its canine evidence

**PMID 37223101** (Chettab et al., *Front Immunol* 14:1066402, 2023,
[DOI](https://doi.org/10.3389/fimmu.2023.1066402)) — liposomal MP-LPS, a chemically detoxified
TLR4 agonist:

- **200-fold** reduced proinflammatory cytokine induction from detoxification; a further 2-fold
  from encapsulation; **10-fold** lower pyrogenicity.
- In vitro **reversal of M2 polarisation towards M1**.
- **Phase 1 in healthy dogs: systemic tolerance validated to 10 µg/kg.**
- In mice it "significantly enhance[d] the antitumor activity of the anti-CD20 antibody" —
  which is the arm this platform's **L9 already closes on**, so the combination is named, not
  hypothetical.

## 5. Result — still a refusal

| | value |
|---|---|
| base bracket (report 122, resident phagocytic) | 0.0275 – 0.3492 /day |
| × measured multiplier 2.560 | **0.0705 – 0.894 /day** |
| guarded bar | 0.0990 /day |
| clears at bracket **top** | **yes** |
| clears at bracket **floor** | **no** |
| multiplier needed at floor | **3.596×** vs 2.560× available |
| sweep over M (1–25×) | **PARAMETER_SENSITIVE** 1222/2002 |

**L6 remains PARTIAL.** The bracket is set by the phagocytic cycle time, which is unmeasured for
a perivascular macrophage.

## 6. What *is* different about this arm

It is **the first L6 arm with no penetration front.** Uptake of a blood-borne particle at the
vessel wall is not transport along a branching conduit, so report 126's corollary does not refuse
it structurally the way it refuses the sixteen transport-limited arms. The effector is also
already resident at every cuff and **canine-measured** (report 128: CD163⁺ macrophages in dog
perivascular lesions at proportions matching parenchymal ones), so report 120's conjunction rule
has no unreached sub-population to point at — *provided uptake holds*.

**The binding unknown:** whether a circulating ~100 nm liposome is sampled by a perivascular
macrophage behind the blood–brain barrier. Unmeasured in any species. Mechanistically plausible
— CD163 is a scavenger receptor, the population is perivascular by definition, and it is
replenished from circulating monocytes — but **plausible is not priced**, and this report does
not assume it.

## 7. What this report actually delivers

Regardless of the L6 verdict: **an entire therapy class is now expressible and priceable** —
macrophage repolarisation, effector-directed checkpoint relief, cytokine support — where before
it was invisible. The combination census that ran before this term existed could not see any
agent in those classes. It can now be re-run against them. That is separate work this report
makes possible rather than performs.

## 8. Limitations

- **`M` is a ratio of cell counts by marker, not of per-cell phagocytic throughput.** Treating
  one as the other assumes a constant per-cell rate within each polarisation state — unmeasured.
- The multiplier is **bounded by the disease's own between-grade span** and reported as a bound.
  An agent could in principle exceed it; this report refuses to assume so.
- **A source inconsistency is recorded, not resolved.** PMID 34438760's Table 2 prints the CD204
  interaction row with estimate −0.434 and Z +11.439 — disagreeing signs. Only the CD163 and
  iNOS rows, whose estimates and Z values agree, are used.
- The cohort is 25 dogs, retrospective, **nodal rather than CNS**, untreated, and skewed to low
  grade (18/25) and T-cell (14/25) against breed-level expectation. Its authors say so.
- **MP-LPS canine data is tolerance in healthy dogs.** No canine lymphoma efficacy exists and
  none is assumed; the anti-CD20 enhancement is murine xenograft.
- Composing several modifiers is **not** modelled; nothing here licenses stacking them.

## 9. What would close it

A phagocytic cycle time for a canine perivascular macrophage — which fixes the base bracket —
plus evidence that a systemic liposome is taken up by that population. Both are measurements on
preparations that already exist, and both thresholds are computed.

**What would not:** a higher dose. Canine tolerance is established to 10 µg/kg; the limitation is
per-effector throughput and whether the agent is sampled at the vessel wall at all.
