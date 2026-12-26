# Report 252 — A flux model of the basal engulfment stage rules out the contact-limited leg

**Claim level:** computationally_predicted (negative-leaning result; sets no clearance value, moves
no route).
**Route:** L6 (immunophagocytic priming arm), lymphoma. **Verdict unchanged:** PARTIAL / programme
NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_basal_stage_is_not_contact_limited`.

## The task

Report 251 reduced L6's whole priming-arm residue to one biophysical quantity: is the basal,
myosin-independent engulfment **throughput** contact-limited (report 169's conservative *myosin*
reading, which fails the governing stratum) or capacity-reachable (report 169's *scaffold* reading,
which clears it at report 250's sub-day realised induction)? The ROADMAP named the next step as a
modelling task, not a measurement: build the actin-flux model of the myosin-independent zippering
rate. This report builds it.

## Why the conservative reading was only ever about a stock

Report 169's conservative reading rests on one measurement (PMID 18332220): synaptic F-actin
*enrichment* tracks the initial contact rather than the ultimate phagocytosis level, and is unchanged
while phagocytosis changes two- to threefold. Report 169's own limit 1 flagged the gap it leaves:
**F-actin localisation invariance is not actin throughput invariance.** Enrichment is a *stock*;
throughput is a *flow*. A branched, treadmilling network holds a constant stock at any turnover rate,
so an invariant enrichment places no ceiling on polymerisation throughput — the quantity that sets
the internalisation rate and the quantity a trained metabolic capacity increase would act on.

## The three candidate limits, and the one capacity reaches

The basal stage is Arp2/3-branched-actin pseudopod zippering. Its advance can be limited three ways:

| limit | set by | reached by a capacity increase? |
|---|---|---|
| contact | ligand density, receptor lateral diffusion | no |
| polymerisation flux | G-actin pool, barbed-end density, ATP (PMID 34740960) | **yes** |
| membrane tension / load | cortical tension; network at/near stall | only below stall and below barbed-end saturation |

Only the middle limit is the scaffold reading; the contact limit is report 169's conservative reading.

## The contact leg does not survive

At the advancing edge the next ligand sits a spacing `s` ahead. Two timescales compete:

- **capture** by two-dimensional receptor diffusion: `τ_bond ≈ s² / (4 D_R)` (the 2-D first-passage
  log factor is dropped, which *shortens* capture and so argues *against* this report's lean — a
  conservative simplification);
- **advance** of the network over that spacing at the measured pseudopod velocity: `τ_poly = s / v`.

They cross at `s* = 4 D_R / v`. With transferred membrane-protein lateral diffusion
`D_R ∈ [0.02, 0.1] µm²/s` and measured phagocytic-cup pseudopod velocity `v ∈ [0.1, 0.3] µm/s`, the
crossover spacing is **0.27–4.0 µm**. Physiological opsonin spacing is tens of nanometres
(0.01–0.1 µm). Even the most contact-favouring corner (fastest advance, slowest diffusion) puts the
crossover at 0.267 µm — still above the *sparsest* physiological opsonin spacing. To be
contact-limited an edge would need ligand sparser than ~0.27 µm (below ~14 ligands/µm²), far sparser
than any density that yields a measurable phagocytic index. At a representative mid-box point
(`s = 50 nm`, `v = 0.2 µm/s`, `D_R = 0.05 µm²/s`) advance is **20× slower** than capture.

So bond capture is faster than advance by one to two orders of magnitude across the whole parameter
box: the basal advance is **not contact-limited**, and F-actin localisation invariance (a contact-set
*stock*) is fully consistent with a capacity-reachable *throughput* (a flow). The contact leg of the
conservative reading does not hold.

## What is left: the tension/stall leg, now narrowed to one quantity

Ruling out the contact leg leaves the conservative reading resting entirely on the tension/stall leg.
The elastic Brownian ratchet gives a single filament an unloaded velocity `v_free = k_on·c·δ`; with
canonical barbed-end elongation (~11.6 µM⁻¹s⁻¹, transferred), a free-actin pool of order 20 µM and a
monomer increment of 2.7 nm, `v_free ≈ 0.63 µm/s`. The measured cup advance (0.1–0.3 µm/s) sits below
that, so the edge runs **under load** — but engulfment completes, so it is **below stall**. Below
stall, more barbed ends and more G-actin raise velocity *and* raise the stall force together, so a
trained capacity increase reaches the advance — **unless** the leading edge is already saturated for
engaged barbed ends per unit membrane. Whether the edge is barbed-end/membrane-crowding saturated is
the single quantity the residue now reduces to, and it is unmeasured.

## Decision

The model **leans to the capacity-reachable (scaffold) reading** — it removes the contact leg and
weakens the tension leg — but a lean built on transferred, order-of-magnitude constants and one
unresolved saturation quantity is **sub-bar**. Per invariant 7, a rigorous model that does not meet
the bar is reported as it stands: **L6 stays PARTIAL and the programme NOT DURABLE.** No clearance
value is set; `binding_subcompartment().cleared_systemically` and `.is_served_under_the_bar` remain
`False`; no route is moved.

## Limitations

- Every constant is transferred human/in-vitro phagocyte biophysics (membrane-protein diffusion,
  pseudopod velocity, actin elongation), order-of-magnitude, used only to a one-to-two-order margin.
  None is canine. The governing stratum's canine opsonin surface density is unmeasured.
- Capture is modelled as diffusion-limited 2-D search. A reaction-limited capture only lengthens
  `τ_bond` and narrows the margin; the dropped log factor runs the other, conservative, way. The
  margin, not the precise capture model, carries the conclusion.
- The flux-vs-tension step rests on "the edge runs below stall", which engulfment completing supports
  but does not quantify for the governing stratum. The barbed-end/membrane-crowding saturation
  quantity is unresolved and is the new residual.
- This concerns the immunophagocytic arm only. The binding stratum also carries a MEASURED canine
  refutation of the *direct-penetration* arm (PMID 40702997), which this report does not touch.
- Full limits in `what_this_model_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_basal_stage_is_not_contact_limited import decide_the_basal_regime
d = decide_the_basal_regime()
assert d["contact_leg_ruled_out"] is True
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: stage decomposition and conservative reading, report 169
(`l6_attribution_by_saturation`, PMID 18332220, 34740960); reduction to one quantity, report 251
(`l6_the_residue_is_one_biophysical_question`). Actin biophysics is canonical and transferred
(Pollard, J Cell Biol 1986; Mogilner & Oster, Biophys J 1996; Herant, Heinrich & Dembo, J Cell Sci
2006).
