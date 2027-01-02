# Report 220 — L6's barrier shortfall was a property of an ASSUMED ceiling, and the quantity is measured

**Status:** computationally_predicted (a measured transfer; the route is not moved)
**Module:** `canine_onc.escape.l6_measured_brain_equilibration`
**Route:** L6 (sanctuary), lymphoma. Conjunct `barrier`.
**Verdict effect:** none today. L6 stays PARTIAL; the lymphoma programme stays NOT DURABLE.
**Direction of the finding:** **EASIER** — the second in this sequence, after report 217.

## The shortfall, restated as a time

`_decide_l6`'s `barrier` conjunct needs compartment penetration whose pessimistic end reaches
**0.660**, and report 178's corrected bracket delivers **0.6134** — short by 0.0466 absolute and
**7.05% relative**. The conjunct's own `what_would_meet_it` names the only remaining lever: *"the
bracket's width is now the brain equilibration time alone, so narrowing it from below is the one
remaining lever: a tighter equilibration bound."*

Inverting the requirement through `pivot_equilibration_minutes` at report 178's 66-min chemical
half-life bound turns it into a statement about a time:

> the conjunct is met **iff** the brain equilibration time constant is at or below **49.05 min**.

The owned bound is **60 min**, and `cns_kinetics` documents it as **ASSUMED**: *"the range spans a
highly permeable lipophilic small molecule (minutes) to a sluggishly equilibrating one (an hour)."*
60 exceeds 49.05 by exactly the 7.05% the conjunct reports. **The shortfall was a property of the
assumption, not of the tissue** — and the equilibration time was the one quantity left in the chain
carrying no measurement at all.

## The measurement

According to PubMed: Blasberg, Patlak & Fenstermacher, *J Pharmacol Exp Ther* 195(1):73–83 (1975),
**PMID 810575** — ventriculocisternal perfusion of five isotopically labelled drugs in rhesus
monkey, with tissue diffusion concentration profiles analysed in caudate nucleus. (No DOI is
indexed for this record and it is not in PubMed Central.) They report:

| compound | ECF–transcapillary exchange half-time |
|---|---|
| **BCNU** | **0.8 min** |
| thiotepa | 1.0 min |
| hydroxyurea | **> 2 h** |
| methotrexate | **> 2 h** |

plus a BCNU periventricular distribution space of 64 µL/100 mg wet weight.

**The slow controls are what make the fast figure usable.** An assay that resolves two-hour
exchange in the same preparation is not reporting 0.8 min as its detection floor. The same
experiment separates lipophilic alkylators (sub-minute) from hydrophilic antimetabolites (hours) by
a **150-fold** demonstrated range — which is the physiological expectation and is what makes the
assignment credible.

**The units already match the package's own definition.** `BRAIN_EQUILIBRATION_MINUTES` is
documented as `τ_eq = V_b / PS`; an exchange half-time between a tissue space and blood across a
capillary is `t½ = ln2 · V/PS` for that same space, so `τ = t½/ln2` is the same quantity in the
same units — and PMID 810575 reports *V* alongside it. No dimensional bridge is invented.

**τ = 0.8 / ln2 = 1.154 min**, against an assumed ceiling of 60.

## The margin, which is how this is argued

The measured constant is **42.5× below** the 49.05 min the conjunct allows. Because a favourable
correction to a load-bearing bound is indistinguishable from tuning unless its margin is sized, the
finding is stated with an explicit adverse penalty rather than as a point estimate:

- `ADVERSE_TRANSFER_INFLATION = 10.0` inflates the measured constant before sweeping;
- the resulting penetration bracket is **0.8919 – 0.9880**;
- the pessimistic end, *after* the tenfold penalty, still clears 0.660 with **4.25×** to spare;
- the sweep is **ROBUSTLY_CLOSED at a closed fraction of 1.0** over 2002 samples.

**The figure to argue with is the breaking factor: 42.5.** Not that the transfer is imperfect — the
margin is sized for imperfection — but a measured brain equilibration time constant for a
chloroethylnitrosourea *above the allowance*, in any species.

## Three transfers, and their directions

1. **Species** — rhesus monkey → dog. **Not argued tight**; absorbed by the margin. No canine
   measurement is claimed and none is needed at a 42.5-fold breaking factor.
