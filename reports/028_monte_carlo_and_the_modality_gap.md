# 028 — Monte-Carlo robustness, and the modality gap in the exhaustion proof

**Claim level: computationally_predicted.** Not a clinical recommendation.

This report answers two criticisms, both of which were correct.

## 1. The exhaustion proof did not cover every option

`combination_exhaustion` proves, by union-closure, that the mechanism classes reachable
by a drug combination are the union of its members' classes — so searching all 524,287
non-empty subsets of the therapy catalogue is an O(n) problem rather than O(2ⁿ). That
proof is sound. **What it covers is narrower than how it was reported.**

The catalogue is **18 small molecules and one enzyme**. It contains no immunotherapy, no
oncolytic virus, no cell therapy and no therapeutic antibody. So when the module returned
`Coverage.ABSENT` for L1 (efflux) and L5 (persister), the correct reading was *"no
cocktail drawn from these 19 agents reaches this axis"* — and it was reported as though
it meant *"no canine therapy reaches this axis"*. The module's own wording was properly
catalogue-scoped throughout; the overstatement was in the reporting of it.

The gap matters because immune effector kill is mechanistically **orthogonal to exactly
the axes the small-molecule catalogue cannot reach**:

| Axis | Why an immune effector reaches it |
|---|---|
| **L1** efflux | An antibody or T cell is not a P-glycoprotein substrate. There is nothing to efflux. |
| **L4** apoptosis | Granzyme B cleaves caspase-3/-7 **downstream of MOMP**, bypassing the anti-apoptotic buffer that gates a BH3-mimetic. |
| **L5** persister | Lymphocyte killing is **not division-gated**: a quiescent cell is killed as readily as a cycling one, so immune kill is a genuine `kp` term that lifts the `β + kp` eradication cap. |

These agents are obtainable in dogs, not hypothetical. According to PubMed: a
canine-chimerised anti-PD-L1 (c4G12/HFC-L1) was dosed in client-owned dogs with objective
responses in oral malignant melanoma and undifferentiated sarcoma
(PMID:28827658, [DOI](https://doi.org/10.1038/s41598-017-09444-2)); it was tolerated at
5 mg/kg q2w across mixed tumour types with a 10% ORR and a partial response in squamous
cell carcinoma (PMID:41083373, [DOI](https://doi.org/10.1292/jvms.25-0303)); and an
anti-canine-PD-1 antibody showed tumour control in a subset of seven dogs
(PMID:42274559, [DOI](https://doi.org/10.3390/cells15110966)).

`exhaustion_scope()` now states the limit in one sentence, `IMMUNE_REACHABLE_AXES` names
the three axes with their mechanistic reason, and a test asserts the catalogue-ABSENT set
is a subset of the immune-reachable set — so the gap claim cannot go idle.

## 2. Monte Carlo can decide a route without measuring anything

The standing objection to 140 UNCALIBRATED cells was that "no canine measurement of the
closing parameter" is a weak reason to abstain. It is. A parameter nobody has measured
still has a plausible **range**, and if the verdict is the same at every point in that
range, the route is decided without measuring it.

`escape.robustness` samples the unmeasured parameter log-uniformly across its full range
and reports:

* `ROBUSTLY_CLOSED` — closes at every sampled point;
* `ROBUSTLY_OPEN` — closes at no sampled point;
* `PARAMETER_SENSITIVE` — the verdict flips inside the range.

**This is not odds.** The forbidden move under AGENTS.md invariant 7 is "L4 closes with
probability 0.78". A mixed sweep returns PARAMETER_SENSITIVE and the route stays OPEN;
only a *unanimous* sweep decides anything, and unanimity is a deterministic statement
about the whole range, not a frequency. `closed_fraction` is retained for diagnostics —
to show where a boundary sits — and `robust_verdict` refuses to read it as a probability.
Two further guards: the sweep always includes both endpoints, and a range spanning fewer
decades than the caller declares is downgraded, so a narrow range cannot manufacture
unanimity.

### Applied to the first OPEN cell — anal sac carcinoma, L4

Same model, same swept parameter, two effector classes:

| Effector | Decades swept | Closed at | Verdict |
|---|---|---|---|
| BH3-mimetic alone | 6 | 50% of points | **PARAMETER_SENSITIVE** |
| Immune effector | 12 | 100% of points | **ROBUSTLY_CLOSED** |

The BH3-mimetic's kill is gated by the buffer, so its verdict genuinely does hinge on the
unknown — for that agent the measurement is needed. The immune effector's kill path does
not contain the buffer, so twelve decades of sweeping changes nothing. **That is a
decision reached with no measurement**, and it is a structural result a point measurement
could not improve on.

### But it is a coupling, not a closure

`closes_independently` returns **False**. An immune kill requires the effector to reach
and engage the cell, which is route **L9 (immune evasion)** — still OPEN, and with
canine ORRs of 10–14% it is plainly not closed in practice. So adding the modality does
not close L4, L1 or L5 outright; it **couples them to L9**.

That is a genuine reduction in the escape universe's dimensionality — three independent
open routes become one constraint — and it is reported as a coupling rather than banked
as three closures. Being invariant in the unmeasured parameter is necessary for closure
but not sufficient, and a test enforces exactly that distinction.

## Verdict

**144 OPEN / 83 PARTIAL / 23 CLOSED — unchanged.** What changed:

1. The exhaustion proof now states its own modality limit, and the "L1/L5 unreachable"
   claim is corrected to catalogue-relative.
2. There is now a way to decide routes without measurement, with the guards that stop it
   becoming odds, and it gives a real answer on the first OPEN cell.
3. The answer is a coupling to L9, which makes **L9 the load-bearing route** for three
   otherwise-stuck axes — a sharper target than the previous "140 cells need data".

The next concrete step this implies: enumerate the immune modality into
`THERAPY_CATALOG.json` as a first-class axis, then re-run the coupling analysis across
all 22 diseases. That is catalogue work, not a closure, so it is named here rather than
performed under cover of a methodology change.
