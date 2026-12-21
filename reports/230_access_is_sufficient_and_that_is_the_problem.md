# Report 230 — Access is robustly sufficient, and that is the problem

**Status:** a failed closure attempt that inverted the route's explanation. L6 stays
PARTIAL; the programme stays NOT DURABLE.
**Module:** `canine_onc.escape.l6_access_is_sufficient_and_that_is_the_problem`
**Follows:** reports 226–229.

## What this report tried to do

Close `binding_stratum_served` **by simulation**, over the three quantities report 229
found unowned, instead of reporting them unowned. It did not close it. What it found
instead is worth more than the attempt was.

## Why no Hill model was fitted

The package's own `ARM_TABLE` prices all seven arms by **class allocation**, by a
**measured depletion rate**, or by a **bracketed transfer**. Not one is derived from an
IC50 through a pharmacodynamic model, and
`l10_cb839_canine_potency.an_ic50_is_not_a_flux_suppression_fraction` already records the
refusal in terms that apply here: reading a potency as a rate is *"a units error dressed as
evidence."* The 0.099/day bar is itself a measured normal-B depletion rate (PMID 38662527).
A Hill-derived rate would be a different kind of object, and comparing the two would be
exactly that units error.

So nothing is fitted. A **parameter-free inequality** is used instead.

## The inequality

For any exposure-response **monotone non-decreasing** in concentration — Hill at any
cooperativity and any EC50, Emax, linear, threshold — a compartment whose unbound
target-site concentration is at or above the reference compartment's delivers at or above
the reference rate:

> **φ_nerve ≥ 1 ⟹ k_nerve ≥ k_systemic**, with no fitted parameter.

That removes all three unowned quantities from the argument: the canine lymphoma taxane
potency, the lymphoma-cell partition ratio, and the canine free fraction. None is needed to
sign it. Only `φ_nerve ≥ 1` is.

This is a *weaker* assumption than the linearity `required_penetration` already makes.
`required_penetration` is deliberately **not** used to scale here: linear scaling is
conservative for φ < 1, the deficit regime it was written for, but it **overstates** the
kill for φ > 1 — applying a conservative tool outside the regime in which it is
conservative.

## The sweep

φ_nerve is the composite of two measured steps (report 229): **4.4** at the blood-nerve
barrier × the intracellular partition. The intracellular factor is the one report 229
showed is owned for nerve parenchymal cells and not for lymphoma cells, so it is **swept**
over the full span of cross-cell-type partition ratios PMID 38331886 itself measures —
**0.41** (vincristine, sciatic nerve) to **11.0** (paclitaxel, brain).

| sweep | parameter | verdict | closed fraction |
|---|---|---|---|
| access | `kpuu_cell_lymphoma_in_endoneurium` 0.41–11.0 | **ROBUSTLY_CLOSED** | **1.0** |
| programme | `backbone_systemic_kill_per_day` 0.090–0.270 | PARAMETER_SENSITIVE | 0.9016 |

**Access to the binding stratum is not marginal; it is robust.** The breakeven is a
partition factor of 1/4.4 = **0.2273**, which lies **1.8-fold below the lowest value the
source measured for any drug in any tissue**. The cell-type-class transfer report 229 named
is thereby *propagated*, not committed.

## Which inverts the route's explanation

The sanctuary reading of this stratum requires that the arm does not get there. **It gets
there, with a surplus, robustly.** So the reason the compartment was not cleared in the one
dog given a regimen that looked adequate (PMID 24419974) is more likely **pharmacodynamic
or niche-mediated — L5 or L8 — than geometric**.

Report 228 left the stratum's character UNDETERMINED across three readings: a true
sanctuary, an inadequate regimen, or an L5/L8 route in a particular anatomy. This report
does not resolve that three-way, but it **moves weight off the first branch onto the other
two, on an owned exposure quantity rather than on an absence** — which is a better argument
than report 228 could make, and still an argument about which explanation is likelier
rather than a demonstration.

**Relocating the stratum would not close it either.** L5 and L8 are closed *with scope*, and
whether either scope reaches the endoneurium is report 229's open roadmap item. Moving an
unresolved stratum into a route whose closure may not cover it relocates an open problem.

## Why none of this moves the conjunct — by design

`binding_stratum_served` reads `SubCompartment.is_served`, which is the **clearance**
booleans. Report 225 rewired it there deliberately, having verified that correcting a single
**delivery** boolean would flip the conjunct to met, L6 to CLOSED and the programme to
DURABLE — *"a correction of fact would have manufactured a durability verdict, which
invariant 7 forbids."*

Everything this report establishes is about delivery and exposure. **The conjunct is wired
so that exactly this class of finding cannot move it, and that wiring is correct**: access
being sufficient is not evidence the compartment was cleared. Report 228 showed the clearance
boolean rests on a real negative outcome and stays False.

The architecture refused this report's attempt, for a reason installed four reports earlier.
The refusal is recorded, not worked around.

## One owned identity, and one inconsistency with it

`required_penetration` at the backbone sweep's **floor** is exactly **1.0**, because the
floor and the unguarded bar are the same number (0.090/day): a sanctuary must be perfectly
permeable merely to meet the *unguarded* bar there. Against the **guarded** bar the figure
is **1.1** — no penetration whatever suffices.

That gap is itself a finding. `required_penetration` defaults to `cns_kinetics._BAR` =
0.090/day, while `guard_consistency_audit` lists L6 among the routes applying the 10% margin
guard (0.099/day). **Two helpers price this route against different thresholds and nothing
in the package compares them.** Both figures are reported here; neither is silently
preferred. (I initially wrote the guard into this identity and the test caught it.)

Over the backbone sweep the nerve clears the guarded bar on **90.16%** of samples, and the
9.84% where it fails is exactly where the systemic programme fails its own guarded bar in
*every* compartment. **The nerve is not the binding constraint on this sweep; the systemic
floor is.** That 90.16% is reported as a sensitivity, not a probability of durability —
invariant 7 forbids odds.

## What this does not establish

1. It does not close L6 and does not meet `binding_stratum_served`.
2. It does not show a taxane kills lymphoma cells in the endoneurium at **any** rate. The
   inequality bounds the nerve rate *below* by the systemic rate and says nothing about the
   absolute value of either — and the systemic rate for a taxane in canine lymphoma is itself
   unowned.
3. It assumes monotonicity. A genuinely non-monotone (hormetic) response would break it.
4. It propagates the lymphoma-cell factor over a span measured in **other** cell types. A
   lymphoma cell could lie outside that span; the sweep bounds the transfer, it does not
   license it.
5. It does not resolve report 228's three-way.
6. It does not show L5's or L8's scope reaches the endoneurium.
7. The 90.16% is not a probability of durability.
8. It performs no new measurement and reads no new source.