2. **Agent** — carmustine (BCNU) → the programme's nitrosourea. **Conservative.** Lomustine is
   *more* lipophilic than carmustine, so its permeability–surface product should be at least
   BCNU's and its equilibration time constant *at most* BCNU's. Applying BCNU's figure to it is an
   **upper bound** on the time constant, which is the direction the conjunct needs bounded.
3. **Direction of flux** — brain ECF→blood (efflux), used to bound blood→brain (influx). **This is
   the one transfer that could run adverse.** For passive diffusion the permeability–surface
   product is a property of the barrier, not of the gradient, so the same PS governs both; an
   ATP-binding-cassette efflux transporter would make measured efflux faster than influx. That
   asymmetry would have to be ~40-fold to decide, which for a small, uncharged, highly lipid-soluble
   non-substrate is not a credible figure. **Declared** in `the_symmetry_assumption()` and carried
   in the claim's `stipulated_inputs` as the single load-bearing step here that is not a measurement.

## What this does NOT do

**It does not close L6, and it does not address the barrier of the stratum that governs.** Report
208 established that the penetration this conjunct names is **systemic-to-CNS**, serving the
intravascular/intraparenchymal stratum and **not** the binding peripheral-nerve stratum — whose own
barrier report 216 measured separately and adversely (PMID 8235811). Meeting `barrier` takes L6's
unmet conjuncts from **three to two** and leaves `magnitude` and `binding_stratum_served` exactly
where they were.

`_status_from_conjunction` is **monotone downward**, so even a ROBUSTLY_CLOSED barrier sweep yields
PARTIAL while any conjunct is unmet. There is no path from this measurement to a CLOSED L6 **by
construction**, not by discipline.

## And it is not wired, on purpose

The route's live bracket and sweep are **untouched**: `corrected_phi_bracket()[0]` still returns
0.613447 and the route's sweep is still PARAMETER_SENSITIVE at 0.8447. `what_wiring_this_would_touch()`
inventories the act:

**Not touched:** `cns_kinetics.BRAIN_EQUILIBRATION_MINUTES` (the assumed span stays, with the
measurement recorded beside it); `measured_phi_bracket()`, whose nine unadjudicated consumers carry
96 test-pinned conclusions (report 201's separate debt); `corrected_phi_bracket()` and its thirteen
readers.

**Would be touched:** the conjunct's `met` flag and evidence; the route's deciding sweep;
**6 test assertions** that read the live conjunct set or the live sweep; and **21 recorded
conclusions** across the package's prose and structured fields that name `barrier` among L6's unmet
conjuncts, spread over the 33 modules that mention an unmet conjunct.

Re-blessing twenty-one recorded conclusions by moving one parameter is the defect report 199 built
its gate against, and `measured_phi_bracket()` deliberately still returns its retired reading for
exactly that reason. The package's own precedent is report 178 finding the correction and report
200 wiring it only after the predicate defect was separately fixed. **The wiring is the next act,
and it is an adjudication rather than an edit.**

## Falsification

- A measured brain equilibration time constant for a chloroethylnitrosourea **above 49.05 min**, in
  any species, reinstates the shortfall.
- A demonstrated ~40-fold efflux/influx asymmetry for a chloroethylnitrosourea at the brain
  capillary does the same.
- A measurement showing lomustine **less** permeable than carmustine would break the agent transfer's
  conservative direction, though not the species or flux legs.

## Limits

Thirteen, in `what_the_measured_equilibration_does_not_establish()`. The load-bearing ones: no
canine measurement is supplied; the figure is read from PMID 810575's **indexed abstract** (the
primary article is not in PubMed Central and was not retrieved, so no error bounds it may state are
in hand and none is asserted); the tenfold inflation is a **declared penalty, not a confidence
interval**; the efflux→influx symmetry is stipulated; the agent transfer rests on relative
lipophilicity with no measured lomustine brain permeability cited; report 201's debt is untouched;
and the 66-min chemical half-life bound this is combined with is itself report 178's one-sided
inference from three human CSF observations, not re-audited here.

**This is the second EASIER finding in a sequence of mostly HARDER ones, and the asymmetry is itself
worth suspicion.** It is recorded with its breaking factor precisely so a reader can attack the
number rather than the direction.
