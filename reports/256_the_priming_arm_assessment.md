# Report 256 — A consolidated, terminal assessment of the L6 priming arm

**Claim level:** computationally_predicted (aggregator; reads live verdicts, sets no clearance value,
moves no route).
**Route:** L6 (binding stratum), lymphoma. **Verdict unchanged:** PARTIAL / programme NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_priming_arm_assessment`.

## Why this report

Reports 160–255 priced the L6 immunophagocytic priming arm across ~95 reports. This one makes that
body of work legible in a single call: it reads the live verdicts and states where the arm stands,
what single measurement would move the route, and why L6 is faithfully PARTIAL until then. It computes
nothing new.

## Three binding-stratum arms; only one has headroom

| arm | status | headroom |
|---|---|---|
| direct small-molecule penetration | refuted by a MEASURED canine case (PMID 40702997) | no |
| antibody delivery into the compartment | penetrates worse; unassayed molecule-class transfer (report 246) | no |
| immunophagocytic priming | favourable on every modelled leg, sub-bar (reports 160–255) | **yes** |

The binding stratum's problem is compartment *access*: a BBB-penetrant lomustine regimen cleared the
CSF 38-fold while the dog died with complete intraneural infiltration (PMID 40702997) — penetration
is not clearance, and that refutation is shared by any systemic agent. The priming arm is the one arm
that sidesteps access: it primes the resident microglia already inside the compartment.

## The priming arm's sub-questions (read live)

| sub-question | report | disposition | leans |
|---|---|---|---|
| induction speed | 250 | fast; the coupled timescale clears | scaffold |
| contact- vs flux-limited | 252 | not contact-limited | scaffold |
| leading-edge saturation | 254 | not saturated; below stall; capacity reaches velocity | scaffold |
| attribution continuum | 255 | fast rows clear for a majority of the split | scaffold (measured weighting in the failing region) |
| magnitude transfer | 253 | existence CLEAN (microglia); magnitude CLASS_CHANGED | orthogonal |

Every **flux/attribution** leg (250, 252, 254, 255) leans to the reading that clears the governing
stratum.

## Why it is still PARTIAL — the single would-move-it measurement

Two reasons, both explicit and neither a measurement-deferral:

1. **Every biophysical constant is transferred human/in-vitro, none canine**, and the governing
   MGMT-proficient stratum's canine opsonin surface density is unmeasured.
2. **A model cannot overturn a measured titration.** Report 169's attribution is weighted by counted
   independent convertibility titrations — two for the myosin component, zero for the actin component
   — placing the evidence-weighted enhancement split in report 255's failing region. The flux chain
   supplies a *modelled* convertibility argument for the actin component, not a titration.

So the single measurement that would move the route is **a measured actin-throughput convertibility
in a trained (ideally canine) microglial phagocytic cup** — the titration report 169 has for myosin
and lacks for actin. The programme does not have it, and the modelling line is not entitled to assume
it. This is the **terminal state**: favourable on every modelled leg, closable only by that one
measurement.

## Verdict

L6 is **not moved**: PARTIAL. The programme is **NOT DURABLE** (9 closed / L6 partial / 0 open).
`binding_subcompartment().cleared_systemically` and `.is_served_under_the_bar` remain `False`. No
clearance value is set.

## Limitations

- The scaffold lean is across transferred models, not a measurement; it does not overturn report
  169's measured titration balance.
- Only one would-move-it measurement is **named**, not scheduled — this is an entirely computational
  programme.
- Completeness of arms is claimed only against the three enumerated; a mechanism not yet enumerated
  could exist.
- The binding stratum is not served by any arm.
- Full limits in `what_this_assessment_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_priming_arm_assessment import assess_the_priming_arm
a = assess_the_priming_arm()
assert a["every_flux_leg_leans_scaffold"] is True
assert a["is_served_under_the_bar"] is False
assert a["route_moved"] is False and a["route_verdict"] == "PARTIAL"
```

Credit: every verdict is read live from reports 160, 169, 246, 250, 252, 253, 254, 255 and the
programme summary; this module aggregates, it does not recompute.
