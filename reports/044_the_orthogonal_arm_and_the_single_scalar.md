# Report 044 — The orthogonal arm, and the reduction of the lymphoma conjunction to one scalar

**Status:** computationally_predicted (simulation), with one MEASURED canine input transferred
across disease. **Not** a clinical recommendation.

Reports 040–043 built the parts. Report 043 ran them together over 64 states and found a hole:
16 of 64 states received **exactly zero** kill per day, because every arm in the designed program
is defeated either by chemo-resistance or by CD19/CD20 loss, and a cell carrying both traits is
invisible to all of them. This report fills that hole with the one mechanism class that is
orthogonal to both, and then reports what the filled program does and does not establish.

## 1. The arm

`dCelyvir` — ICOCAV17 oncolytic adenovirus carried in autologous mesenchymal stem cells.
Canine, measured, PMID:36600663: 2 of 7 evaluable dogs were partial responders with 76% and 86%
tumour-size reduction over 56 days of weekly systemic dosing. The repo already carried these
numbers in `trafficking_checkpoint.py`; this report prices them as a program arm.

Three properties make it the arm the 64-state simulation says is missing:

| property | why it matters here |
|---|---|
| not defeated by chemo-resistance | oncolytic replication and lysis share no mechanism with alkylators, antimetabolites, XPO1 inhibition or glucocorticoids, so the measured cross-resistant tail (PMID:38961691) does not bind it |
| not defeated by antigen loss | entry is by the virus's own receptor, not CD19 or CD20, so a dual-antigen-negative cell is not invisible to it |
| trafficking rather than penetrating | the MSC carrier reached intracranial tumour after **systemic** dosing in dogs — the one delivery property a small molecule cannot buy |

**The transfer, stated plainly.** The canine efficacy is in high-grade glioma, not lymphoma.
`evidence.py` sanctions a disease transfer when it is justified in writing and graded
TRANSFERRED, and no canine lymphoma oncolytic figure exists, so this transfer fills a void
rather than contradicting a native value. **No direction is claimed**, and the reason is
mechanistic and cuts both ways: delivery to nodal and circulating disease is *easier* than to an
intracranial tumour, but adenoviral entry depends on CAR/integrin expression and lymphoid cells
are notoriously CAR-poor, so replication permissiveness may well be *worse*. Those two effects
oppose each other. Rather than invent a direction, both readings of the magnitude are carried.

## 2. One measurement, two readings, opposite sides of the bar

| reading | construction | kill/day | vs bar 0.090 |
|---|---|---|---|
| conservative | take the measured **net** regression as the arm's incremental kill — the minimum the data supports | **0.0255** | 0.28× — **below** |
| generous | treat the measured net as `g − k` and solve for `k` using the canine lymphoma growth bar | **0.1251** | 1.39× — **above** |

The generous reading overstates the arm, because canine high-grade glioma almost certainly grows
more slowly than the lymphoma bar, so the inferred `k` is too high. The canine measurement does
not distinguish the two. **This single ambiguity decides the whole conjunction**, which is the
central result of this report.

## 3. What the filled program does

Hole, structurally: **closed under both readings.** `missing_arm()` returns `n_untouched = 0`.
No state in the 64 now receives zero kill. The formerly-dead state
`chemo_resistant + antigen_negative` goes from 0.0000/day to 0.0255 (conservative) or 0.1251
(generous) per day, systemic and CNS alike.

Ensemble, 256 draws, full μ range 1e-7…1e-6:

| reading | 365 d | 720 d | 1440 d | worst residual at 720 d |
|---|---|---|---|---|
| conservative | PARAMETER_SENSITIVE 233/256 | PARAMETER_SENSITIVE 233/256 | PARAMETER_SENSITIVE 233/256 | **5.887e+21** |
| generous | **ERADICATED_IN_ALL 256/256** | ERADICATED_IN_ALL 256/256 | ERADICATED_IN_ALL 256/256 | 7.921e-04 |

The conservative residual **grows** with duration — 1.8e11 → 5.9e21 → 1.4e43. That is the
signature of a positive net rate, and no amount of additional treatment time repairs it. A
program whose residual increases with exposure is not a program that is slowly working.

Per-route readout (`simulated_route_status`, 720 d) — the readout report 043 omitted:

| route | conservative | generous |
|---|---|---|
| L1/L3/L7 efflux, bypass, clonal | OPEN-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L2/L9 antigen loss, immune evasion | OPEN-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L5 persister | OPEN-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L8 niche / CAM-DR | OPEN-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L10 metabolic plasticity | OPEN-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L6 sanctuary / CNS | CLOSED-BY-SIMULATION | CLOSED-BY-SIMULATION |
| L4 apoptosis resistance | carried as a multiplier | CLOSED-BY-SIMULATION |

