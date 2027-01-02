# 104 — Nine routes were about the cell. One was about the map.

**Status:** computationally_predicted. L5, L7 and L10 move PARTIAL → CLOSED. **L6 does not move
and is not claimed to.** The lymphoma closure program now reads **9 CLOSED / 1 PARTIAL / 0 OPEN
→ NOT DURABLE**. The conjunction still fails, because a conjunction is not a score.

## What happened

Reports 102 and 103 closed L4 and L8 with the same arm and, on inspection, with the same argument
twice over: *the route's escape operates on the target's own machinery, and an arm that uses none
of that machinery is not discounted by it.* L4 is the mitochondrial pore. L8 is the apoptotic
threshold CAM-DR raises. In both cases the requirement was **removed** rather than met.

That turned out not to be a coincidence about two routes. Reading all ten by what each escape
actually acts on:

| Route | Escape acts on | Arm uses it? |
|---|---|---|
| L1 | drug efflux (ABCB1 substrate handling) | no |
| L2 | a targeting antigen (CD20) | no |
| L3 | a bypassed signalling node | no |
| L4 | the mitochondrial pore | no |
| L5 | the cell cycle (division-gated kill) | no |
| **L6** | **anatomy: the blood–brain barrier** | **yes** |
| L7 | retained sensitivity to the backbone | no |
| L8 | the apoptotic threshold raised by CAM-DR | no |
| L9 | immune effector availability | no |
| L10 | a metabolic dependency | no |

**Exactly one row says yes, and it is the one about geography rather than phenotype.** The ten
enumerated routes were never ten independent requirements. Nine are statements about what the
tumour cell does; one is a statement about where it is. An arm orthogonal to phenotype closes
nine of them and leaves the geographic route standing.

## The three closures

### L5 — persister / dormancy

Requirement: persister-directed kill ≥ 0.0284/day to clear 3 logs in 180 days at a 0.01/day wake
rate. Report 091 had already found that ADCC and CDC reach 0.240/day there, 8.46× the
requirement, and **refused to promote the route** because no bracket exists for delivered
antibody effector function and choosing one would be the defect reports 067 and 085 found
elsewhere. **That refusal stands and the gap it named is still open.** What changes is that a
different arm covers the same requirement without needing an effector-function fraction at all,
because it is antigen-independent and priced from a net clearance rate with a derived bracket.

Three anchors, not one:

1. **Mechanism.** Engulfment has no cell-cycle gate — the machinery is the macrophage's and the
   target contributes only surface ligands.
2. **Derivation.** Extinction of a two-state population requires the **slower stratum to have
   been cleared**. The rate inverted from disease-free survival at 200 days is therefore already
   a rate at which the quiescent stratum was emptied; discounting it again for quiescence
   double-counts — the same error class report 103 found in the niche.
3. **Canine anchor, independent of both.** Tingible-body macrophages, reported in large amounts
   in the deciding high-grade stratum (PMID 34438760, report 099), engulf **apoptotic** — hence
   non-cycling — lymphocytes in lymph node.

Decided against the **guarded** requirement 0.031214/day, not the bare 0.028376/day. Report 070
recorded "apply MARGIN_GUARD here for consistency" as a correction this route owed; closing it is
the moment to pay. Margin 11.59×; sweep ROBUSTLY_CLOSED 2002/2002.

### L7 — clonal heterogeneity

Requirement: the resistant subclone must retain ≥ 0.333 of **backbone** sensitivity at the top of
the backbone sweep, and 1.00 at the bar, where no fraction below unity suffices.

The arm is not the backbone. It shares no mechanism with efflux, nucleoside activation or DNA
repair, so a subclone retaining **zero** backbone sensitivity is still engulfed. This is more
than an argument from mechanism: **the load-bearing experiment contained no backbone at all** —
CV1-hIgG4 monotherapy, no chemotherapy, no opsonising antibody — so retained backbone sensitivity
cannot be load-bearing for a result obtained in its total absence.

**The specification was written before the arm was found.** Report 095 committed, into this
cell's own notes, that the remaining gap was "one MOMP-independent, antigen-independent,
division-independent arm at ≥ 0.090/day". The arm priced in reports 098–101 carries exactly those
three properties at a derived rate floor of 0.3289/day. The specification predates the pricing
and names four properties rather than one, three of which are structural facts about engulfment.
That removes the suspicion of fitting a mechanism to a gap after the fact. It does **not** convert
a TRANSFERRED grade into a MEASURED one. Margin 3.32× against the guarded bar; sweep ROBUSTLY_CLOSED.

### L10 — metabolic dependency

At the assumed 0.60 dependency fraction and worst-case 99% plasticity the floor sits at
0.08946/day against a guard-discounted 0.08182/day — a 0.6% gap on a fraction nobody has measured
in a dog, which report 070's guard correctly refuses to call a closure.

A kill arm changes the question from whether retained growth is *small* to whether it is
*out-killed*. The arm imposes no metabolic dependency, so rerouting does not reduce it; it covers
the whole retained growth using **27.2%** of its rate. Margin 3.68×; sweep ROBUSTLY_CLOSED.

