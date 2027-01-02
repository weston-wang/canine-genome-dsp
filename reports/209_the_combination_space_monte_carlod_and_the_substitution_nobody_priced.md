# Report 209 — The combination space, Monte Carlo'd, and the substitution nobody had priced

> **Report 212 widens this report's substituting rate.** The 0.016142/day detachment rate and its '82.5% of report 121's standalone threshold' both descend from `l6_migration_resolution`'s chain with ingress and attachment pinned at 1.0/day, neither of which is swept anywhere. The threshold they are measured against itself spans 0.716x to 6.371x across those coefficients, with one corner unmeetable. Not withdrawn; widened.


> **Report 210 qualifies this report's substitution.** The 0.016142/day detachment rate is leptomeningeal — detachment from the pia-arachnoid. Report 210 resolved the arm table against the four-stratum compartment and found the BINDING stratum is peripheral nerve, behind a different barrier. Spending this rate there would be the compartment-class transfer this report itself named, so report 210 refuses it against this report's own number. Report 210 also finds that the independence reported here holds in the *aggregate* and does NOT hold inside the binding stratum, where engagement and egress are two terms of one additive requirement and are super-additive by 1.40x. Both results are correct; they answer different questions.


**Claim level:** computationally_predicted. **Route verdict unchanged: L6 PARTIAL; program NOT
DURABLE.** This report closes nothing. It answers the standing question — *have the arms been
exhaustively combined?* — with numbers instead of prose.

Ninety-nine reports priced arms one at a time and reported each shortfall. None priced the
**joint** space, and none asked the one substitution question that the programme's own results
make obvious.

## Result 1 — egress substitutes for kill, and the substitution saturates

The `magnitude` conjunct names a deficit of **0.0293/day of additional compartment kill**. No arm
class supplies it: report 126's corollary forbids a delivery arm at any magnitude, and the
resident effector reaches 0.9002× of the guarded requirement. In the joint Monte Carlo below this
shows up as a **structural zero**, not a small number.

But report 120 established that egress *lowers* the requirement, and report 121 built the
three-compartment chain that prices that relief — deriving the detachment rate at which
mobilisation closes the compartment **alone**: 0.019554/day, a 35.4-day adherent half-life.

**Nobody then asked the combination question**: how much detachment is needed not to close the
compartment alone, but merely to *supply the 0.0293/day the kill arm is short*. Bisecting report
121's own chain answers it:

> **δ\* = 0.016142/day — a 42.9-day adherent half-life.**

That is **82.5% of report 121's standalone threshold**, not an order of magnitude below it. The
reason is that the chain's relief is strongly **concave** in detachment:

| detachment δ (/day) | adherent half-life | required kill (/day) |
|---|---|---|
| 10⁻⁵ | 69,315 d | 0.224981 |
| 10⁻⁴ | 6,931 d | 0.224808 |
| 10⁻³ | 693 d | 0.223087 |
| 10⁻² | 69 d | 0.206421 |
| 10⁻¹ | 6.9 d | 0.117869 |

**Four decades of detachment buy a 1.91-fold reduction in the requirement.** So the combination
buys roughly one sixth, and adding a kill arm to a mobiliser is worth little.

**And it inherits report 121's blocker unchanged.** The nominal margin to canine measured
mobilisation *grew* — 43×–258× against the combination threshold, up from 35×–213× against the
standalone one — purely because the threshold fell. The margin is still transferred across cell
type (CD34+ haematopoietic stem cell → lymphoma cell) and compartment (marrow niche → CNS adherent
niche), and **a larger margin does not repair a transfer-class defect**. That is report 204's
lesson applied to this report's own favourable-looking finding. The substitution is **priced and
not spent**.

One boundary is observed deliberately: report 121's chain is applied **only** to the `magnitude`
conjunct, whose deficit is inverted from the same CNS cohort the chain models. Applying it to the
peripheral-nerve stratum would be a **compartment-class transfer** — sixth in this programme's
transfer family after endpoint (193), arm (197), regimen (205), quantity (207) and molecule (208)
— and is refused.

