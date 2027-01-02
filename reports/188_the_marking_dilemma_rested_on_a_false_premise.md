# Report 188 — The marking dilemma rested on a false premise

> **Further corrected by report 190.** The fluence bound this report enforced is an
> **optical** ceiling from a photodynamic trial, applied to a mechanical acoustic arm.
> Recording that enforcement as a defect *fixed* was itself the defect. The arm's dose,
> priced on the mechanical index, sits level with the lowest beneficial nerve exposure.

> **Corrected by report 189.** The `ROBUSTLY_OPEN` verdict below is **withdrawn**:
> it was produced by charging the effector's engagement twice (the requirement
> already contains it) and by applying the duty cycle as a multiplier on the marked
> fraction instead of inside the clearance window. The **mechanistic** finding — three
> distinct marking nodes, two independent of eIF2α, one field-delivered — is untouched.

**Status:** computationally_predicted. **Route moved:** no. **Corrects:** report 142's
mechanistic premise. **L6 remains PARTIAL; the programme remains NOT DURABLE.**

## What was blocking L6

Report 187 established that L6's binding sub-compartment is **peripheral nerve**, open on
two named terms: a target surface signal to engage, and opsonin delivery to the
endoneurium. It then repeated, from `l6_peripheral_nerve_sanctuary`, that "the platform
prices kill rates and has no term for such an agent."

**That was itself stale** — a fourth instance of the class report 187 built a detector for,
missed because "target-marking" was not a tracked subject. `l6_target_marking_term` exists,
and reports 134–142 priced the marking operator. `l6_axis_exhaustion` prices all four axes
to their physical limits. So the obstruction was never a missing term.

The real obstruction was `l6_marking_independence` (report 142): `stack_verdict = REFUSED`,
`usable_mechanisms = ()`, on a two-horned dilemma —

> In-situ marking that reaches the endoneurium — radiation, whose reach is a field and not
> a transport front — routes through eIF2α phosphorylation, **a single suppressible node
> shared by every ICD modality** … Marking independent of that node — a transfected
> calreticulin fusion, or an exogenous opsonin — has **no in-situ route to a nerve trunk**.

## The premise is false, and horn 2's enumeration is incomplete

According to PubMed, there are at least **three** mechanistically distinct routes to a
surface eat-me signal, not one:

| Node | Signal | eIF2α? | Caspases? | Reach | Evidence |
|---|---|---|---|---|---|
| ER stress / ICD | ecto-calreticulin | **yes** | no | field | PMID 25749194, 32938586 |
| **Ca²⁺-activated TMEM16F scrambling** | surface PS | **no** | **no** | **field** | PMID 21107324, 26417084, 31995754, 34589605 |
| CD47-engagement, Cdc42/WASP | surface PS | **no** | **no** | delivered | PMID 12351399 |

- TMEM16F is the essential component of Ca²⁺-dependent PtdSer exposure, identified by
  expression cloning **in a mouse B-cell line** (Ba/F3) — *Nature* 2010;468:834-8.
- Ca²⁺ ionophore induces PtdSer exposure **without compromising plasma membrane
  integrity** — *PNAS* 2015;112:12800-5; pore formation with Ca²⁺ influx drives scrambling
  with **preserved integrity and increased viability** — *Cell Rep* 2020;30:1129-1140.e5.
  So the signal does not presuppose apoptosis, which matters because L4 is apoptosis
  resistance.
- CD47 ligation kills B-CLL cells with PS exposure and phagocytosis **absent caspase 3, 7,
  8 and 9 activation**; B-CLL most susceptible, progenitors resistant — *Blood*
  2002;100:2882-90.

Horn 2 lists only *delivered* eIF2α-independent marking. It never considers **in-situ**
eIF2α-independent marking — and that category is not empty.

## The third corner

Low-frequency ultrasound alone causes Ca²⁺ entry through mechanosensitive **Piezo1** and
calcium-dependent "mechanoptosis" via **calpain** rather than caspases, and disrupts
microtubules **in tumour cells but not normal cells**, synergising with nanomolar
microtubule depolymerisers — *Bioeng Transl Med* 2021;6(3):e10233. Vinca alkaloids are
already carried in canine lymphoma protocols.

That corner **escapes both horns**: it satisfies horn 1's own reach test (a field, not a
transport front) while bypassing horn 1's node, and it needs nothing delivered across the
blood-nerve barrier — only a Ca²⁺ perturbation. Engagement is also not a single node:
surface PS is read by several independent macrophage receptors, unlike calreticulin's
single LRP1 route.

So **report 142's `usable_mechanisms = ()` is withdrawn as a mechanistic claim.** The
combination search over marking arms is not closed by mechanism.

## The censored estimator belongs to one readout

`l6_axis_exhaustion` reports the irreducible requirement **0.5792** as *UNDECIDABLE ON THE
AVAILABLE STATISTIC*, because report 137's ecto-calreticulin median censors at 0.5 and
every true fraction from 0.55 to 0.99 returns the same value. That censoring is a property
of **the ecto-calreticulin estimator**. The PS route's readout is Annexin V flow cytometry
— continuous and uncensored, and the readout actually used in PMID 21107324 and PMID
35477179. Changing the marking modality changes which statistic is available.