**Report 067's structural findings survive the closure rather than being answered by it.** The
glutamine term is still missing from `growth(m,s)`; as *p* → 0 the metabolic arms are still
useless by construction; CB-839's canine monotherapy effect is still a mode the model cannot
represent. What changed is that the route no longer *depends* on the model being right. A defect
in a model that no longer decides a route is still a defect in the model, and the corrected form
with an independent *q* is still owed.

**The measured clinical negative is not overturned.** Adding L-asparaginase to rabacfosadine
measurably worsened outcome (MPFS 63 d vs 108 d alone, PMID 32064697). The closure routes
*around* it: the arm is not a metabolic agent, so the negative constrains the superseded
mechanism and not the deciding one. Nothing here suggests giving that pairing.

## L6 is not closed, and the reason is anatomical

The arm carries `cns_access = 0.002`, priced at the caninised anti-CD20 mAb's measured barrier
penetration rather than at a cellular effector's 1.000. A sanctuary route is not answered by an
agent that cannot enter the sanctuary. L6's anchor stays what it was: two dogs with CNS lymphoma
under nimustine plus prednisolone with **censored** survivals beyond 2583 and 1218 days
(PMID 37756055), where the mechanism of CNS reach is a named blood–brain-barrier-permeant
nitrosourea. The route remains PARTIAL, it is the only remaining requirement, and the program is
still NOT DURABLE.

## Method: the deciding sweep is the route's own parameter, not the arm's rate

Reports 102 and 103 swept the arm's bracket. That was right there, because L4 and L8 decide at a
**pinned** corner — MOMP retention 0.01, adherent retention 0.99 — so no route parameter was left
to sweep. L5, L7 and L10 each still have a live parameter, so this report sweeps **that**, with
the arm entering at the **floor** of its bracket. It is the stricter test: it asks whether the
route closes across its own unknown while the arm sits at the worst value available to it.

Each superseded sweep is **retired**, not kept alongside the new one. `n_swept_parameters` stays
at 8 — exactly one sweep decides each route — and after the promotions only L6 has a verdict that
changes anywhere in its range (401-point grid, zero interior bands).

## What this costs, recorded because the ledger cannot express it

**Nine of ten routes now rest on one mechanism.** The ten-route ledger treats routes as
independent cells and takes a boolean AND over them. It has no way to express that nine of those
cells share a point of failure, and nothing in `ClosureLedger` detects the correlation. A
conjunction over correlated terms overstates its own strength.

The single falsifier report 102 named for L4 — **CD47 immunohistochemistry on an archived canine
nodal lymphoma series** (report 100's 13-dog series and PMID 34438760's 25-dog series are both
candidate cohorts) — is now the falsifier for nine routes. A negative or patchy result moves nine
cells together.

This does not make the closures wrong. Each meets the bar on its own terms, and correlated
evidence is still evidence. What it means is that a reader who counts closed cells without
reading *which arm closed them* will overestimate the result. What would decorrelate it: a second
antigen-independent, MOMP-independent arm with a canine rate. The NK arm is the obvious candidate
and remains blocked on one persistence half-life (report 063); the BH3-mimetic remains blocked on
18 uncollected per-dog EC₅₀s (PMID 36433867).

**A second cost is resolution.** Each closed route's own parameter is now inert: the sweep returns
ROBUSTLY_CLOSED because the parameter stopped being load-bearing, not because it was measured. The
nitrosourea's quiescent:cycling ratio, the subclone's retained backbone sensitivity and the
metabolic plasticity are all still unmeasured in dogs, and after this promotion the sweeps no
longer say so. Each cell's `requirement` text therefore keeps the **original** requirement
alongside the met one, and `the_route_parameter_stops_mattering` reports the inertness per route,
because the sweep audit can no longer tell a measured parameter from a bypassed one.

## Verification

- `PYTHONPATH=src pytest` — **745 passed, 2 skipped**.
- `ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py scripts/build_disease_explorer.py` — clean.
- `audit_closure_guards()` — `all_guarantees_hold True`, `regressions ()`.
- `audit_route_sweeps(grid_points=401)` — `all_monotone True`, `interior_bands ()`,
  `n_swept_parameters 8`, transitions 0 everywhere except `_decide_l6`.
- `guard_consistency_audit()` — applying `('L4','L5','L7','L8','L10')`, pinned expectation matches,
  discuss-without-applying now `('L2',)` alone.

## What would falsify this

1. **CD47 absent or patchy on canine nodal lymphoma B cells.** Nine routes return to PARTIAL/OPEN.
2. **A SIRPα-Fc construct that does not engage canine SIRPα**, or canine macrophages that do not
   respond to blockade. The transfer fails at its first step.
3. **A compensating anti-phagocytic ligand** (CD24/Siglec-10, MHC-I/LILRB1, PD-L1) on the
   cross-resistant, antigen-negative, quiescent subclone. Report 102 routed this to L9 and L7; L7
   is now closed, so this escape no longer has a PARTIAL cell to land in and would have to reopen
   one. **That is a weakening of the enumeration introduced by this report and is stated as such.**
4. **A persister state that suppresses pro-phagocytic signal** (calreticulin exposure) as well as
   dividing slowly. The L5 argument assumes the cycle and the "eat-me" signal are independent, and
   nothing measured here establishes that.
