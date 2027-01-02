# Report 223 — A fascicle is a guide, not a compass: the from-CSF route to distal endoneurium, refuted by a model

**Status:** computationally_predicted. **Route:** L6 (sanctuary), canine lymphoma.
**Act:** report 219's `UNTESTED` cell — the avenue it named as its own strongest unexplored one —
tested and **refuted for migration and diffusion**, with the one uncovered term priced.
**Verdict movement:** none. `binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the
programme stays **NOT DURABLE**.

---

## 1. The mechanism, before the arithmetic

A nerve fascicle is a one-dimensional **guide**, not a one-dimensional **compass**.

Contact guidance along endoneurial tubes turns a cell's three-dimensional walk into a
one-dimensional one. This model **grants** that, because confinement *raises* the chance of arrival
along the axis — so the modelling choice cannot be the source of the conclusion. What contact
guidance does not supply is **polarity**: a guide constrains the axis, a compass supplies the sign.

Only a gradient supplies the sign, and a diffusive chemokine gradient has a length scale
`√(D/k)`:

| chemokine half-life | gradient length scale |
|---|---|
| 15 min | 0.360 mm |
| 1 h | 0.721 mm |
| 6 h | 1.765 mm |
| 24 h | 3.531 mm |

The path to be covered is **150–250 mm**. The cue falls short of the path by **42-fold** at its most
generous. The walk is therefore undirected over more than 98% of its length.

## 2. The arithmetic, argued at the corner favourable to the route

Motility is taken at the most generous **measured** leucocyte figure — 12 µm/min with 5 min of
directional persistence, which is a T cell in lymph-node parenchyma, not a cell in dense connective
tissue. A cell in endoneurium would be slower. So the shortfall computed is a **lower bound** on the
shortfall.

```
motility coefficient  D = v²τ/2 = 0.5184 mm²/day
21-day RMS displacement  = 4.666 mm
required per-cycle reach = 0.8315%   (report 218's governing figure)  ln = −4.79
```

| path | σ to cover | ln(arrival) | shortfall **in the logarithm** |
|---|---|---|---|
| 150 mm | 32.1 | −517 | **108×** |
| 250 mm | 53.6 | −1435 | **300×** |

Meeting the requirement at 150 mm needs `D = 93.4 mm²/day`, **180× the generous coefficient** — a
cell speed of 360 µm/min at 1 min persistence, 161 at 5 min, and **46.5 µm/min even granting an
unbroken hour** of directional persistence. Neutrophils, the fastest leucocytes measured, peak
around 20–30 µm/min. **No parameter choice inside the measured range closes this**, which is what
makes it a refutation and not a wide bracket.

The sweep over the owned bracket — the anatomical path length — is **ROBUSTLY_OPEN at a closed
fraction of 0.0** across 2002 samples. The route fails at every point of its own parameter.

## 3. Why the governing path is the long one — the target's anatomy

Report 120's rule is about the **target** (report 218), and canine neurolymphomatosis is
anatomically heterogeneous. According to PubMed:

| site | PMID | reachable from CSF |
|---|---|---|
| spinal nerve roots and ganglia, intraspinal-subdural and intraneural | [40702997](https://doi.org/10.1111/jvim.70189) | **yes** — root-predominant |
| lymphoma confined to the left **femoral nerve**, complete limb paralysis | [21900543](https://doi.org/10.1177/0300985811419531) | no |
| peripheral nerve bundles infiltrated **in various organs** | [30129396](https://doi.org/10.1177/1040638718794765) | no |
| 37 dogs, six anatomic patterns; peripheral nerve frequent in PTCL | [27511313](https://doi.org/10.1177/0300985816658101) | not resolved |

One published pattern would be reached. The others include a named distal limb nerve and
distributed visceral nerve bundles, anatomically disconnected from the subarachnoid space. **A route
that serves the proximal pattern and not the distal ones does not serve the stratum.** The named
external taxonomy records peripheral nerve involvement as frequent without resolving proximal from
distal, so **no `stratum_fraction` is claimed** — and under the minimum rule the unresolved fraction
does not change the verdict.

## 4. The pivot, named rather than hidden

The refutation covers **migration and diffusion**. It does not cover **convection**. If endoneurial
fluid moves proximo-distally as bulk flow, a delivered cell is carried rather than crawling:

> **Pivot: 0.298 mm/h at 150 mm; 0.496 mm/h at 250 mm.** Above it, the cell reopens and this
> refutation is withdrawn.

Canine endoneurial bulk flow velocity is **not owned by this package and no value is asserted for
it here**. It is not swept between invented bounds either — a sweep over an unowned quantity
between made-up limits manufactures a `closed_fraction` with no content, which is report 197's named
defect class. A single pivot number is what a reader can act on.

**That one quantity is what stands between this cell and a closed refutation.**

## 5. Two side findings, inventoried rather than tuned away

### 5a. A false positive: the detector speaks about a non-defect

Adding `CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY = 1e-6 * 86400.0 * 100.0` took
`defect_class_audit.duplicate_ownership` from **14 findings to 15**. The fifteenth pairs it with
`mutation_supply.ANTIGEN_LOSS_RATE_PER_DIVISION` — a bracket `(1e-7, 1e-6)` whose upper end holds
the same bare literal. One is a diffusivity in cm²/s awaiting conversion; the other is a probability
per cell division. **They share a magnitude and nothing else.**

The detector keys on magnitude alone with no notion of dimension — exactly the
**unit-within-dimension** detector report 178 named and nothing has built. This is its first
demonstrated false positive from that blindness.

**The constant was not rewritten to hide the literal.** Tuning source to silence a detector is the
defect the audits exist to catch; report 219 set the precedent by hand-triaging two candidates its
own docstring raised rather than rewording them away. The count is repinned at 15 and the reason
recorded in `this_module_exposed_a_detector_false_positive()`.

### 5b. A false negative: the detector stays silent about a real one

The full suite then found a second instance of the same blindness, and the sharper one.
`kind_agreement_audit.constant_kinds` types every upper-case module-level constant whose name
matches one of its substring patterns, first match winning. **Three of this module's constants
match; one is typed correctly and two are not**, which is why
`the_blind_spot_hides_nothing()["constants_with_an_inferable_kind"]` moves **284 → 287**:

| constant | inferred kind | verdict |
|---|---|---|
| `CYCLE_DAYS` | `TIME_DAYS` | correct |
| `CHEMOKINE_HALF_LIFE_HOURS` | `TIME_DAYS` | **right dimension, wrong unit** — it is in hours; `half_life` is matched before `_days` |
| `CHEMOKINE_DIFFUSIVITY_MM2_PER_DAY` | `RATE_PER_DAY` | **wrong dimension** — an area per time is not a rate; the table reads the `_PER_DAY` suffix and cannot see the `mm²` numerator |

The asymmetry with §5a is the point. That one is a **false positive**: it fires, a human reads it,
and the cost is a triage line. This one is a latent **false negative**. `TIME_DAYS` and
`RATE_PER_DAY` are a *declared incompatible pair*, so a future comparison of the diffusivity
against a genuine per-day rate — the backbone kill rate, the growth bar — would be typed as
**agreeing**, because both operands would carry the same wrong label, and the detector would say
nothing. A detector that stays quiet about a real defect is worse than one that speaks about a
false one, and **the same missing notion of dimension causes both**.

No finding is raised today only because `gradient_length_scales_mm()` *divides* the diffusivity by
a decay rate rather than comparing it, so the mistyped constant never appears on either side of an
operator the scan inspects. That is luck, not design.

**Neither constant was renamed.** `_MM2_PER_DAY` and `_HOURS` state their units, which is what a
reader needs; the gap is in the pattern table, and renaming source to fit a table is how a table
stays wrong. Recorded in `the_kind_inference_mistypes_two_of_these_constants()`.

## 6. What this does not establish

Eleven limits. The load-bearing ones:

- **It does not close L6 or meet `binding_stratum_served`.** It refutes *one of the two routes* by
  which the conjunct might have been met. The open space shrinks; it is not discharged.
- **It does not cover convection** — §4, and that is not a technicality.
- It does not measure canine endoneurial leucocyte motility; the figures are lymph-node imaging
  granted at the favourable end.
- It does not establish what fraction of canine neurolymphomatosis is distal.
- It does not rule out a directional cue this model does not represent — haptotaxis, an electric
  field, a source distributed along the whole path. Each would still have to supply polarity over
  150 mm, and none is owned.
- **It does not rewire report 219's access table**, and the reason is a gap in that table's
  vocabulary: `ReachState` has no state for *refuted for two of three transport terms with the third
  unowned*. NOT_REACHED overstates it, UNTESTED understates it, so the cell stays UNTESTED and this
  module carries the finding. That is report 219's own lesson — five states against the two a
  boolean holds — recurring one state short.
- It leaves the **from-blood cellular cell** exactly where report 219 left it: existence
  established, magnitude unowned, physiological decomposition formally refused.

## 7. What remains of L6

Two things, and they are now both named precisely:

1. **The from-blood cellular cell** — existence established (neurolymphomatosis *is* lymphocytes
   entering nerve), magnitude unowned, three of four inputs without an owner and the denominator
   refused by report 140.
2. **The convective term priced here** — one velocity, one threshold, one direction.

---

**Provenance.** `endoneurial_migration_claim()` is graded **DERIVED**, scope `stratum` at 1.0, with
**three** stipulated inputs — lymph-node motility bounding endoneurial motility from above, no
directional cue beyond a diffusive gradient, and convective flow below 0.298 mm/h (**not
established**). Tagged `negative-result`, `avenue-closed`, `mechanism`.

According to PubMed, the canine anatomy is from Sisó et al. 2017 (PMID 27511313), Müller et al. 2025
(PMID 40702997), Schaffer et al. 2012 (PMID 21900543) and Nakagun et al. 2018 (PMID 30129396), DOIs
linked in §3.

**Direction.** 215/216 HARDER · 217 EASIER · 219 NEITHER · 220 EASIER · 221 NEITHER · 222 EASIER on
one conjunct. This report: **HARDER** — an avenue the programme was counting on is gone, and what
replaces it is one unowned velocity.
