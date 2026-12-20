# Report 207 — The duration requirement report 206 assumed and never stated

> **Superseded in part by report 208.** The duration requirement priced here is shown to be one of FOUR requirements that form a disjunction over two arms rather than a single conjunction: it and report 203's engagement fraction belong to the cellular-effector arm, while `barrier` and `magnitude` belong to the chemotherapeutic one. All four are unowned, so both arms fail and the verdict is unaffected.

**Claim level:** computationally_predicted. **Route verdict unchanged: L6 PARTIAL; program NOT
DURABLE.** This report closes nothing. It is a two-sided self-correction to report 206, and the
two sides run in opposite directions.

## Why this report exists

Report 206 priced an effector that expands in the host and showed that, for such an arm, the
delivered seed enters inside a logarithm: a 100-fold worse delivery costs 41.4 days and nothing
else. That result stands. But it rests on an assumption the report made silently and never
stated as a requirement — that the expansion continues for the whole time to stoichiometry,
which its own table reports as 33 to 116 days.

That is not a detail. If expansion stops on day *D*, the effector population plateaus while the
targets keep growing at the guarded bar, so the effector-to-target ratio turns over and falls.
An arm that expands for three weeks and then stops does not reach stoichiometry late; it never
reaches it. Report 206's arithmetic therefore carries a duration requirement, and report 206 did
not state it.

## Finding 1 — the requirement is 3 to 109 days, and report 206 overstated it

Report 206 measured the time to reach the lowest effector-to-target ratio at which canine
cytotoxicity has been measured, crediting **no killing at all** during the expansion itself.
That is conservative to the point of being wrong: an expanding effector kills throughout.

Priced instead with this repository's own effector-limited rate law —
`dT/dt = g·T − c·E₀·exp(ρ_e·t)`, whose kill flux is capacity times effector number and does not
depend on the burden — and with `effector_burden_coupling`'s own derived capacity sweep
`CAPACITY_SWEEP_PER_DAY = (0.0245, 1.476)`, the compartment falls below one cell on:

| delivered fraction | c = 0.0245/day | c = 1.476/day | report 206's stoichiometry day |
|---|---|---|---|
| 10⁻² | 27 d | 3 d | 32.8 d |
| 10⁻³ | 47 d | 13 d | 53.5 d |
| 10⁻⁴ | 68 d | 31 d | 74.2 d |
| 10⁻⁵ | 88 d | 52 d | 94.9 d |
| 10⁻⁶ | 109 d | 72 d | 115.6 d |

Integrating the kill shortens the requirement at **all ten** corners, not most of them. The
requirement is **3 to 109 days of sustained expansion**, every corner inside the governing
1218-day censored canine horizon.

Two things follow that cut against the arm rather than for it. First, the serial capacity is
*derived* by `effector_burden_coupling`, not measured, and that module declares it a **lower
bound** because idle effectors deflate the quotient — so these clearance times are themselves
**upper bounds** on the requirement rather than estimates of it. Second, and more important: the
residue is now a duration in days. That is the most directly measurable form it has taken in
ninety-eight reports. A single serial measurement of an infused canine product's persistence and
proliferation would own it. **It is not owned here.**

## Finding 2 — report 206's sweep span was a quantity-class transfer

Report 206 swept the **in-vivo expansion rate** over `effector_burden_coupling`'s mean ± 2 SD
bracket — a bracket on the **manufactured dose**. These are two different random variables. The
span's low end, a 1.8-fold 14-day yield, describes a manufacturing run that would not release a
dose at all; it does not describe a product expanding slowly in a dog.

This is the fourth member of this program's transfer-class family, after report 193's
endpoint-class error, report 197's arm-class error and report 205's regimen-class error.

**Naming it closes nothing.** Removing the span leaves the in-vivo expansion rate with no owned
dispersion at all, which is a worse epistemic position than a mis-specified one — the same
situation report 204's third finding described. Report 206's sweep is therefore **annotated, not
withdrawn**: a sweep over a mis-specified dispersion is better evidence than no sweep, provided
the mis-specification is recorded, which it now is.

## Finding 3 — a countervailing finding, recorded because it cuts against this arm

According to PubMed, PMID 42905522 ([DOI](https://doi.org/10.1172/JCI193053), Lupo et al.,
*J Clin Invest* 2026) states that CAR NK therapeutics, while not associated with CRS, have
**limited in vivo persistence**.

That bears directly on the one requirement report 206 left unstated. It is a murine xenograft on
a different platform and reports no canine number, so by this program's own bar it is
direction-only evidence and **cannot decide the route** — it is neither a closure nor a
refutation. It is recorded because it cuts against this session's own arm, not despite that.

Its trigger is stated: a canine measurement showing an infused effector product's expansion
ceasing before the clearance time computed above would refute the arm outright.

Separately confirmed: `PERSISTENCE_SWEEP_DAYS = (1.0, 1000.0)` is a **declared sweep**, not a
measured bracket. The repository owns no cellular-product persistence figure.

## Finding 4 — the governing horizon had no owner

`GOVERNING_HORIZON_DAYS = 1218.0` is the first constant in the repository to own the 1218-day
censored canine horizon from PMID 37756055. Four modules carry it as a bare inline literal or a
default argument: `l6_steroid_substitution`, `l6_in_situ_expansion`, `l6_predicate_composition`
and (at 20000 d) `l6_quadruple_intrathecal`'s long-horizon sibling. A test now pins that exactly
one module owns it.

The consolidation is **named and not performed**: report 207 imports report 206, so report 206
cannot import the constant back without an import cycle. This joins the thirteen
`LYMPHOMA_BAR_PER_DAY` definitions and the three `BACKBONE_KILL_SWEEP` definitions on the list of
consolidations this program has named and not done.

## The sweep

`sweep_expansion_duration()` sweeps the serial killing capacity across
`effector_burden_coupling`'s derived bracket at the pessimistic 10⁻⁶ delivery corner and returns
**ROBUSTLY_CLOSED at 1.0000**.

**That is not a closure, and this report does not use it as one.** It is guarded in the module
docstring, in four `contingent_on` entries, in the limits, in the claim note, and by a dedicated
test asserting the route stays PARTIAL alongside the unanimous verdict. What it says is narrow:
*given* report 206's expansion fold applied in vivo — which this report annotates as a
quantity-class transfer and does not repair — the capacity is not what decides the arm. The
expansion fold is.

## What this does not establish

Eight limits are enumerated in `what_the_duration_requirement_does_not_establish()`. The
load-bearing ones: it does not close L6; it does not repair report 206's span; the capacity is
derived and declared a lower bound; the model has no contraction term at all, so it prices how
long expansion must *last*, not what ends it — which is exactly the quantity PMID 42905522 bears
on and the quantity nobody has measured in a dog.

## Status

L6 remains PARTIAL on two unmet conjuncts (`barrier`, `magnitude`). Nine routes closed, none
open. Program verdict **NOT DURABLE**, read from `program_closure_summary()`, not asserted.

## Next

Unchanged from report 205, and now overdue: `_decide_l6` still decides on a **CNS** sweep while
reports 120, 126, 133 and 180 put the binding sub-compartment in **peripheral nerve**. Restating
L6's conjuncts about endoneurial reach — and merging the two conjuncts report 205 showed are two
estimators of one quantity 31.9% apart — is a change to the route's deciding predicate and to the
four tests that pin the current bracket. It should be done on its own, not folded into a report
that also makes four findings.
