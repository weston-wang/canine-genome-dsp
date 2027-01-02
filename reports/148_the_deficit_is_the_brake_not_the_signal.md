# Report 148 — the deficit is the brake, not the signal (correcting report 146)

**Claim level:** computationally_predicted. **Route moved:** none. **Programme verdict:** NOT DURABLE
(9 closed / 1 partial (L6) / 0 open). **This is a self-correction of CP-121.**

## What report 146 got wrong

Report 146 called the compartment's phagocytic bracket of 0.3304–1.0477/day "the antibody-directed
rate" and asked a receptor-carrying effector to retain **29.96%** of it. That prices an
opsonin→CAR substitution.

**There is no opsonin in the reference condition.** The module that stores the increments records its
own provenance:

```
#: In-vivo tumour-cell phagocytic index ... PMID 30602457, orthotopic T387 glioma,
#: 250 ug Hu5F9-G4 i.p. three times weekly.
MICROGLIAL_PHAGOCYTIC_INDEX: dict[str, tuple[float, float]] = { ... }
```

Hu5F9-G4 is **anti-CD47**, given as **monotherapy**. The increments are a **brake-release** rate in
which recognition came from whatever prophagocytic signals the target already carried — exactly what
`l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL` quotes from the same paper. Asking a CAR to
retain a fraction of a rate measured with no opsonin prices a substitution that does not occur.

The arithmetic was right. The reference mechanism was wrong, which voids the number. **The 29.96%
requirement is retired as misconceived, not revised.**

The information was already in the package. `cd47_phagocytic_arm`'s own docstring states
`defeated_by_antigen_loss=False` is *"demonstrated, not argued: the load-bearing experiment gave **no**
opsonising antibody."* Report 146 did not consult it.

## The platform's own canine data refutes report 133's term 5

Term 5 names the missing thing as "an opsonin that reaches the endoneurium of a nerve trunk, on a
subtype that carries it." According to PubMed, **PMID 27856424** (Weiskopf, Anderson, Ito et al.,
*Cancer Immunol Res* 2016) — which `cd47_phagocytic_arm` already records as *"not a transfer candidate
looking for a canine analogue. It is canine work"*:

- high-affinity SIRPα variants engineered against **canine** CD47;
- **canine** macrophages from three healthy dogs phagocytosed **canine** CLBL-1 DLBCL significantly
  more with CV1-hIgG4 than untreated — the effector is canine, not only the target;
- in vivo, every control progressed to euthanasia while **50% of treated animals had no evidence of
  disease at 200 days (P = 0.002)**.

Viable canine B-cell lymphoma, **no opsonin and no phosphatidylserine exposure**, engulfed to durable
effect in half the animals, with a **censored** survival shape — the only shape report 034 permits to
close anything. **The target surface signal is not the deficit in the reference species.**

## So what is the deficit

`cd47_phagocytic_arm` builds that arm with **`cns_access = 0.002`**. CV1-hIgG4 is an Fc fusion —
antibody-sized — so it reaches the compartment at the antibody ratio. **The brake-release agent is
what fails to arrive.**

Report 133's terms 5 and 6 both say "opsonin" because the arm they were written against was read as
opsonin-directed. Read against its actual reference condition, both collapse into one term: *a
CD47/SIRPα antagonist must reach the endoneurium, and at 0.002 it does not.*

## The corrected third horn

Report 146's structural move was right and its payload was wrong.

| | report 146 | corrected |
|---|---|---|
| what rides on the effector | a chimeric antigen receptor | **disruption of SIRPα** |
| what it supplies | recognition | **brake release** |
| is that the deficit? | no — recognition isn't missing | **yes** |

The platform already measures that *the agent never crosses, the cell does* (PMID 32284604:
monocyte-derived macrophages engraft efficiently into the resident peripheral-nerve macrophage pool
during injury). A **SIRPα-disrupted engrafting monocyte needs no agent delivered to the compartment at
all**, because the brake is released genetically on the cell that crosses.

That substitution also retires the transfer report 146 could not price: the bracket was measured under
brake release with endogenous signals, so an effector whose brake is released genetically operates
under **the same mechanism the bracket measures**, not an analogue of it. There is no efficiency ratio
left to estimate.

## What remains — two things, and they are specific

1. **ε.** `l8_clearance_mass_balance` defines the relative engulfability of a viable versus an
   apoptotic cell and requires **0.0769 at a 16 h cycle to 0.2727 at a 48 h cycle**. The platform
   states it is "demonstrably above zero" on PMID 27856424's in-vivo arm and that its **magnitude is
   unmeasured**. This report does **not** convert a 50%-disease-free fraction in an NSG host into a
   numeric ε — that is an endpoint of a different kind, and converting one into the other would be
   fabricating a value.
2. **No engrafting SIRPα-disrupted effector has been demonstrated in any species.** Invariant 7 says
   "not demonstrated in dogs" is not itself a gap; "not demonstrated anywhere, in the construct this
   argument requires" is a different statement, and it is the one that applies.

## A note on method

This report's own detector-style discipline caught a defect in itself: a first draft declared
`CD47_ARM_CNS_ACCESS = 0.002` as a module constant while claiming to "read" it — a second owner for a
number `cd47_phagocytic_arm` already holds, which is precisely the duplicate-ownership defect
`defect_class_audit` tracks. It now reads the coefficient from the constructed arm, and
`cns_access_does_not_depend_on_the_rate()` verifies the trait is invariant across four rates rather
than assuming it — because reading a coefficient at one rate, if it moved with the rate, would be the
wrong-reference-condition error this very report is correcting.

## What would falsify this

A measured ε below 0.0769 would refute the corrected arm outright. A demonstration that SIRPα
disruption on the effector does not reproduce the engulfment that CD47 blockade on the target produces
— they are the two sides of one receptor-ligand pair, so this is testable in vitro on canine cells
with the assay PMID 27856424 already ran — would break the substitution. And if `cd47_phagocytic_arm`'s
`cns_access` were ever revised upward on measured canine CNS or endoneurial exposure, the delivery
term would weaken without needing an engineered effector at all.

## Negative result, stated plainly

**L6 does not close.** One requirement is retired as misconceived, one is identified in its place, and
the identity of the deficit has changed from "a signal on the target" to "a brake on the effector" —
but ε is unmeasured and the construct does not exist anywhere. Report 147's spatial term, whether an
engrafting cell reaches the endoneurium of a nerve *trunk*, also still stands and is carried forward
unchanged.
