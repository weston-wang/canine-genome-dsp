# Report 395 — the second compartment is specified two incompatible ways, and 14 closures hinge on which

Report 394 named one question and declined to answer it: *is a `cns_access` of 0.72 defensible for an unbuilt
agent?* Pursuing it found something larger, **and not where report 394 was looking.**

## The documented mismatch

`Arm.cns_access` is documented in `program_simulation` as *"Fraction of systemic kill delivered **in the CNS
compartment**"*, and the lattice labels that compartment's states with the literal prefix `CNS:`.

The constant assigned to it in most arms, `SANCTUARY_ACCESS_WELL_PERFUSED = 0.85`, is documented **in the same
module** as *"Fraction of a SYSTEMIC agent's kill that reaches a **well-perfused distant compartment (lung,
liver, regional node)**"*.

**Those are the two compartments a sanctuary model exists to distinguish** — a site is a sanctuary *because* it
is not well-perfused in the relevant sense. **The mismatch is not a judgement imported from outside this
repository. It is between two docstrings in one file.**

## The field is genuinely used both ways

Across the 63 distinct licensed arms and 6 forward arms:

| band | arms |
|---|---|
| well-perfused (`cns_access` ≥ 0.85) | **39 of 69** |
| CSF-plausible (`cns_access` ≤ 0.10) | **22 of 69** |

Both bands are heavily populated, and the CSF band is **anchored**: `CANINE_CSF_PLASMA_RATIO_MEASURED = 0.62`
is a *measured* canine CSF:plasma ratio for cytosine arabinoside (**PMID 1742843**), which report 335 adopted
in place of an assumed 0.95 **precisely because the measured value was adverse**. So the programme holds a
real CSF concept, cites a canine measurement for it, and simultaneously fills the same field in 39 arms with a
quantity its own docstring says is about lung, liver and node. **One field cannot mean both.**

## Fourteen closures hinge on which meaning is adopted

Re-deciding all 22 diseases with the four well-perfused-band forward arms moved to a CSF-band value
(**computed, not asserted** — the module runs the sweep):

| forward band value | diseases closed |
|---|---|
| 0.85 (as shipped) | **21 of 22** |
| 0.01 | **7 of 22** |
| 0.00 | **7 of 22** |

**Fourteen diseases reopen.** The 0.01 and 0.00 rows agree, so this is a **threshold crossing, not a tuning
artefact** — stable at 64, 96 and 256 draws. By contrast the quadruple checkpoint blockade **alone**, swept
from 0.85 to zero, changes nothing — 21 of 22 at every value. **No single arm carries this; the band does.**

## The defect cuts both tiers, which completes report 394

**35 of 63 licensed arms** sit in the well-perfused band, against 4 of 6 forward arms. **This is not a
forward-layer complaint.** It also *explains* report 394 rather than merely measuring it: the mean `cns_access`
gap that report found (0.72 forward vs 0.52 licensed) **is simply how often each tier drew the well-perfused
constant.** It was never a modelling judgement about unbuilt agents.

## Either reading costs something real

- **If the compartment is the CNS:** 39 of 69 arms are over-credited there, and **fourteen forward-tier
  closures do not survive.**
- **If the compartment is "any distant site":** the measured cytarabine CSF ratio sits in the wrong field, and
  **every sanctuary verdict this programme has issued is mislabelled** — including report 389's surviving
  state `CNS:chemo_resistant+adherent+plastic`, on which reports 389–392 all rest.

**There is no reading under which the current specification is both consistent and harmless.**

## Limitations

The sweep moves **only the forward arms**, because moving all 39 would rewrite the licensed tier as well and
this report declines to edit what it audits. The true exposure is therefore **larger than 14, not smaller** —
the licensed arms in the band were left at 0.85 throughout. The 0.01 figure is a representative CSF-band value
and is **not** offered as a measurement for any specific agent; the finding rests on the *threshold*, not on
that number. **Nothing was edited:** report 389 established that a single trait field is load-bearing for an
entire row, and an audit that rewrote 39 arms would be making the programme's largest parameter change under
the heading of a check. **The fourteen closures are marked contingent and no route was closed.** Remediation is
left to a report that can price each arm's compartment access against a named measurement.

> **Settled and re-scoped at report 396.** The question this report deferred to the programme owner was not a
> policy choice: `lung lobectomy` carries cns_access 0.90, which no reading defends, so the field is INCOHERENT
> rather than ambiguous. The figure of fourteen is neither an estimate nor an upper bound -- correcting the
> field costs between 2 and 20 of 22 closures depending on a per-arm pharmacology judgement nobody has
> supplied. This report's single-arm control (the checkpoint arm, "no effect") is an instance of a sensitivity
> method that is structurally blind to redundant coverage.

> **Qualified by report 403.** The "21 of 22" figure this report reasons about is
> conditional on `Arm.cns_access` carrying 0.85 for systemic agents. Report 403
> ported the sibling HS branch's measured per-modality parenchymal access (small
> molecule **0.021**, antibody 0.001, liposome 0.01) and re-derived every verdict:
> **21 closed as shipped → 15 permissive → 2 strict**, the survivors being
> `cns_tumour` and `leukemia`. Report 395's two-meanings finding and report 396's
> 2-to-20 span are resolved by that measurement, at the pessimistic end. The
> reasoning in this report stands on its own terms; the headline it is reasoning
> about does not.
