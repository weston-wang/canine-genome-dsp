# Report 250 — the induction half-time is the fast end of one coupled timescale, not a measurement

**Route:** L6 (peripheral-nerve / CNS sanctuary), canine lymphoma.
**Status:** L6 **PARTIAL**. Programme **NOT DURABLE** (9 closed / 1 partial / 0 open).
**Kind:** a model that collapses report 164's parameter-sensitivity, from the platform's own work.
**Module:** `canine_onc.escape.l6_induction_persistence_coupling` (16 exports, 8 tests).

## The flag this report answers

Report 164 swept report 162's activation model `dA/dt = u(1-A)E − λA` over two axes — the induction
half-time `ln2/u` (0.1–4.0 d) and the state persistence `ln2/λ` — **independently**, and returned
`PARAMETER_SENSITIVE`. Report 249 and the roadmap then recorded the induction half-time as L6's
priming-arm residue, framed as a quantity an assay would supply. **This project runs no wet lab, so
that framing is a modeling task, not a terminal state.** Invariant 7 closes on "real data OR a
rigorous model." This report builds the model.

## The two timescales are one state

`u` and `λ` are the switch-on and switch-off of the same molecular state. A primed or trained state
**switches on faster than it switches off** — otherwise it never accumulates. So induction and
persistence are positively correlated across mechanisms, and report 164's worst fear — a *slow*
induction paired with a *short* persistence — is the **anti-correlated corner**, which no mechanism
occupies. The two mechanisms that can carry the enhancement each sit on the correlated locus:

- **acute LRP1/calreticulin engulfment**: the eat-me signal appears on the target within **1–4 h** of
  ER stress (the surface-calreticulin kinetics report 160 owns; peak 72 h), so the effector's
  enhanced-engulfment state switches on in hours, and the engulfment enhancement persists the **7–30
  days** report 165 measured;
- **trained/epigenetic**: histone reprogramming establishes over **days** and persists the **≥180
  days** report 163 measured.

## The residue is one bounded dimensionless ratio

Rewrite report 164's clearance condition. The primed state clears iff it switches on faster than it
decays by a factor

```
S(persistence) = persistence / threshold(persistence)
```

where `threshold` is report 164's own `largest_reference_induction_half_time` (the slowest reference
induction the worst region still clears). `S` is **bounded**:

| persistence (d) | required speed-up S |
| --- | --- |
| 7 | **64.96×** |
| 10 | 30.44× |
| 14 | 25.45× |
| 30 | 22.64× |
| 90 | 22.05× |
| 180 | **22.00×** |

It asymptotes to ~22× at long persistence and rises to ~65× only at the 7-day floor of report 165's
measured range. A priming or memory process outpaces its own decay by **one to two orders of
magnitude**, so the requirement is met with wide margin everywhere except the floor.

## Both mechanistic axes clear the measured range

- **Acute axis.** report 164's threshold at report 165's measured persistence floor (**7 d**) is
  **2.586 h**. An acute induction of 1–2 h sits below it and clears the **entire** measured range; a
  4 h induction does not. (Evaluated directly at the floor — the threshold rises with persistence, so
  clearing the floor clears the whole range.)
- **Trained axis.** At ≥180 d persistence report 164's threshold is 8.18 d, so report 162's **entire
  declared induction bracket (≤4.0 d)** clears; even a 7-day trained establishment clears at 180 d.

Monte Carlo over the two mechanistic axes (3 000+ draws, acute: persistence 7–30 d × induction 1–4 h;
trained: persistence 90–180 d × induction 1–7 d): **cleared fraction 0.907** (acute 0.99, trained
0.82), against report 164's uncoupled **0.3175** (read live from report 164's own Monte Carlo, not
transcribed). Coupling the two timescales nearly triples the cleared fraction. Reported as a range sweep, not a probability.

## The single residual corner

Persistence at report 165's **7-day floor** paired with an acute induction **slower than 2.59 h** does
not clear. Surface calreticulin appears within 1–4 h, so this corner is **marginal, not empty**. It
is the whole of what report 164's two-dimensional sensitivity reduces to under the coupling.

## What this report does not do

1. **Does not close L6.** The unmet conjunct is `binding_stratum_served`, a clearance boolean on the
   peripheral-nerve sub-compartment. Nothing here sets it. L6 stays PARTIAL, programme NOT DURABLE.
2. **Does not close the priming arm.** The induction half-time is only one of its residues. The
   **stage attribution** reports 165–169 left open — whether the trained enhancement accelerates the
   braked **myosin-execution** stage (sub-bar on the governing MGMT-proficient stratum, report 167,
   1.13× short even at full brake relief) or the **actin-scaffold** stage (clears) — is untouched and
   is now the **governing residue**.
3. **Does not serve the binding stratum.** A **measured** canine case (PMID 40702997) shows a
   BBB-penetrant lomustine-containing regimen clearing the CSF 38-fold while the dog died with
   complete intraneural infiltration. That refutes the **direct-penetration** arm (it carried
   lomustine). It does **not** refute the CD47-primed arm (that regimen lacked CD47 blockade), but it
   means the stratum is served by no arm whose evidence meets the bar, and this report adds none.
4. **Does not measure the induction half-time.** It shows it does not need measuring: it is the fast
   end of a coupled timescale, bounded by the mechanism, not a free parameter.
5. **Does not prove the coupling.** "Switches on faster than it decays" is a mechanistic stipulation;
   the 1–4 h acute and 1–7 d trained induction windows are grounded in ICD and trained-immunity
   kinetics but transferred, not canine.

## Credit

Threshold grid: report 164 (`l6_space_time_composition`). Activation model and induction bracket:
report 162 (`l6_effector_activation_memory`). Resident-pool persistence: report 163
(`l6_effector_persistence_ceiling`). Phagocytic-readout persistence: report 165
(`l6_opsonin_axis_transfer`). Surface-calreticulin kinetics: report 160 (`l6_priming_term`, PMID
32198351). New here: the coupling, the dimensionless speed-up invariant, and the residual corner.

## Verdict

Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No rate assigned, no
clearance value set. The induction sub-residue is closed by model; the governing residue is now the
stage attribution, and the binding stratum carries a standing measured canine refutation of the
direct arm.