**This table is the argument for running the simulation at all.** Under the conservative reading
*five* routes read open — but they are not five failures. They are **one** failure reported five
times, because the single surviving state carries all five traits at once. The per-route ledger
structure cannot express that; it would log five independent gaps and invite five independent
fixes, when there is one state to kill. Conversely, routes the analytic ledgers record as
PARTIAL read CLOSED-BY-SIMULATION under the generous reading, because a route being closable
only at some sites does not matter if no cell ever occupies the states that exploit it.

## 4. The part the hole-filling does **not** buy — stated because it is the limit

Filling a hole structurally is not clearing the bar. `deepest_state_requirement()`:

- Even on the **generous** reading, **14 of 64 states remain below the bar**. The worst,
  `systemic:chemo_resistant+antigen_negative+quiescent+adherent`, gets 0.0500/day against a
  0.090/day bar — **1.80× short**.
- The orthogonal arm would need **0.2250/day** — 2.5× the bar — for every one of the 64 states to
  clear it on potency alone. That requirement is **invariant** between the two readings, because
  it is fixed by the retention multipliers (quiescent 0.50 × adherent 0.80 = 0.40) and the bar,
  not by the measured value: `0.090 / 0.40 = 0.2250`.
- The generous reading nonetheless eradicates in all 256 draws. It does so because **none of
  those 14 states is ever founded**: at the worst parameters tested (N₀ = 1e12, μ = 1e-6,
  resistant 0.10, adherent 0.63, plastic 0.60) 16 of 64 states have expected founder count below
  one cell, and 0 of the 14 sub-bar states is among the instantiated 48.

So the generous reading closes the conjunction **by the last-cell count of report 039, not by
potency**. That is a legitimate closure argument — it is a count, never odds — but it is a
*different* argument, and it fails the moment the presenting burden or the mutation supply is
larger than assumed. Reporting it as potency closure would be the same error report 043 caught
in its own first run: exponentiating a fractional cell, only in the flattering direction.

## 5. A methodological finding: a sparse ensemble manufactures closure

At 24 draws, `simulated_route_status` misses the dual-resistant escape in **2 of 5 seeds** and
reports every route CLOSED. At 48 draws it finds it in **5 of 5**. An under-sized ensemble does
not report uncertainty; it reports the wrong answer, and specifically in the direction that
flatters the program. `test_a_sparse_ensemble_manufactures_closure` pins both halves of that so
the guard cannot be silently removed.

## 6. Verdict

The ten-route conjunction for canine multicentric lymphoma is **not a ten-route problem**. Nine
routes fall to the designed program plus the tandem effector arm of report 041. The entire
conjunction reduces to **one scalar**: the gross per-day kill of a single non-chemotherapeutic,
non-antigen-directed arm against the dual-resistant clone.

- Above **0.090/day**, every route reads closed and the program eradicates in every draw by 365 d.
- Below it, the program's residual *grows* with time and every route reads open.
- For closure on potency alone, with no reliance on the founder count, that arm needs
  **0.2250/day**.

The one canine measurement bearing on that scalar (PMID:36600663) straddles the boundary
depending on how it is read. This is not a data gap in the sense invariant 7 refuses — the
measurement exists, it is canine, and it is quantitative. It is a **resolution** gap, and it is
sharp enough to be settled by a single experiment.

## 7. Falsification

Measure the per-day net regression rate of an MSC-carried oncolytic adenovirus against canine
B-cell lymphoma **that has already failed a CHOP-type protocol and lost surface CD20**. A
measured gross kill ≥ 0.090/day closes the conjunction as the simulation says; < 0.090/day
leaves it open no matter how long the program runs; ≥ 0.2250/day closes it on potency without
relying on any founder-count argument. One arm, one number, three distinguishable outcomes.

## Limits carried forward

- dCelyvir's canine efficacy is in **glioma, not lymphoma** (disease transfer, TRANSFERRED, no
  direction claimed), and the denominator is **2 of 7**.
- Adenoviral permissiveness in CAR-poor lymphoid cells is the specific reason the transfer may
  fail downward, and nothing here measures it.
- The quiescent retention 0.50 assigned to oncolysis is a modelling choice reflecting that lysis
  needs replication; it is not measured.
- The durations the conservative reading would require are **not** canine protocols (standard
  protocols run 19–25 weeks), and cumulative alkylator toxicity is unmodelled throughout.
