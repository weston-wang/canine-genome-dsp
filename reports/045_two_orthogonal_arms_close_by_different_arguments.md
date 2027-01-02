# Report 045 — Two orthogonal arms, two closure arguments, one named residual corner

**Status:** computationally_predicted, built on one MEASURED canine lymphoma trial. **Not** a
clinical recommendation.

Report 044 priced a single orthogonal arm, found it short of the 0.2250/day the worst state
needs, and left the whole conjunction hinging on how one measurement is read. **That framing was
too narrow, and this report corrects my own error: the orthogonal slot is itself a combination
problem.** Orthogonal arms add. The question was never whether one arm reaches 0.2250/day.

## 1. The second orthogonal arm needs no disease transfer

According to PubMed, Colosi et al., *J Vet Intern Med* 40(4), 2026, PMID:42525883
([DOI](https://doi.org/10.1093/jvimsj/aalag144)): 75 dogs with intermediate- to high-grade
**canine multicentric lymphoma** given L-CHOP plus low-dose-rate half-body radiotherapy (6 Gy,
8–14 cGy/min) without maintenance, against 115 L-CHOP controls — median PFS **532 d (95% CI
389–782) vs 296 d (260–331)**, median OS **752 d (526–963) vs 457 d (382–553)**, P < .0001.

Radiation is orthogonal to both hole-forming traits, and for reasons that are mechanical rather
than rhetorical:

- **Efflux cannot act on it.** P-glycoprotein transports xenobiotics; it does not transport
  photons. The 0.090/day bar (PMID:28357033) is a statement about drug exposure.
- **No antigen is addressed.** No CD19, no CD20, no receptor.
- **It is outside the measured cross-resistant tail.** PMID:38961691 measured rescue failure
  across CCNU, L-asparaginase/prednisone and rabacfosadine — all drugs. Extending that negative
  to ionising radiation would be a transfer outside the mechanism it was measured in.

And it is **not free**, which the module prices rather than waves past: interphase death in
lymphoid cells is p53/MOMP-dependent so **L4 bites it**; the oxygen enhancement ratio makes
hypoxic-niche cells 2–3× more radioresistant so **L8 bites it** (adherent retention is set to
1/3, the worst of the OER); and the field is anatomical, so L6 relief comes only from the
**cranial** half-body field — a point the trial corroborates, since delaying the caudal field
worsened both PFS and OS.

## 2. A discrepancy against the carried branch figures — reported, per the standing instruction

`lymphoma_escapes` carries, from another branch, "39% vs 8.7% at 2y; 18% vs 4.4% at 5y, n=75 vs
115, PMID 42525883". **Those percentages are not in the published abstract**, which reports the
medians quoted above. They may exist in the full text; I could not verify them, so nothing here
depends on them. `CARRIED_CLAIM_NOT_VERIFIED` records the disagreement, and a test pins it so the
flag cannot be silently dropped. Every number in this report derives from the verified medians.

## 3. The rate framing is an artifact — a negative result that shapes everything after it

The obvious move is to price radiation as a per-day arm and add it to the oncolytic. Doing so
gives a bracket of **0.0096–0.8805/day — 92× wide**. The width is not biological. It is the
delivery window sitting in the denominator.

Radiation deposits a **fixed depth** over a course that is essentially instantaneous against a
180–730 day program. Dividing that depth by an unmeasured window yields a number with the units
of a rate and none of the meaning of one — report 039's separation of scheduling from potency,
and report 044's separation of depth from rate, appearing a third time.

The consequence is sharp: **a one-time depth increment cannot close a state whose net growth
rate is positive.** It lowers the starting number; it does not change the exponent's sign. So
stacking radiotherapy onto the sub-bar oncolytic reading does **not** buy rate closure, and
`rate_framing_is_an_artifact()` says so in the code rather than leaving it for a reader to catch.

## 4. What radiation does buy: founder closure

Depth multiplies every surviving subpopulation, founders included, by `10^(−ΔL)`. Inverting the
PFS ratio (the backbone regrowth rate cancels, exactly as depth cancelled in report 034):

`ΔL = L_control × (PFS_ratio − 1)`

At the published point estimate (ratio 1.797) and the **shallowest** control depth (2 logs), that
is **+1.595 logs — a 39× founder reduction**, taking report 042's worst-case dual-resistant pool
from 11.45 cells to **0.29 cells: empty.** Pivots:

| quantity | value |
|---|---|
| depth needed to empty an 11.45-cell pool | 1.0588 logs |
| pivot PFS ratio at 2-log control depth | 1.5294 |
| pivot PFS ratio at 4-log control depth | 1.2647 |
| **published point-estimate ratio** | **1.7973** — clears both |
| largest burden emptied at 1.595 logs | 1.03e12 cells |
| largest burden emptied at 0.70 logs | 1.51e11 cells |

Over the **full 95% CI envelope** the unanimity sweep is PARAMETER_SENSITIVE (1461/2002), because
the least favourable corner (389/331 = 1.175) needs a 6.04-log control depth — outside report
041's bracket. On this platform PARAMETER_SENSITIVE is not closure, and it is not reported as one.

## 5. Closure is a disjunction, and the combination is what makes it one

The two arms close by **different arguments**, so either suffices alone:

- **Rate closure** — the orthogonal arm's gross kill clears 0.090/day, so the dual-resistant
  state shrinks whether or not it is founded.
- **Founder closure** — the depth arm drives the pool below one cell, so the state is never
  instantiated and its rate is irrelevant.

| oncolytic reading | radiation | closes? | by |
|---|---|---|---|
| conservative 0.0255 | point est. 1.595 logs | **yes** | founder count |
| generous 0.1251 | CI-floor 0.70 logs | **yes** | rate |
| generous 0.1251 | point est. 1.595 logs | **yes** | both |
| conservative 0.0255 | CI-floor 0.70 logs | **no** | neither |

This is the substantive gain over report 044. There, the verdict hinged on resolving one
ambiguous reading. Here it hinges on **either** of two conditions, and one of them is met on
published point estimates even when the other fails.

## 6. The ensemble — and a sampling error I made and caught

At 256 draws the conservative oncolytic **+ radiotherapy** returned ERADICATED_IN_ALL 256/256. At
**1024** draws, 2 of 4 seeds return PARAMETER_SENSITIVE (1022/1024, 1021/1024). My 256-draw
result was precisely the artifact report 044 had just documented, committed one step later.
**The 1024-draw figure is the reported one.**

All five survivors across both seeds share one signature:

- presenting burden **3.8e11–9.9e11** (top of the sampled range), and
- radiation depth **0.599–0.804 logs** — all below the 1.0588 required,

i.e. exactly the "neither condition met" corner. And duration makes it **worse**: worst residual
rises 4.95e8 (365 d) → 3.11e13 (540 d) → 5.34e18 (730 d). A positive net rate cannot be
out-waited, which is the third independent confirmation of report 039's theorem in this program.

## 7. Verdict

With both orthogonal arms, the canine lymphoma conjunction closes on the **published point
estimates of both arms**, by founder count, even taking the pessimistic reading of the oncolytic.
It fails only at a **named, measurable joint corner**: presenting burden above ~1.5e11 cells
*and* radiation delivering under ~1.06 logs of added depth. Against report 044 — where the
verdict rested entirely on an unresolvable reading of one number — the residual uncertainty is
now a two-variable region with both axes measurable in a single study.

Analytic per-route ledgers remain **unchanged and governing** (2 CLOSED / 8 PARTIAL / 0 OPEN,
NOT DURABLE). A simulation of a conjunction is a different claim from ten route verdicts.

## 8. Falsification

Two measurements settle the whole conjunction, and both are ordinary clinical endpoints:

1. **Depth.** Measure post-induction minimal residual disease by flow or PCR in dogs given
   L-CHOP ± LDR-HBRT. A ≥1.06-log difference in nadir closes by founder count at a 1.5e11
   burden; the required difference rises one log per decade of burden.
2. **Rate.** Measure per-day net regression of an MSC-carried oncolytic adenovirus against canine
   B-cell lymphoma that has failed a CHOP-type protocol **and** lost surface CD20. ≥0.090/day
   closes by rate, independent of burden.

Either suffices. Both failing is the only surviving corner, and a prospective randomised arm
would also remove the selection risk that the retrospective case-control design leaves behind.

## Limits carried forward

- PMID:42525883 is **retrospective case-control, not randomised**: allocation was not controlled
  and no sweep here removes that selection risk.
- The depth inversion assumes the post-induction regrowth rate is **common to both arms** — that
  is what lets it cancel.
- `L_control` (nadir-to-detection distance) is swept, not measured.
- Grade 3–4 toxicity occurred in 4.5% of administered treatments, with 39 dose reductions and 74
  delays over a 28-week protocol in a 30-dog subset; the simulation models **no** toxicity.
- The oncolytic arm's limits from report 044 all stand (glioma-not-lymphoma transfer, 2/7
  denominator, unmeasured quiescent retention).