## Result 2 — the joint Monte Carlo over all three unmet conjuncts

200,000 draws, each conjunct sampled over its own declared parameter space:

| conjunct | mechanism | share of space met |
|---|---|---|
| `barrier` | corrected penetration bracket 0.6134–0.9896 vs guarded 0.660 | **0.8477** |
| `magnitude` | by additional kill | **0.0000** |
| `magnitude` | by spontaneous egress vs δ\* = 0.016142/day | **0.1580** |
| `binding_stratum_served` | report 203's engagement sweep vs its requirement | **0.4392** |
| **all three jointly** | | **0.0586** |
| exactly two of three | | 0.3996 |

The **product of the marginals is 0.0588** against a joint of **0.0586**, so the conjuncts are
independent to within sampling error. That is worth stating because a conjunction of three
favourable-looking marginals is exactly where a reader expects a correlation argument to be
smuggled in — in either direction. **No correlation rescues this route, and none makes it worse.**

**`magnitude` is the binding conjunct.** It closes in the smallest share of its space, and it is
the only one met in *zero* draws through its named mechanism.

### Report 208's finding, arriving from a second direction

The deciding sweep prices `barrier` — the conjunct that closes in the **largest** share of its
space (0.8477). The route's joint position is set by `magnitude`, which the deciding sweep **does
not price at all**. Report 208 reached that conclusion from the stratum table; this report reaches
it from the parameter space. Two independent routes to the same defect.

## What 0.0586 is, and is not

**It is not a probability that L6 closes.** Invariant 7 forbids reporting durability as odds. It
is the fraction of *this repository's own declared parameter space* in which all three conjuncts
are simultaneously met — and two of the three spaces sampled are declared sweeps rather than
measurements. Report 203's engagement bracket is declared; the spontaneous detachment range is
declared *in this module*; only the penetration bracket derives from measurement. **A share
computed over declared spaces measures the declarations, not the dog.**

Its use is comparative and diagnostic: it ranks the conjuncts by how much of their space closes,
and it identifies which one binds. That is a real result and it is the only one claimed.

## What this does not establish

Eight limits in `what_the_combination_space_does_not_establish()`. The load-bearing ones: it does
not close L6 or move the route; 0.0586 is not a probability; the spontaneous detachment range is
declared here and measured nowhere for lymphoma in any species or compartment; the chain is
confined to the same-compartment conjunct; every figure inherits report 205's regimen-class
baseline; the independence result is a property of the sampling model, which draws independently
by construction, and establishes that *this module* introduces no correlation rather than that
none exists in biology; and **nothing here prices a combination of three or more arms, nor any arm
outside the nine classes reports 111–208 enumerated** — the exhaustiveness claim is over those
nine and the named external taxonomy, not over therapeutics generally.

## A false-positive mode this report exposed in report 208's detector

Writing this module broke report 208's own staleness test, and the reason is a real flaw worth
recording. `conjunct_staleness_scan`'s "newest report naming the route" signal matches **any**
module docstring mentioning the route label — so adding any new L6 module re-stales every L6
predicate by construction. The scan cannot distinguish a report that *relocated* a route's
requirement from one that merely *mentioned* the route.

Its absolute `reports_behind` figures are therefore **upper bounds on genuine staleness, not
measurements of it**. Report 208's eight large figures survive as candidates for review, and its
claim that L6's predicate is the most current of the nine survives as a comparison — L6 sits at
≤1 behind against ≥98 for every other route, a gap no later L6 report can erase. The test now pins
that structural comparison instead of the absolute value, and the flaw is **recorded, not
repaired**.

## Status

L6 remains PARTIAL on three unmet conjuncts. Nine routes closed, none open. Program verdict
**NOT DURABLE**.

## Next

The combination space is now mapped, and it says where to look: **`magnitude` binds, and it is
met by no named kill mechanism at all.** Every remaining path to it runs through a detachment rate
that no experiment has measured for lymphoma in any species or compartment. That single quantity —
not the barrier the deciding sweep prices, and not the engagement fraction report 203 left unowned
— is what the route now turns on.
