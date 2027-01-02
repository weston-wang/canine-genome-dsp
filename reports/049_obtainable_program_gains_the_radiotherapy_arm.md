# Report 049 — The obtainable program was missing an obtainable arm

**Status:** computationally_predicted over one MEASURED canine lymphoma trial. **Not** a clinical
recommendation.

## 1. The gap

`lymphoma_closure_program` prices a program of licensed and obtainable agents: 2 CLOSED /
8 PARTIAL / 0 OPEN, NOT DURABLE. That arm list was assembled **before** report 045 established
that low-dose-rate half-body radiotherapy is **obtainable, canine-measured, and in the target
disease** — 75 dogs received it in a real clinical series (PMID:42525883). It is not a designed
construct and not a cross-species transfer. It simply was not in the list.

Reports 045–048 treated radiotherapy as an addition to a *designed* program. That was my framing
error: a modality 75 dogs already received belongs in the **obtainable** program.

## 2. The result is differentiated, not uniform

| route | before | after | direction | why |
|---|---|---|---|---|
| **L6** CNS sanctuary | PARTIAL | **CLOSED** | **closes** | the cranial field encompasses the neuraxis by construction |
| L5 persister | PARTIAL | PARTIAL | helps | interphase death is not division-gated — but the logs straddle |
| **L8** niche / CAM-DR | PARTIAL | PARTIAL | **worsens** | the oxygen effect protects hypoxic cells 2–3× |
| L3 NF-κB bypass | PARTIAL | PARTIAL | helps | only the MOMP-independent fraction escapes the buffer |
| L10 metabolic plasticity | PARTIAL | PARTIAL | neutral | no dependency to reroute, but the floor is unchanged |

**Obtainable program with radiotherapy: 3 CLOSED (L1, L2, L6) / 4 PARTIAL / 3 OPEN (L4, L7, L9).
Verdict NOT DURABLE.**

## 3. L6 closes — by geometry, and that is why it is different

The obtainable ledger recorded L6 as PARTIAL on a pivot: at a delivered penetration φ = 0.40 the
CNS compartment closes only once systemic kill reaches 0.225/day. **That pivot exists because a
drug must cross the blood–brain barrier.** An external beam does not cross it — the dose is
deposited wherever the field is placed. There is no penetration fraction to require.

The trial corroborates that field placement is the operative variable and not incidental:
**delaying irradiation of the caudal half worsened both PFS and OS.**

What it does *not* claim: that irradiated CNS disease is cured. Only that the sanctuary is no
longer a sanctuary from this arm — and report 047's coupling still applies to the apoptotic
fraction of the dose.

## 4. L8 is made *worse*, and the ledger says so

It would be easy to argue the opposite: CAM-DR is a *drug*-resistance phenomenon, so radiation
should bypass it. **The reverse is true.** A cell in a hypoxic marrow or nodal niche is protected
against radiation by the oxygen enhancement ratio — 2–3×, one of the best-established quantitative
facts in radiobiology. Adding radiotherapy **widens** the gap between protected and unprotected
cells.

The honest reading: this arm is not the one that will close L8. A niche disruptor is, and the
program still contains none. A dataclass guard now refuses to record a `worsens` route as CLOSED.

## 5. L5 helps but does not close

Combining a rate with a depth is valid only in **logs**, never by adding a depth-derived
pseudo-rate (report 045). Over 180 d the nitrosourea supplies **1.17–5.86 logs** across its
transferred range; radiotherapy adds **0.350 logs** at its *least favourable* published pairing
(389/331) and shallowest control depth. Against the 3-log requirement, the sweep is
**PARAMETER_SENSITIVE, 989/2002** — the sum straddles.

At a 4-log control depth radiotherapy supplies 3.19 logs and L5 would close everywhere. The route
is therefore depth-dependent, and PARAMETER_SENSITIVE is the honest verdict rather than a choice
of the flattering corner.

## 6. What this does and does not change

- The **obtainable** program gains one closed route — **L6, promoted on measured canine evidence
  in the target disease.** That is a real change to the governing ledger's composition, reached by
  adding an arm that was always obtainable, not by lowering a bar.
- **L4, L7 and L9 remain OPEN**, exactly as report 047's coupled requirement predicts they must
  while no obtainable arm supplies MOMP-independent kill (0.0/day).
- `lymphoma_closure_program` itself is untouched and still returns 2 CLOSED / 8 PARTIAL / 0 OPEN
  for the arm list it prices; the regression test pinning it still passes. This module prices a
  *different arm list*, and says so.

## 7. Falsification

L6 is now the cheapest route in the program to refute: treat CSF-confirmed canine CNS lymphoma
with cranial half-body radiotherapy and report the censored fraction. A finite median survival
would refute the closure — the same survival-shape criterion report 034 imposed, which the two
nimustine case reports (>2583 d and 1218 d censored, PMID:37756055) satisfied and which a
population series has never been asked for.

For L5: measure the nitrosourea's quiescent:cycling kill ratio in canine lymphoid cells — a
cytotoxicity readout, not a trial. Above 0.189 the route closes without radiotherapy's help.

## Limits carried forward

- PMID:42525883 is **retrospective case-control, not randomised**; selection risk is unremoved.
- Grade 3–4 toxicity occurred in **4.5% of administered treatments**, with 39 dose reductions and
  74 delays over a 28-week protocol in a 30-dog subset. **No toxicity is modelled anywhere.**
- The L6 closure is about **field coverage**, not cure; dose sufficiency inside the field is a
  separate question this report does not answer.
- The mitotic-catastrophe (MOMP-independent) fraction of radiation kill is **unmeasured in canine
  lymphoid cells**, which is what limits L3.
- The depth inversion assumes a post-induction regrowth rate common to both arms.
- Every limit of reports 044–048 stands.
