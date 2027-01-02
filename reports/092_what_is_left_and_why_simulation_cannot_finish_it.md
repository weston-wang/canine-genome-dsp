# Report 092 — what is left after the re-pricing, and why simulation cannot finish it

**Status:** computationally_predicted. **Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL
(L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.** This report promotes nothing and is a
negative result, which AGENTS.md treats as a first-class output.

Reports 085–091 worked the ledger from every direction the platform supports: combination pricing,
cell-death modality, coverage unions, persister and heterogeneity pricing, and the simulator's own
averaging defect. One route closed. This asks the remaining question directly — *for each route
that is not closed, what is the complete set of ways it could close, and which are foreclosed?* —
and answers it by enumeration, so "nothing further is reachable by modelling" is computed and
auditable rather than asserted.

## 1. Two levers, and only two

**Rate.** Report 091 priced its ceiling. At the MOMP-deficient end a conjunction-over-population
verdict must survive, the nine-arm program delivers **0.273496/day** against verdinexor's 0.270000
alone — **+1.3%** — because six of the nine arms are MOMP-dependent. A tenth MOMP-dependent arm
moves the conservative rate by its own rate × 0.01. **The rate lever is already spent.**

**Depth.** Drive the founder pool below one cell so the state cannot gate — the rule report 087's
own complement test established and report 090 applied. `radiation_orthogonality` prices the only
depth arm the platform has, half-body radiotherapy, at **1.0588 logs** from 75 dogs (PMID 42525883).

| state | founders @1e11 | logs to empty | available | emptied |
|---|---|---|---|---|
| dual-resistant (report 042) | 11.45 | **1.059** | 1.0588 | **yes** |
| L6 CNS seed (1e-4) | 1e+07 | 7.000 | 1.0588 | no |
| L7 subclone (0.01) | 1e+09 | 9.000 | 1.0588 | no |
| L7 subclone (0.10) | 1e+10 | 10.000 | 1.0588 | no |
| L8 adherent (0.30) | 3e+10 | 10.477 | 1.0588 | no |

Radiation's depth is matched almost exactly to the **dual-resistant** pool, which is tiny because
it is the product of two rare events. Every other state is a **common** state, needing **6.6× to
9.9×** more depth than exists. The depth lever closes nothing else, by six to nine orders of
magnitude rather than marginally. **Both levers are spent.**

## 2. The five remaining routes, by what actually blocks them

**(a) Foreclosed on coverage — no rate and no depth helps. L4 (OPEN).** Enumerated against PMID
42510591's five ferroptosis-defence axes plus four classical modalities: ferroptosis fails on
coverage (0.2685 at the measured GPX4 prevalence; the failure is **rate-independent**, verified at
55.84× the bar — reports 087/088); necroptosis on RIPK3 silencing, with zero canine lymphoma
records; pyroptosis on restricted gasdermin expression; complement/MAC lysis is MOMP-independent
but antigen-dependent, so L2's trait removes it. **The oncolytic is the only full-coverage
MOMP-independent arm in the program and delivers 0.0255/day against a 0.0645/day threshold — short
by 2.53×.** No modality clears both coverage and rate.

**(b) Foreclosed on rate AND depth. L8.** 0.002735/day against 0.099000 — short **36.2×**, needing
9.90/day on rate; 10.477 logs against 1.0588 on depth. L8 closes only if the protection depth falls
(by 22.08% at the 408-day horizon, report 085), which no priced arm supplies.

**(c) Blocked by a missing bracket, not biology. L5.** Two division-independent arms deliver
0.2400/day against 0.0284 — **8.46×** — closing above 11.8% of the priced rate. Report 091 refused
promotion because it needs either the declarative guard hole report 066 listed as accepted, or a
delivered-effector bracket that does not exist. **Nothing about L5 is unmodelled.**

**(d) Parameter-sensitive, by under ten percent. L6 and L7.** Both reduce to `bar/k` at the
conservative rate, **0.329072**. L6: **83.10%** of its derived bracket [0.19384, 0.99426] clears it,
up from 79.24% under the single-agent framing. L7: against the assumed 0.30 mean the requirement
misses by **9.7%**. Neither is a modelling gap; both are a range straddling a threshold.

**(e) Blocked by a missing model term. L10.** The co-inhibition term multiplies only the
compensatory re-routing of asparagine flux; glutamine has no term. Report 067 specified `q` and
refused to populate it, because a value would pass the type guards and violate invariant 1.

## 3. Why more simulation does not finish this

The criterion this repository enforces is that the condition hold at **every** point of the swept
range — `ROBUSTLY_CLOSED`, not a majority of draws. A Monte Carlo over a straddling range returns
the *fraction* that closes: **83.10%** for L6, **73%** for radiation's founder sweep, **90.3%** for
L7 at the mean. Each is `PARAMETER_SENSITIVE` by construction, and more draws return the same
fraction more precisely.

**Simulation computes the fraction; it cannot shrink the range.** Shrinking the range is a
measurement. For categories (c) and (d) the blocker is a bracket; for (a), (b) and (e) a narrower
bracket would not help either, because the failure is structural — a coverage gap, two exhausted
levers, a missing model term. `modelling_is_exhausted()` reports
`n_routes_blocked_by_a_modelling_gap: 0`, and a test holds the accounting to the live ledger: its
blocker set must equal the union of PARTIAL and OPEN exactly.

## 4. What each route needs instead

| route | what it needs |
|---|---|
| **L4** | an FSP1, GCH1 or NQO1 inhibitor existing at all, or any full-coverage MOMP-independent arm above 0.0645/day — a medicinal-chemistry fact, not a parameter |
| **L5** | a bracket for delivered antibody effector function in dogs — one number's range |
| **L6** | the delivered CNS penetration of this program, collapsing an 0.80-wide bracket to a point |
| **L7** | the **distribution**, not the mean, of retained backbone sensitivity in the subclone |
| **L8** | a mechanism reducing niche protection depth by 22.08% |
| **L10** | a CB-839 dose-response growth **rate** in canine multicentric B-cell lymphoma, identifying `q` |

L6, L7 and L8 still share the dominant unknown the platform named long ago — the backbone kill
rate — and report 091 settled that adding arms cannot move it, because six of the nine are
MOMP-dependent.

## 5. Limitations

- Nothing here is newly measured; every figure is carried from the module cited beside it.
- **The two-lever claim is about *this platform's priced arms*, not about oncology.** An arm class
  never priced here could supply rate or depth that does not currently exist, which is why L4's
  entry names the missing inhibitors rather than asserting none can exist.
- The founder counts use the independent trait frequencies `program_simulation` assumes, which
  report 090 flagged. Correcting that correlation would **raise** the counts and make the depth
  lever worse, not better — so the conclusion is conservative in that direction.
- L4's coverage enumeration is complete against PMID 42510591's five axes plus four classical
  modalities; a modality outside both lists is not covered by it.
- L6's bracket and L7's assumed mean are themselves unmeasured in dogs; the straddling fractions
  are therefore statements about the platform's own brackets, not about canine biology.

**Module:** `canine_onc.escape.closure_exhaustion`. **Tests:** 5, suite 654 passed / 2 skipped.
