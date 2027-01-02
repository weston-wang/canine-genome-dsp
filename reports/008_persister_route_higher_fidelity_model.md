# 008 — Drawing-board pass on the persister/dormancy route (L5): new combination search + higher-fidelity model

**Status:** completed (research sweep + model upgrade; the route stays OPEN, now quantified).
**Scope:** L5 "drug-tolerant persister / dormancy", the route OPEN in nearly every disease
and the one all three closure branches named the real, non-construction-closable gap.
**Directive:** for each open route, find a different combination, upgrade the model to higher
fidelity, look for new research, do everything possible — holding the bar (real data OR a
rigorous model; no fabrication; negatives are first-class; durability is a conjunction).

## 1. New-research sweep (what actually exists in dogs vs in principle)

According to PubMed:

- **A different combination that targets the persister survival mechanism DOES have real canine
  data — and it is non-durable.** A phase I trial gave autophagy inhibition (hydroxychloroquine,
  HCQ) + doxorubicin to 30 pet dogs with spontaneous non-Hodgkin lymphoma: pharmacodynamically
  confirmed autophagy blockade in tumours (≈100× plasma HCQ accumulation), ORR 93.3%, but median
  PFI only ~5 months — *comparable to single-agent doxorubicin* — single-arm, authors explicitly
  calling for randomized placebo-controlled trials (Barnard et al. 2014, *Autophagy*,
  [DOI](https://doi.org/10.4161/auto.29165)). So the canonical persister-survival axis (autophagy)
  was engaged in dogs and did **not** translate into a durability gain. This is a MEASURED-but-
  sub-bar persister probe, not a closure. (Already wired into `lymphoma_escapes` chop-L5.)
- **The persister vulnerability is mechanistically well-characterised — but only in human/mouse.**
  Drug-tolerant persister (DTP) cells depend on lipid-peroxide detoxification (GPX4) and fatty-acid
  oxidation, making them ferroptosis-vulnerable; GPX4 loss prevented melanoma-xenograft regrowth,
  and disrupting fatty-acid oxidation (etomoxir) cut persister frequency (Kumar 2026, *J Bioenerg
  Biomembr*, [DOI](https://doi.org/10.1007/s10863-026-10149-3); Di Dio 2026, *Front Oncol*,
  [DOI](https://doi.org/10.3389/fonc.2026.1872103)). A hepatocellular example maps the
  PPP1R15B→ATF4→GPX4 axis that sustains tolerance and shows its pharmacologic reversal re-sensitises
  persisters to ferroptosis in xenografts (Chen 2026, *Eur J Pharm Sci*,
  [DOI](https://doi.org/10.1016/j.ejps.2026.107434)). **None of this is canine.** Under invariant 2
  (canine is the reference; no silent human substitution) a ferroptosis-directed persister kill is a
  *named candidate mechanism*, not evidence that closes a canine route.
- **Canine OSA** persister biology: a subset of lines is autophagy-dependent and HCQ-sensitive
  *in vitro* (PMID 37724007) — preclinical, untested in dogs. Already in `osteosarcoma_escapes` L5.

**Net research finding:** the "different combination" for L5 is a debulking cytotoxic + a
persister-directed agent (autophagy inhibition today; ferroptosis induction as the emerging axis).
In dogs this has been tried only as HCQ+doxorubicin (lymphoma) and is non-durable; the ferroptosis
axis has no canine therapeutic data. L5 therefore stays OPEN — but the *reason* can now be made
quantitative, which is the model upgrade.

## 2. Model upgrade: single-compartment margin → two-state persister kinetics

`src/canine_onc/escape/persister.py` replaces the single-compartment `kill > bar` test (which
cannot even represent a non-dividing pool) with a two-state proliferating (`P`) / quiescent (`Q`)
system under therapy:

```
dP/dt = (g - kc - alpha) P + beta  Q
dQ/dt = alpha P + (-beta - tau*kc - kp) Q
```

`g` growth bar, `alpha` entry into persistence, `beta` reversion (wake-up), `kc` division-gated
cytotoxic kill, `tau∈[0,1]` the persister's residual sensitivity to it (`tau→0` = fully tolerant),
`kp` a persister-directed kill on `Q`.

**The result a one-compartment model structurally hides (derived, holds for all `alpha>0`,
`tau=0`):** the on-therapy decline rate is the dominant eigenvalue of the 2×2 matrix, and as
`kc → ∞` it converges to **`-(beta + kp)`**, not `-∞`. The maximum achievable eradication rate is
**capped at `beta + kp`**, independent of cytotoxic dose. With a division-gated cytotoxic alone
(`kp = 0`) the ceiling is `beta` — the rate dormant cells wake up — so **deep dormancy (small
`beta`) cannot be out-run by dose escalation.** Closing L5 requires lifting the cap: a persister-
directed `kp > 0`. `min_persister_kill(...)` returns the smallest `kp` that clears a stated burden
over a tolerable horizon (`kp_min = ln(10)·decades/T − beta`) — the quantified open condition.

This is the same discipline as the lymphoma branch's two-compartment CNS model (closure decided by
arithmetic, penetration swept and labelled), applied to the dormancy axis, and it explains the
branch's own L5 verdicts: the lymphoma SWEEP's "persister wall" and the ~1.16× shortfall are exactly
a `beta`-limited ceiling, and the HS branch's negative margin is the same ceiling with no `kp`.

## 3. Honesty guards (tested) and verdict

`persister_closure(...)` refuses to emit CLOSED/PARTIAL when (a) the canine kinetics are not measured
(illustrative/ASSUMED basis), or (b) there is no bar-meeting persister-directed kill, or (c) the
clamped decline does not beat the bar. The reported decline is clamped to `beta + kp` — you cannot
assert past the dormancy bottleneck. Three tests lock this (`test_persister_*` in
`tests/test_onc_escape.py`), including a numeric check that `on_therapy_rate → -beta` as `kc → ∞`.

**Verdict:** L5 remains **OPEN** across diseases. Canine persister kinetics (`alpha/beta/tau`) are
not measured, and the only canine persister-directed combination tested (HCQ+doxorubicin) is
non-durable; the ferroptosis axis is human/mouse only. What changed is fidelity and honesty: L5 is
now open with a *named, quantified* condition — a measured canine reversion rate, or a persister-
directed agent whose kill lifts the eradication ceiling `beta + kp` past the growth bar within a
tolerable horizon. No ledger route was promoted; the model makes the openness rigorous, not smaller.

## 4. Reproduce

`PYTHONPATH=src pytest tests/test_onc_escape.py -q` (44 passed). PMIDs/DOIs above were fetched from
PubMed in this session, not recalled. Canine data: Barnard 2014 (PMID 24991836); canine-OSA
autophagy PMID 37724007. Human/mouse mechanism: Kumar 2026 (PMID 43158955), Di Dio 2026
(PMID 42564157), Chen 2026 (PMID 41513008).
