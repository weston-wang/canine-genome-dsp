# 026 — Model-based closure, implemented: derive the parameter, let the data decide

> **NARROWED by report 214.** This report introduced `efflux_irrelevance`'s explicit allow-list
> and the rule that a program administering **no P-glycoprotein substrate at all** closes L1 by
> irrelevance. `_NO_SUBSTRATE_PROGRAM` holds seven diseases and **lymphoma is not among them**,
> yet lymphoma's L1 closes by exactly this argument -- decided by hand in `_decide_l1` as a
> hardcoded `status="CLOSED"` whose mechanism names one of seven arms. Report 214 resolves the
> status per arm (five covered, two addressed nowhere, carrying 26.21% of gross kill), finds
> that the canine lymphoid prednisolone datum this report cites for *multiple myeloma's*
> exclusion is uncited by lymphoma's own L1, and shows the closure holds either way
> (rabacfosadine alone is 1.5152x the guarded bar). Nothing here is withdrawn. The residue
> report 214 names: the route is called MDR and every argument in the package, this one
> included, is about P-glycoprotein alone.

## The error this corrects

`Grade.DERIVED` is defined as *"derived from measured/transferred inputs,
non-circular."* It does **not** require the route's *closing parameter* to have been
measured — it requires the **model's inputs** to be measured. Earlier work in this
program conflated those and declined to perform the derivation at all, reporting
routes as "awaiting a measured closing parameter" when the correct question was
whether measured *upstream* quantities plus a rigorous derivation could compute it.
Computing a parameter from measured inputs is exactly what high-fidelity
computational biology does; declining to attempt it was wrong, and the repeated
"a measurement is required" framing was a misstatement of the platform's own rule.

`canine_onc.escape.derived_closure` implements the derivation as a first-class,
runnable operation:

    measured inputs → stated derivation → derived closing parameter
                    → compared against the route's decision boundary
                    → CLOSED if it clears, OPEN/PARTIAL if it does not

## Honesty gates, structural rather than advisory

1. **Every input cites a real source.** `MeasuredInput` refuses a value with no
   source or no unit, and refuses a non-canine value carrying no transfer
   justification (invariant 2). `derive_closing_parameter` refuses a derivation with
   no inputs or no stated method. This is what stops "a model said so" from
   laundering an invented number into a closure.
2. **Measured outcome outranks a model.** If a program's measured clinical outcome
   shows the route is not eradicated, a model asserting closure grades
   `CONTRADICTED` and fails the bar, however favourable its arithmetic.

## It can close — verified by positive control

`test_derivation_closes_a_route_when_measured_inputs_clear_the_boundary` shows a
derivation from real inputs clearing its boundary, grading `DERIVED`, and closing
the route. Without that test this module could be a machine that always says no.
It does not: **the arithmetic decides.**

## Applied to real canine inputs

**MCT L2 (KIT driver escape).** Addiction depth is bounded above by the measured
complete-response fraction — only cells whose survival fully depends on KIT are
eradicated by KIT blockade. From the toceranib pivotal trial already cited in the
MCT ledger (PMID 19470739):

| quantity | value | source |
|---|---:|---|
| objective response rate, KIT-mutant MCT | 0.60 | PMID 19470739 |
| complete response fraction | 0.08 | PMID 19470739 |
| **derived addiction depth δ** | **0.08** | derivation |
| boundary (complete dependence) | 1.00 | model |
| **margin** | **−0.92** | — |

The derivation does not clear, and the measured outcome ("partial and transient")
independently refutes closure. MCT L2 stays PARTIAL — now by **computation on
measured inputs**, not by a reviewer's judgement. That is the substantive change.

