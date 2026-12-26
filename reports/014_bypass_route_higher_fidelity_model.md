# 014 — Bypass/reactivation route (L3): higher-fidelity two-node model

Reports 008 (persister/L5) and 009 (sanctuary/L6) upgraded two OPEN routes from a
single-compartment pass/fail to a kinetic model that *derives* the closure condition
and caps what any dose can achieve. This report does the same for the third route that
resists single-node reasoning — **L3, parallel-pathway / reactivation bypass** —
grounded in the canine melanoma finding surfaced in report 012.

## 1. Why L3 needs its own model

The margin test (`canine_onc.escape.margin`) inhibits one node and asks whether kill
beats growth. L3 is the escape where that framing fails: the tumour reroutes the
proliferative signal through a *compensatory* node, so hitting the primary node harder
never reaches zero. This is not hypothetical — it is measured in canine mucosal
melanoma: under the MEK inhibitor trametinib, resistant cells up-regulate cyclin **D2**
(from a cyclin D1 default) via PI3K/AKT/mTOR crosstalk and keep cycling; cyclin-D2
knockdown or mTORC1/2 inhibition restores sensitivity (Wei et al. 2025, *Cancers*,
[10.3390/cancers17142357](https://doi.org/10.3390/cancers17142357), PMID 40723239;
in vitro, 5 cell lines).

## 2. The model (`canine_onc.escape.bypass_kinetics`)

Normalise baseline effector flux (cyclin-D → RB-phosphorylation → S-phase entry) to 1,
split into a primary fraction `p` (MEK-sensitive) and bypass baseline `1-p`. Under
primary-inhibition fraction `m` and bypass-suppression fraction `s`:

    primary(m)   = p·(1-m)
    bypass(m,s)  = ((1-p) + c·m·p)·(1-s)
    total(m,s)   = primary + bypass
    proliferation(m,s) = g0 · max(0, total - θ)/(1-θ)

with `c ≥ 0` the **compensation gain** (bypass flux induced per unit primary flux lost)
and `θ` the cycle-entry threshold.

**Derived result (holds for all c>0).** As primary inhibition saturates (`m→1`, `s=0`)
the total flux does not fall to zero — it converges to a floor

    floor = (1-p) + c·p

independent of primary dose. If `floor > θ` the tumour keeps cycling at
`g0·(floor-θ)/(1-θ)` at any MEK dose. This is the exact analogue of the persister
`β+kp` cap and the sanctuary access-shortfall: **a single-node inhibitor has a hard
control floor set by the compensable reservoir.** Closing L3 requires co-suppressing
the bypass by at least

    s_min = 1 − θ/floor

(`min_bypass_suppression`), the quantified open condition handed to a trial designer.

## 3. Honesty guards (invariants 1, 2, 7) — all tested

`bypass_closure` returns OPEN, naming the floor and `s_min`, when:

- the canine *in-vivo* gain `c` / threshold `θ` are not measured (the Wei evidence is
  in-vitro) — the default, so melanoma L3 **stays OPEN**;
- no bar-meeting bypass-suppression agent is established (primary inhibition alone
  leaves proliferation at the floor rate);
- the chosen combination `(m,s)` leaves residual proliferation (`s < s_min`).

Only measured kinetics **and** a suppressor at `s ≥ s_min` produce CLOSED (and even then
it is *cytostatic* arrest, DERIVED-graded — eradication still needs the kill/persister/
sanctuary routes, which stay separately OPEN). Three new tests in
`tests/test_onc_escape.py` pin the floor result, the `s_min` condition, and each refusal
(49 escape tests, 172 full suite).

## 4. What this adds

- Melanoma L3 is no longer a one-line "bypass not targeted": it carries a named node, a
  candidate vertical combination, and now a **model** that proves MEK monotherapy cannot
  arrest proliferation and quantifies the minimum co-suppression — the decision-relevant
  output.
- Higher-fidelity models now cover **three** routes (L3 bypass, L5 persister, L6
  sanctuary), each proving its route's openness structurally rather than asserting it,
  and each refusing to close on illustrative/in-vitro canine inputs.
- No status changed (melanoma L3 stays OPEN); no new platform-vs-branch discrepancy.

Falsification target (unchanged, now quantified): a canine study measuring the cyclin-D2
compensation gain `c` in vivo and showing a MEK + mTOR/CDK4-6 combination at `s ≥ s_min`
holds net proliferation ≤ 0 would move L3 to a cytostatic PARTIAL; durable eradication
additionally needs the kill routes closed.
