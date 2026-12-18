# 077 — What the escape-suppression feedback buys

**Status:** computationally_predicted. No route status changes. Ledger: 3 CLOSED / 6
PARTIAL / 1 OPEN → **NOT DURABLE**.

---

## 0. The question report 076 left open

Report 076 built the flux model and showed it closes with the NK arm at its priced
0.141/day. It did not ask the sharper question: **the flux model has a feedback the static
one lacks** — mutants are made at divisions, so a faster-clearing program generates fewer
escapees — so how much weaker an arm does it need? Report 073's 0.115967/day came from the
static corner audit. The flux figure should be lower.

## 1. A first answer that was wrong, caught by this platform's own rule

A 400-draw bisection put the flux pivot at **0.094020/day**. At 20,000 draws that rate
closes in 0.998800 of draws, not all of them. The rule of three at 400 draws bounds the
failure rate only at 3/400 = 0.0075, and the cell fails about 1 draw in 400–2,000, so the
small bisection returned a confident wrong answer — **7.9% low**.

This is the same defect reports 072–074 found three times and for which `rechecked_verdict`
exists. It appeared here in this module's own first estimate, which is the useful part: the
rule caught an error I had just made with the tool I built to catch it.

## 2. The verified pivot

Bisected at 20,000 draws per probe:

| probe (/day) | closing fraction | verdict |
|---|---|---|
| 0.101406 | 0.999950 | PARAMETER_SENSITIVE |
| **0.101484** | **1.000000** | **ROBUSTLY_CLOSED** |
| 0.101875 | 1.000000 | ROBUSTLY_CLOSED |
| 0.105000 | 1.000000 | ROBUSTLY_CLOSED |

> **`FLUX_CLOSING_RATE_PER_DAY` = 0.101484/day**, against the static 0.115967/day —
> **87.5%**, a relaxation of 12.5%.

## 3. What that is worth in practice

The feedback is real but modest. Where it helps is the retention budget:

| | static (report 074) | flux (this report) |
|---|---|---|
| required rate | 0.115967/day | 0.101484/day |
| required per-cycle retention, 7-day schedule | 0.989899 | **0.978141** |
| permitted loss per infusion | 1.01% | **2.19%** |

**The per-infusion loss budget roughly doubles** (×2.16). That is the practically useful
consequence: the escape-suppression feedback does not lower the bar much, but it makes the
schedule meaningfully more forgiving.

## 4. The 7-day schedule is still mandatory

| interval | ceiling at perfect retention | reaches 0.101484/day? |
|---|---|---|
| **7 d** | 0.130641 | **yes** |
| 10 d | 0.094062 | no |
| 14 d | 0.062708 | no |
| 21 d | 0.041805 | no |

The relaxation is not enough to admit a longer interval: 10 days caps at 0.094062/day,
which sits *below* the flux requirement by 0.0074/day. Weekly dosing remains a necessary
condition, as report 074 found.

(The near-coincidence is worth flagging: 10 days caps at 0.094062/day and the *unverified*
400-draw pivot was 0.094020/day. Had that estimate stood, this report would have concluded
that a 10-day schedule just barely works. It does not. The two numbers agreeing to four
figures is chance, and acting on the unverified pivot would have produced a clinically
meaningful wrong answer about dosing frequency.)

## 5. Where this leaves the ledger

Unchanged, and for the same single reason. Across reports 072–077:

| report | question | answer |
|---|---|---|
| 072 | does any arm subset eradicate? | no; 0 of 511 |
| 073 | does the combination hold at every escape corner? | no; 26 of 64 fail, all antigen-loss |
| 074 | can a canine-measured arm meet the requirement? | only at 7 days, retention ≥ 0.9899 |
| 075 | why does none of this close? | the static model has no escape dynamics |
| 076 | build the dynamics — does it close? | yes, 20,000/20,000, with that arm |
| 077 | how much does the feedback relax it? | 12.5%; loss budget doubles; 7 days still required |

The gating quantity has not moved: **canine NK repeat-infusion retention, which no study
reports.** What has moved is its threshold, from 1.01% to 2.19% permitted loss per
infusion — a target about twice as easy to hit, and still unmeasured.

## 6. Limitations

Inherits every limitation of `escape_flux` (report 076): twelve swept transition rates,
forward-only mutational flux, no epigenetic silencing, Bliss independence, a swept gross
birth rate. The pivot is specific to this arm table and to the NK trait profile
(`cns_access = 1.0`, `adherent_retention = 0.80`); a weaker profile needs a higher rate by
the delivered-rate invariance of report 072. The retention figures assume the geometric
attenuation model of report 074. Nothing here is evidence meeting the closure bar.