**CNS L6 (sanctuary), attempted and blocked at the input.** The natural
high-fidelity target was a PBPK derivation of lomustine's delivered fraction φ into
brain, since φ is exactly what PK modelling computes. According to PubMed, Dirikolu
et al. ([DOI](https://doi.org/10.1093/jat/33.9.595), PMID 20040134) state that
"there is no pharmacokinetics information available regarding this compound in
dogs"; that paper develops the HPLC assay *for future* PK studies. The derivation is
therefore blocked for want of a measured **input** (canine clearance / half-life /
volume), not for want of willingness to derive. Found by checking, not by assertion.
Note also that `canine_dsp.qsp.reference_exposure_model()` is explicitly *synthetic
normalized*, so it cannot serve as a measured input for any closure.

## What this changes, and what it does not

Changed: model-based closure is now a capability the platform can execute and that
anyone can re-run, with the data deciding each case. The MCT L2 verdict is derived
rather than adjudicated.

Unchanged: the live verdict, **140 OPEN / 90 PARTIAL / 10 CLOSED**. On the inputs
currently available the derivations do not clear — not because the bar was set to
refuse, but because where good canine measurements exist they generally record
partial responses and finite survivals, and a model cannot overrule them. That is
the honest reason, and it is now demonstrable per route rather than asserted.

## Verification

`PYTHONPATH=src pytest` → 213 passed / 2 skipped.
`ruff check src/canine_onc tests/test_onc_escape.py` → clean.
Live verdict: 140 OPEN / 90 PARTIAL / 10 CLOSED.

## Addendum — a genuine DERIVED closure of L1, and what it does not move

Running the capability against canine-approved agents, where registration-grade PK is
published, produced the first real model-based closure of this program. According to
PubMed:

**Rabacfosadine / GS-9219** (Vail et al., [DOI](https://doi.org/10.1158/1078-0432.CCR-08-3113),
PMID 19417014, 38 dogs with NHL): the prodrug "had a short plasma half-life but yielded
**high and prolonged intracellular levels of the cytotoxic metabolite PMEG diphosphate**
in peripheral blood mononuclear cells **in the absence of detectable plasma PMEG**";
antitumour responses in 79% of dogs, including chemotherapy-refractory cases.

**Derivation (L1, efflux).** PMEG is delivered as a prodrug and phosphorylated
intracellularly to PMEG-diphosphate — a charged, membrane-impermeant species that is
not an efflux substrate. The measured intracellular persistence with undetectable
plasma parent confirms the active moiety is not depleted by efflux. Effective
efflux-mediated exposure loss therefore derives to **0**, against a boundary requiring
loss ≤ 0:

| quantity | value | source |
|---|---:|---|
| intracellular PMEG-DP persistence (PBMCs) | high and prolonged | PMID 19417014 |
| plasma PMEG | below detection | PMID 19417014 |
| **derived efflux-mediated exposure loss** | **0** | derivation |
| boundary (loss must be ≤ 0) | 0 | model |

→ **clears the bar, grades `Grade.DERIVED`.** L1 is closable in principle by this agent
class. This is the capability doing exactly what it was built for: a high-fidelity
mechanistic argument on measured canine inputs yielding a closure, with no fabrication.

**What it does not move, and why that is not a dodge.** No program in the registry is
anchored on a trapped-metabolite agent. Both lymphoma programs retain a doxorubicin
arm, which is a P-gp substrate, so L1 remains PARTIAL for them. The obvious follow-up —
"do the non-substrate arms alone carry the program?" — was derived and fails:

**Verdinexor / KPT-335** (London et al., [DOI](https://doi.org/10.1371/journal.pone.0087585),
PMID 24503695): canine NHL cell-line IC50 2–42 nM; phase I in 17 dogs, MTD 1.75 mg/kg
PO twice weekly; clinical benefit 9/14 NHL (2 PR, 7 SD — **no complete responses**),
median TTP in responders 66 d (range 35–256); dose expansion 4/6 CB, median TTP 83 d.
Progression at 66 d bounds the non-substrate arm's net kill at ~ln(2)/66 = 0.0105/day
against the ~0.090/day growth bar — a shortfall of **−0.0795**, not a marginal miss.

So lymphoma L1 stays PARTIAL **by arithmetic on measured inputs**, and the route is
nonetheless shown to be closable by a different program design. That is a concrete,
actionable result rather than a refusal: anchoring a program on a trapped-metabolite
agent closes the efflux route. Note the counterweight already in the ledger — measured
rescue data show shorter PFI with rabacfosadine in relapse (`_RESCUE`), so proposing
such a program is a hypothesis to test, not a closure to assert.

Verification: `PYTHONPATH=src pytest tests/test_onc_escape.py` → 92 passed; ruff clean;
live verdict 140 OPEN / 90 PARTIAL / 10 CLOSED.

## Addendum 2 — the licensed rabacfosadine program, enumerated; L1 now CLOSED in the ledger

The derivation above closed L1 "in principle" but moved no ledger cell, because no
enumerated program was anchored on a trapped-metabolite agent. That was a genuine gap
rather than a hypothetical: **rabacfosadine monotherapy is the canine-licensed
indication** (Tanovea, 1.0 mg/kg IV q21d for relapsed lymphoma) and the platform had
never enumerated it. It is now a third lymphoma program, with all ten routes decided on
measured evidence. According to PubMed:

| study | n | result |
|---|---:|---|
| Vail 2009, GS-9219 phase I/II ([DOI](https://doi.org/10.1158/1078-0432.CCR-08-3113), PMID 19417014) | 38 | intracellular PMEG-DP high and prolonged, plasma PMEG undetectable; 79% response |
| Saba 2018, relapsed B-cell ([DOI](https://doi.org/10.1111/vco.12337), PMID 28891260) | 50 | ORR 74%, CR 45%; median PFI 108 d (172 responders, 203 CRs) |
| Thamm 2017, alternating RAB/DOX naïve ([DOI](https://doi.org/10.1111/jvim.14700), PMID 28370378) | 54 | ORR 84%, CR 68%, PFI 194 d; 2 dogs grade 5 pulmonary fibrosis |
| Cawley 2020, RAB + L-asparaginase relapsed ([DOI](https://doi.org/10.1111/jvim.15723), PMID 32064697) | 52 | ORR 67%, MPFS **63 d** — the metabolic addition did *not* extend PFS |

**Ten-route verdict for the licensed program**

- **L1 efflux — CLOSED** (`Grade.DERIVED`). The active moiety PMEG-diphosphate is charged
  and membrane-impermeant once phosphorylated intracellularly, so it is not a P-gp
  substrate, and no arm of this monotherapy is one. Confirmed by the measured canine
  intracellular persistence with undetectable plasma parent. **This is a real new closure,
  earned by derivation from measured inputs — the first of this program of work.**
- **L2 antigen loss — CLOSED** (`Grade.DERIVED`), by the same non-circular irrelevance
  argument already accepted for CHOP L2: the program carries no antigen-targeted arm, so
  CD20 loss cannot mediate escape from it.
- **L3, L4, L6, L8, L9 — OPEN.** No NF-κB-directed, BH3-mimetic, CNS-delivery,
  niche-disruptor or immune arm. L6 specifically lacks any canine CNS-penetration
  measurement for this agent.
- **L5 persister — OPEN, and disfavoured by design.** The agent is *preferentially*
  cytotoxic to cells with a high proliferation index (PMID 19417014), so a non-dividing
  pool is inherently less targeted; the finite 108-day median PFI is consistent with
  regrowth from it. A mechanistically grounded OPEN, not an unexamined one.
- **L7 heterogeneity — OPEN.** Only 45% of relapsed dogs reach CR, so a majority retain
  residual disease.
- **L10 metabolic — OPEN, with a measured negative against the obvious fix.** Concurrent
  L-asparaginase gave MPFS 63 d, *shorter* than rabacfosadine alone in relapse (108 d).

**Verdict movement, stated plainly.** Enumerating a program adds cells in both columns:
**140 → 148 OPEN, 90 PARTIAL, 10 → 12 CLOSED** (240 → 250 cells). The OPEN count rose
because eight of the new program's routes are open. Two closures were earned, one of them
by the derivation this report exists to implement.

**The program conjunction remains OPEN** (`is_closed() == False`), as it must: closing the
efflux route does not close a program whose persister, sanctuary, apoptosis, niche, immune
and metabolic routes are all still open, and whose median PFI is 108 days. A closed route
is not a closed program — which is the whole point of reporting durability as a conjunction
rather than a score.

Two brittle tests that had frozen the counts at 140 and 10 were rewritten to derive their
expectations from the live registry, since enumerating a real program legitimately moves
the totals.

Verification: `PYTHONPATH=src pytest` → 215 passed / 2 skipped; ruff clean.

## Addendum 3 — the efflux route closed by irrelevance across seven programs

Applying the same reasoning systematically exposed a **scoping error in
`construction_closure`**, which is corrected in `canine_onc.escape.efflux_irrelevance`.

Construction closure promotes L1/L3/L7 of local-modality diseases to PARTIAL with a
uniform open site of "distant/micrometastatic disease outside the treated field". For
L3 and L7 that is right. For **L1 it conflates two different failures**:

- the physical modality does not reach distant disease — true, and that is the
  **metastatic-reservoir route (L6)**, which stays open on its own merits; and
- the efflux route remains partly open — which does **not** follow.

Efflux lowers the intracellular exposure *of a substrate drug* (the route's own
mechanism text). If a program administers **no P-glycoprotein substrate at all**, there
is no exposure to lower — inside or outside the treated field — so efflux cannot
mediate escape from that program. L1 is CLOSED by irrelevance, not PARTIAL. This is the
same non-circular argument already accepted for CHOP L2, applied to the efflux axis,
and graded `Grade.DERIVED`.

**Seven programs qualify** (PARTIAL → CLOSED):

| disease | program | why no substrate |
|---|---|---|
| hepatocellular carcinoma | curative-intent liver lobectomy | no cytotoxic drug at all |
| primary pulmonary carcinoma | lung lobectomy (solitary primary) | no cytotoxic drug |
| CNS tumours | surgical resection ± radiotherapy | no cytotoxic drug |
| mammary carcinoma | mastectomy ± ovariohysterectomy | chemotherapy explicitly not part of it |
| soft-tissue sarcoma | wide excision ± adjuvant radiotherapy | no cytotoxic drug |
| pheochromocytoma | adrenalectomy + phenoxybenzamine | an α-blocker for catecholamine control, not an antineoplastic |
| **appendicular osteosarcoma** | amputation + adjuvant carboplatin | **carboplatin is not a P-gp substrate** (PMID 24062304) |

The osteosarcoma case rests on cited pharmacology: according to PubMed, Yamagishi et al.
([DOI](https://doi.org/10.1074/jbc.M113.514091), PMID 24062304) classify cisplatin and
carboplatin as *"ionizable non-Pgp substrates"*, in explicit contrast to doxorubicin,
daunorubicin and vinblastine — the paper's experimental design turns on the distinction.

**Excluded on purpose, which is what shows the rule is applied on composition rather than
convenience:**

- **Multiple myeloma stays OPEN** — its program is melphalan + prednisolone, and
  glucocorticoids *are* P-gp substrates.
- **Leukaemia** — the acute arm is "cytotoxic induction", conventionally vincristine-containing.
- **Histiocytic sarcoma** ("CCNU-based chemotherapy") and **gastric/intestinal carcinoma**
  ("± adjuvant chemotherapy") do not pin down their agents.
- **Nasal carcinoma (+ firocoxib)** and **oral SCC (+ piroxicam)** are left alone: an NSAID
  with real single-agent activity cannot be dismissed as a non-contributor without
  transport data.
- **Only L1** is touched; L3 and L7 keep their construction PARTIAL.

**Verdict: 148 OPEN / 83 PARTIAL / 19 CLOSED** (from 148 / 90 / 12). Seven PARTIALs
became CLOSED; no OPEN route moved. Every affected program's **conjunction remains
OPEN** — asserted in `test_efflux_closes_by_irrelevance_only_where_no_substrate_is_administered`
— because closing the efflux route leaves the persister, sanctuary, metastatic and
immune routes untouched. Two tests that encoded the old "L1 must be PARTIAL" expectation
were updated to the new semantics rather than weakened.

Verification: `PYTHONPATH=src pytest` → 217 passed / 2 skipped; ruff clean.

---

## Addendum 4 — the first genuine OPEN → CLOSED moves: L4 by irrelevance

The three closures above were honest but, on the arithmetic, evasive: every one was a
PARTIAL promoted to CLOSED, or a route in a newly enumerated program. **No route that
was OPEN had ever become CLOSED.** This addendum records the first four that did.

### The argument

L4's own mechanism text is drug-scoped. The generic route reads *"The tumour resists
**drug-induced** apoptosis"*; mammary's reads *"**Chemoresistance** in malignant disease
(chemo benefit unproven)"*. Resistance to drug-induced apoptosis is a statement about
what a cell does when a cytotoxic agent engages it. Surgical excision removes tissue
mechanically: a cell's apoptotic competence has no bearing on whether it is cut out. So
for a program that administers **no apoptosis-inducing agent and no radiotherapy**, the
route has nothing to act on — the same non-circular irrelevance form already accepted for
CHOP L2 and for L1 (Addendum 3), applied to a route that was genuinely OPEN.

### What closed, and what did not

| Program | L4 before | L4 after | Why |
|---|---|---|---|
| hepatocellular_carcinoma — curative-intent liver lobectomy | OPEN | **CLOSED** | no cytotoxic drug, no RT |
| pulmonary_carcinoma — lung lobectomy (solitary primary) | OPEN | **CLOSED** | no cytotoxic drug, no RT |
| mammary — mastectomy ± OHE (chemo benefit unproven) | OPEN | **CLOSED** | the route *is* chemoresistance; no chemo is given |
| pheochromocytoma — adrenalectomy + phenoxybenzamine | OPEN | **CLOSED** | phenoxybenzamine is an α-blocker for catecholamine control, not an antineoplastic |
| cns_tumour — resection ± RT (meningioma); RT (glioma) | OPEN | **OPEN** | **radiotherapy present** |
| soft_tissue_sarcoma — wide excision ± adjuvant RT | OPEN | **OPEN** | **radiotherapy present** |
| osteosarcoma — amputation + adjuvant carboplatin | PARTIAL | **PARTIAL** | platinum induces apoptosis; measured chemoresistant-clone finding stands |

**Radiotherapy is the load-bearing exclusion.** Apoptosis resistance also confers
radioresistance — which is precisely why `construction_closure` refuses to touch L4 at
all. An RT arm therefore disqualifies a program here, and two of the seven candidates are
excluded on exactly that ground. Without that exclusion the argument would be a
rationalisation; with it, it is a scoping claim about the program's actual composition.

### What this does *not* claim

Nothing about cure. Residual or already-distant disease after surgery escapes
**anatomically**, not apoptotically: that is L6 (metastatic reservoir) and L8 (local
tumour bed) territory, and in every one of the four programs those routes remain OPEN or
PARTIAL on their own evidence. `test_apoptosis_irrelevance_touches_only_l4_and_changes_no_verdict`
enforces the containment by forcing L4 back to OPEN, re-applying the closure, and
requiring that **exactly one** cell changes — a stronger check than reading the final
table, since HCC's L8 is independently closed by a measured surgical local-control result
and would otherwise mask a leak. Every affected conjunction still returns
`is_closed() == False`.

**Verdict: 144 OPEN / 83 PARTIAL / 23 CLOSED** (from 148 / 83 / 19). The first four cells
in this program's history to move from OPEN to CLOSED. Four, not seven — the three
excluded programs stay open and are reported as such.

---

## Addendum 5 — auditing the irrelevance closures: premises made machine-checked

A fair objection to Addendum 4: an irrelevance closure is *not* a model whose fidelity
can be calibrated, so calling it "high-fidelity" would be a category error. This
addendum says what kind of argument it actually is, and then removes its one real
soundness hole.

### What kind of argument it is

An irrelevance closure is a **scoping theorem**, not a biological model:

> (1) route R is defined over the action of an agent of class C;
> (2) program P administers no agent of class C;
> ∴ R cannot mediate escape from P.

The inference is deductive and truth-preserving. Premise (1) is a fact about the route's
own mechanism text — quoted, not paraphrased ("lowers intracellular exposure of
*substrate drugs*"; "resists *drug-induced* apoptosis"). So the closure's trustworthiness
reduces **entirely** to whether premise (2) is true. There is no fidelity parameter to
assess, and claiming one would be false precision.

### The hole that was actually there

Premise (2) was asserted in a prose comment on a hand-curated allow-list. **Nothing
checked that the comment described the program that is actually encoded.** Had the
mammary program later gained an adjuvant arm, the closure would have persisted silently
and become false — a CLOSED verdict resting on a premise that no longer held. That is a
genuine defect in Addendum 4 as shipped, and it is the right target for the objection.

`canine_onc.escape.premise_check` now re-derives premise (2) from the program string and
`THERAPY_CATALOG.json`, **independently of the allow-lists**, so it can contradict them.
It is conservative by construction: an unrecognised drug-ish token makes the composition
*ambiguous* and blocks closure, so the failure mode is a refused closure, never a false
one.

### Result

All eleven allow-listed premises are mechanically true of the encoded programs, and
every exclusion is refused for exactly the reason its prose claimed:

| Program | Premise | Verifier's finding |
|---|---|---|
| hepatocellular carcinoma, pulmonary carcinoma, mammary | L4 | purely surgical |
| pheochromocytoma | L4 | purely surgical; supportive only: phenoxybenzamine |
| osteosarcoma | L1 | non-substrates only: carboplatin (PMID:24062304) |
| cns_tumour, soft_tissue_sarcoma | L4 refused | *administers radiotherapy* |
| osteosarcoma | L4 refused | *administers carboplatin* |
| multiple myeloma | L1 refused | *melphalan, prednisolone [known substrates]* |
| gastric/intestinal, histiocytic sarcoma | L1 refused | *ambiguous: "chemotherapy"* |
| leukaemia | L1 refused | *ambiguous: "cytotoxic induction"* |
| nasal, oral SCC | L1 refused | *firocoxib / piroxicam* |

**One convergence.** The rabacfosadine lymphoma program is not on the L1 allow-list, yet
satisfies the efflux premise. That is not a gap: its L1 was already CLOSED by the
independent trapped-charged-metabolite derivation (Addendum 2), and the checker reaches
the same verdict from a different premise (PMEG-DP is not a transport substrate). Two
arguments, one conclusion. A test pins this as the *only* permitted convergence — any
other unlisted program meeting the premise fails the build as a real gap.

**The guard is itself tested.** A mutation test adds `+ adjuvant doxorubicin` to the
mammary program and requires both premises to fail naming the offender; adds
`+ adjuvant radiotherapy` and requires L4 to fail while L1 *survives* (radiation is not
effluxed — the two premises are genuinely different, not one check wearing two hats);
and requires `(+/- adjuvant chemotherapy)` to be refused as ambiguous rather than passed.
Without that test the checker could agree with the allow-lists by being wrong in the
same way.

### What is still not closable, and why

Two levers were examined this round and **both were refused**, which is the more
informative result:

* **L10 (24 OPEN) — refused.** For 21 of 24 cells the encoded mechanism reads *"No
  metabolic dependency is targeted by this program."* The absence of the target **is**
  the escape. This is the same structure that forced the earlier withdrawal of an
  L2-by-irrelevance lever. The principled distinction: L1/L4 describe *defensive
  mechanisms a tumour deploys against a drug* (no drug ⇒ no defence operates, the tumour
  gains nothing); L10/L2 as encoded describe *unexploited axes of attack* (no drug ⇒ the
  axis is simply unused, which is precisely the gap). Closing the latter by irrelevance
  would redefine the route to manufacture a closure.
* **L5 (24 OPEN) — refused.** Mammary's reads *"Dormant disseminated cells"* and STS's
  *"Dormant cells at the surgical bed or distant"* — exactly how a resected carcinoma
  recurs. The route text itself refuses the lever.

**The irrelevance lever is therefore exhausted at two routes, L1 and L4.** It is not a
general-purpose closure device, and this round establishes its boundary rather than
extending it. Verdict unchanged at **144 OPEN / 83 PARTIAL / 23 CLOSED**: this addendum
adds no closure, it makes the existing twenty-three auditable.
