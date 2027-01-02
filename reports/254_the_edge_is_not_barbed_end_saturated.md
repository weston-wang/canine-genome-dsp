# Report 254 — The leading edge is not barbed-end saturated, and the flux chain's terminal state

**Claim level:** computationally_predicted (resolves report 252's residual; sets no clearance value,
moves no route).
**Route:** L6 (immunophagocytic priming arm), lymphoma. **Verdict unchanged:** PARTIAL / programme
NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_edge_is_not_barbed_end_saturated`.

## The residual report 252 named

Report 252 ruled out the contact-limited leg of report 169's conservative reading and left the flux
(scaffold) reading gated on one quantity: is the pseudopod leading edge already **saturated** for
engaged, force-transmitting barbed ends per unit membrane? Below that saturation, a below-stall
branched network gains velocity from more barbed ends and more G-actin, so a trained metabolic
capacity increase reaches the advance (scaffold). At saturation, added filaments cannot engage the
membrane and capacity does not reach velocity (myosin). This report models the quantity.

## Neither saturation mode holds

- **Steric.** Close-packing filaments of ~7 nm diameter gives a ceiling of order
  2×10⁴ barbed ends/µm² (`steric_barbed_end_ceiling_per_um2(7.0) ≈ 20408`). Observed leading-edge
  barbed-end densities (lamellipodia, phagocytic cups) are of order 10²–10³/µm² — one to two orders
  below the ceiling. There is room to add force-transmitting barbed ends; the edge is not sterically
  saturated.
- **Monomer competition.** Adding barbed ends at a *fixed* G-actin pool would divide the monomer
  flux and need not raise velocity. But the trained-capacity axis is not a fixed pool: it raises
  G-actin synthesis and profilin-actin availability as well as Arp2/3 nucleation (PMID 34740960), and
  a branched network adapts its density to load and co-limits on nucleation and monomer (Bieling et
  al., Cell 2016). The competition is relieved by the same axis that adds the ends.

With report 252's below-stall result, the residual resolves **in the scaffold direction**: a capacity
increase reaches the basal, myosin-independent engulfment throughput.

## Where the flux chain lands — and why it still does not close

Every biophysical leg of report 169's conservative reading has now been modelled, and each leans
scaffold:

| leg | report | result |
|---|---|---|
| induction speed | 250 | the coupled timescale clears; realised induction is sub-day |
| contact vs flux | 252 | not contact-limited (capture faster than advance by 1–2 orders) |
| edge saturation | 254 | not sterically saturated; below stall; monomer competition relieved |

The flux chain is **internally resolved toward the reading that clears the governing stratum.** It
still does not close the route, for two explicit reasons that are *not* measurement-deferrals:

1. **Every constant is transferred** — order-of-magnitude human/in-vitro phagocyte and actin
   biophysics, used only to one-to-two-order margins. None is canine, and the governing
   MGMT-proficient stratum's canine opsonin surface density is unmeasured.
2. **A model cannot override a measured titration.** Report 169's attribution is weighted by *counted
   independent convertibility titrations* — two for myosin (NMM IIA abundance; blebbistatin ATPase),
   zero for the actin stage. This chain supplies a *modelled* convertibility argument for the actin
   stage, not a titration, so under report 169's own declared rule the measured balance still tilts
   to myosin. Overturning it needs a measured actin-throughput convertibility, which the programme
   does not have and this chain does not manufacture.

A rigorous model that lands favourable but sub-bar is reported as it stands (invariant 7). This is
the **terminal state of the flux-modelling line** for the priming arm: favourable on every modelled
leg, closable only by a measurement the chain is not entitled to assume. **L6 stays PARTIAL and the
programme NOT DURABLE.** No clearance value is set and no route is moved.

## Limitations

- The scaffold reading is leaned-to on every leg, not proven; report 169's measured titration balance
  still tilts to myosin.
- All constants transferred, none canine; the monomer-competition relief is argued, not quantified.
- A measured actin-throughput convertibility (ideally canine) *would* change the picture — and it is
  exactly what the programme lacks; the modelling cannot substitute for it.
- Concerns the immunophagocytic arm only; the direct-penetration arm carries a separate MEASURED
  canine refutation (PMID 40702997).
- Full limits in `what_this_edge_model_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_edge_is_not_barbed_end_saturated import decide_the_edge_saturation
d = decide_the_edge_saturation()
assert d["capacity_reaches_velocity"] is True
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: residual and below-stall result, report 252 (`l6_the_basal_stage_is_not_contact_limited`);
induction resolution, report 250; attribution and titration weighting, report 169
(`l6_attribution_by_saturation`, PMID 18332220, 34740960). Actin-network mechanics canonical and
transferred (Mogilner & Oster, Biophys J 1996; Bieling et al., Cell 2016).