This is a statement about an estimator, not a value. It does not supply the marked fraction.

## And yet the arm does not close L6

No canine measurement of an ultrasound-induced marked fraction exists in any compartment,
so the achievable fraction was **swept across its whole physical range** rather than
assigned, at both requirements and both corners of duty cycle and engagement:

| | pessimistic corner | favourable corner |
|---|---|---|
| binding requirement 0.8611 | **0.0 — ROBUSTLY_OPEN** | 0.034 — PARAMETER_SENSITIVE |
| irreducible requirement 0.5792 | **0.0 — ROBUSTLY_OPEN** | 0.1224 — PARAMETER_SENSITIVE |

At the pessimistic corner the requirement is **unreachable at any scrambled fraction**,
because `0.5792 / (0.05 × 0.10) > 1`. Under report 120's least-accessible rule that is the
corner that binds. **There is no unanimity anywhere.** The arm is reported OPEN.

Three things are deliberately not credited, each of which would have flattered it:

1. **The SIRPα brake release.** `l6_effector_side_brake_release` records it as demonstrated
   in vivo in peripheral nerve with a functional readout — but a germline murine knockout
   with a myelin-debris readout, no translational vehicle, no assigned rate.
2. **A fluence.** The platform holds no fluence figure for a mechanical, non-sensitised
   modality, so dose feasibility is reported **UNDETERMINED**, not compliant.
3. **Duty cycle.** Surface PS is *reversible* (PMID 21107324), so a field pulse marks for a
   window. That is a genuine unmeasured discount, swept from 0.05.

## One defect fixed, one recorded

- **Fixed:** `bound_enforcement_audit` reported 21 numeric bounds declared and **1
  unenforced** — `NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2`. It is now enforced as a
  refusal condition, verified to refuse above the ceiling and admit at it. **Unenforced:
  1 → 0.**
- **Recorded, not hidden:** this module's docstring quotes 0.5792 in prose, which
  `defect_class_audit` correctly flags as a prose-only value — the same class
  `l6_cycle_conjunction` and `l6_marking_identifiability` already carry. Census re-pinned
  **21 → 22 findings, prose-only 7 → 8**. Rewording the docstring to dodge the detector
  would be gaming it.

## A fabricated citation, caught and recorded

The first draft of this module cited **PMID 39116422** for the eIF2α node, attributing it
to the sonodynamic arm's class. That PMID appears nowhere else in the repository, and
checking it showed it to be Zhao et al., *Adv Sci* 2024;11(38):e2406080 — a ponicidin /
Keap1-PGAM5 hepatocellular-carcinoma paper with no connection to eIF2α, immunogenic cell
death or sonodynamic therapy. **I produced the identifier from nothing.** That is the
failure AGENTS.md invariant 1 forbids outright, and it was caught only because I checked a
citation I had not retrieved.

Worse than a fabrication: **the correct citations were already in the repository, one
module away.** `l6_marking_independence` carries PMID 25749194 — Kepp et al., *Semin
Cancer Biol* 2015;33:86-92, "eIF2α phosphorylation as a biomarker of immunogenic cell
death", stating that eIF2α phosphorylation "is required for the pre-apoptotic exposure of
the ER chaperone calreticulin (CALR) on the cell surface" — and PMID 32938586, where B7-H4
blocks that exposure by "suppression of eIF2α phosphorylation". So the error was a *reuse*
failure as much as a fabrication: the third instance in this session of not checking what
the package already held.

The fix is structural. `MarkingNode` now carries `evidence_pmids` for PMIDs actually
retrieved and a separate `platform_source` recording where each node's evidence came from,
requires at least one of the two, and validates every PMID as numeric. The eIF2α node now
cites 25749194 and 32938586, both retrieved and checked. Every PMID in this module was
retrieved in this session: 25749194, 32938586, 21107324, 26417084, 31995754, 34589605,
12351399, 35477179.

**This sharpens the argument rather than weakening it.** Both sources establish the eIF2α
requirement for **calreticulin** exposure specifically. Neither makes it a requirement for
surface phosphatidylserine — which is exactly why nodes 2 and 3 escape it. The honest limit:
that inference rests on the *absence* of such a requirement in those sources, which is
weaker than a demonstration that PS exposure proceeds under eIF2α blockade. No source
retrieved here tests that directly, and the limits say so.

## Limitations

Ten are stated in `what_the_mechanoptotic_arm_does_not_establish()`. The load-bearing
ones: the route does not move; the pessimistic corner is unreachable at any fraction; no
fluence is assigned so dose feasibility is UNDETERMINED; PS is reversible; every element is
transferred from human or murine material and canine orthology of the TMEM16F route is not
demonstrated here; and showing a readout is uncensored supplies no value.
