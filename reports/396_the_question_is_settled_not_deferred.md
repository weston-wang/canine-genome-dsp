# Report 396 — a lung lobectomy cannot reach the brain, and the dependency lives in pairs

Report 395 ended by asking which of two readings the second compartment was meant to carry, and handed that to
the programme's owner as a policy question. **It is not one.** Which meaning is *intended* would be a design
choice; **which meaning the model *implements* is determinable from the arms themselves**, and they settle it.

## The field is incoherent in use, not ambiguous in intent

Three arms name their own compartment, and it is not the CNS:

| arm | `cns_access` | names |
|---|---|---|
| `lung lobectomy` | **0.90** | **the lung** |
| `inhaled liposomal IL-2` | **1.00** | **the lung** |
| `graft-versus-leukemia (allogeneic effector)` | 0.90 | marrow / blood |

**A surgical lung resection cannot deliver 90% of its effect to the brain under any reading of the field.**
And the same field simultaneously carries genuine CNS values that are plainly correct — intrathecal cytarabine
0.95, stereotactic radiation to the intracranial mass 0.95, nineteen arms at 0.00. **So the field holds at
least three compartments at once.** That is not a choice between two coherent readings; **it is an incoherence,
and no answer from the programme's owner could make the lobectomy row correct.**

## Two negative results: the obvious culprits are inert

**Correcting all four compartment-naming arms changes nothing** — 21 of 22, exactly as shipped. The
demonstrable errors are real *and inert*.

**Nor is any single arm load-bearing.** Every one of the four forward band arms, swept individually to zero
CNS access, leaves 21 of 22. Report 395 ran that control on the checkpoint arm and reported no effect; this
report ran it on the other three and found the same — **including on the GPX4 arm report 389 showed clears the
last surviving state.** My hypothesis that GPX4 was the pivot was wrong.

## The dependency lives in pairs

| arms losing CNS access (worst case) | closures |
|---|---|
| k = 0 | 21 |
| **k = 1** | **21 — no single arm matters** |
| **k = 2** | **10 — eleven closures lost** |
| k = 3 | 7 |
| k = 4 | 7 |

**Four of the six pairs are also inert.** Only two cost anything, and both contain the quadruple checkpoint
blockade — **which is harmless alone and harmless paired with the GPX4 arm.** The CNS compartment is covered by
a **redundant disjunction over four unbuilt proposals**: any one suffices.

**The methodological finding is the larger one.** A one-at-a-time sweep over this band returns "no effect" for
every arm, and two-thirds of pairs return "no effect" as well. **Every single-arm sensitivity check this
programme has run is structurally blind to redundant coverage, and a null result from one of them is evidence
of nothing.** Report 395's own control is an instance.

## The cost of correcting the field is a span, not a number

A first pass at this report claimed the defensible correction costs two closures. **That claim did not survive
being made explicit.** Written as a keyword filter it left five band arms untouched by accident; written as a
**named list** of the arms judged CNS-directed it gives a completely different answer:

| reading | arms left high | closures | cost |
|---|---|---|---|
| **narrow** — only unarguable CNS delivery (two nitrosoureas, intrathecal, intracranial, the named CNS-penetrant forward molecule) | 7 | **1 of 22** | **20** |
| **broad** — also keeps high every arm whose penetration is merely *undetermined* (systemic radionuclides, conditioning irradiation, L-MTP-PE, three unbuilt forward molecules) | 14 | **19 of 22** | **2** |

**So correcting this field costs between 2 and 20 of the 22 closures, depending entirely on a per-arm
pharmacology judgement nobody has supplied.** Report 395's fourteen **sits inside that span rather than
bounding it.** **The programme's closure count is not robust** — and that, not either endpoint, is the finding.
It also vindicates the refusal to rewrite the arms: the answer depends on evidence this programme does not
hold.

## Limitations

Both re-pricings are **counterfactual runs to bound the exposure**, not changes to any shipped arm. The 0.05
figure is a **representative poorly-penetrating value, not a measurement** for any named agent, and the
narrow/broad split is **my clinical judgement, named explicitly so it can be disputed** — the nitrosourea and
intrathecal calls are well founded, the radionuclide and L-MTP-PE calls are not. The pair structure is read at
128 draws and agrees at 64; one pair drifts at 48, so the figures are tail quantities. **No route was closed
and no arm was edited.**

> **Decomposed at report 397.** Seventeen of this span's eighteen closures are carried by the THREE UNBUILT
> forward molecules, whose CSF penetration cannot be measured because the agents do not exist; the undetermined
> licensed arms carry three. The span is therefore NOT a literature gap. Report 397 also concedes, from a
> measured canine CSF:serum range of 0.54-1.2 (PMID 37670479), that 0.85 is not inherently indefensible for
> every small molecule -- narrowing this report's critique to the antibody, vaccine, cellular, surgical and
> inhaled arms.

> **Qualified by report 403.** The "21 of 22" figure this report reasons about is
> conditional on `Arm.cns_access` carrying 0.85 for systemic agents. Report 403
> ported the sibling HS branch's measured per-modality parenchymal access (small
> molecule **0.021**, antibody 0.001, liposome 0.01) and re-derived every verdict:
> **21 closed as shipped → 15 permissive → 2 strict**, the survivors being
> `cns_tumour` and `leukemia`. Report 395's two-meanings finding and report 396's
> 2-to-20 span are resolved by that measurement, at the pessimistic end. The
> reasoning in this report stands on its own terms; the headline it is reasoning
> about does not.
