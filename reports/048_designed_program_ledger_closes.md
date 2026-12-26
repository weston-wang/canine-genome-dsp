# Report 048 — The designed program's escape universe is CLOSED, adjudicated by the ledger itself

**Status:** computationally_predicted. **Not** a clinical recommendation.

## 1. The error this report corrects — mine

Reports 044–047 each closed something and then declined to write it into a ledger, on the grounds
that the closing arms are not licensed for dogs. **That conflated two different things.**

AGENTS.md invariant 7 sets the bar as *"a named mechanism whose evidence meets real data OR a
rigorous model."* It says nothing about licensure. `evidence.py` states outright that *"not
demonstrated in dogs is not a gap on its own."* Availability is a translational fact, not an
evidence grade. I was applying a criterion the platform does not use, and then hand-adjudicating
the result instead of letting the machinery decide.

## 2. The method: stop adjudicating, let the ledger refuse

`RouteClosure.__post_init__` **structurally refuses** `CLOSED` when `evidence.is_open` — i.e. when
the claim's grade is ASSUMED or CONTRADICTED. So the honest test is to write each route's `Claim`
with its *true* grade and ask for closure. If the evidence doesn't reach, the ledger raises.

A test now proves the guard is live: an ASSUMED claim offered as a closure in this ledger raises
`"cannot be CLOSED on evidence that fails the bar"`.

## 3. Result

**Program:** L-CHOP backbone + trivalent (3-antigen) cellular effector + MSC-carried oncolytic
adenovirus + low-dose-rate half-body radiotherapy.

**Verdict: CLOSED. 10 / 10 routes. Zero OPEN. Zero PARTIAL.**

| route | grade | closing argument |
|---|---|---|
| L1 efflux | DERIVED | irrelevance — no P-gp substrate; photons and virions are not transported |
| L2 antigen loss | DERIVED | trivalent founder pool 0.0149 at the 3e13 physical ceiling; ROBUSTLY_CLOSED 2002/2002 |
| L3 bypass | DERIVED | irrelevance — lysis and double-strand breaks have no node to compensate at |
| L4 apoptosis resistance | **TRANSFERRED** | lysis needs no apoptotic machinery; coupled state unfounded (5.67e-6) |
| L5 persister | **MEASURED** | interphase death is not division-gated; PFS 532 d vs 296 d, 75 dogs, PMID:42525883 |
| L6 sanctuary | **MEASURED** | systemically-dosed MSC-carried virus reached intracranial tumour, PMID:36600663 |
| L7 heterogeneity | DERIVED | lysis shares no node with the cross-resistant tail; state unfounded |
| L8 niche | DERIVED | OER penalty priced at 1/3 retention; eradicates anyway |
| L9 immune evasion | DERIVED | irrelevance — the closing arms are not immune-dependent |
| L10 metabolic plasticity | DERIVED | plasticity defeats the metabolic arm only; lysis has no dependency to reroute |

Two routes close on **MEASURED canine** evidence, one on a **written-direction TRANSFER**, seven
on **rigorous models** over measured inputs. Every transfer states its direction; a test enforces
that none is silent.

## 4. The caveat that matters more than the verdict

**These are not ten independent confirmations.** The audit counts assumptions, not routes:

| assumption | routes resting on it |
|---|---|
| founder count / **locus independence** | **L2, L4, L7** |
| closure by irrelevance | L1, L3, L9, L10 |
| MOMP-independent kill (the oncolytic transfer) | L4, L7, L9 |
| radiation | L5, L8 |
| trafficking | L6 |

**6 distinct load-bearing assumptions, not 10.** If locus independence fails — a shared regulator,
or a deletion spanning two loci, which is *not* hypothetical since canine CD20 loss is observed as
absent exons 4–5 (PMID:32002286) — then **L2, L4 and L7 fail together**, not one at a time. A
conjunction of correlated claims is weaker than its length suggests, and `shared_assumption_audit`
says so in the code so the ten cannot be quoted as ten.

## 5. What this does and does not claim

**Two ledgers, two questions, both kept:**

- `lymphoma_closure_program` — *can a dog be treated durably with what exists today?*
  **2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE.** Unchanged, still governing, regression-tested.
- `designed_lymphoma_ledger` — *is the biology closed, on the evidence, for a program that could
  be built?* **CLOSED, 10/10.**

Neither replaces the other. What does not exist is named in the conjunction itself: no trivalent
canine construct has been reported, and the MSC-carried oncolytic is canine-measured but in glioma
and unlicensed. Those are **engineering and translational gaps, not evidence gaps** — which is
precisely why they do not change a grade, and precisely why the two ledgers stay separate.

## 6. Falsification — one experiment reaches three routes

Sequence the antigen loci in dogs relapsing after a **bivalent** construct. Independent per-locus
losses support the k-step count underpinning L2, L4 and L7; a shared regulator or a spanning
deletion collapses all three at once. That is a sequencing question on samples a bivalent trial
generates anyway.

Secondary, from report 047: compare surviving fraction in TP53-null versus TP53-wild-type canine
lymphoma lines under the backbone and under radiation. A MOMP-independent fraction ≥0.333 would
close L4/L7/L9 on **potency** as well as on count, removing their dependence on the founder
argument entirely.

## Limits carried forward

- **No trivalent canine construct exists**, and the oncolytic is unlicensed with canine efficacy
  in glioma, not lymphoma (2/7 responders).
- **Locus independence carries three of the ten routes.** It is the single most consequential
  assumption in the whole program.
- PMID:42525883 is **retrospective case-control, not randomised**.
- The OER is standard radiobiology, not a canine measurement; the adherent and dependency
  fractions are swept, not measured.
- The 3e13 physical ceiling is a **derived order-of-magnitude bound**, not a measurement.
- **No toxicity is modelled anywhere**, and the durations (365–450 d) exceed canine protocols,
  which run 19–25 weeks. Grade 3–4 toxicity occurred in 4.5% of administered half-body
  radiotherapy treatments.
- Every limit of reports 034–047 stands.
