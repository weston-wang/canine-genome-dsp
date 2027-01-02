# Report 146 — the third horn: a receptor that rides on the effector, and a gate pointing the wrong way

**Claim level:** computationally_predicted. **Route moved:** none. **Programme verdict:** NOT DURABLE
(9 closed / 1 partial (L6) / 0 open). **What changed:** L6's residue stopped being a structurally
refused delivery problem and became a measurable rate ratio with a **29.96%** threshold.

Reports 141–145 were audits. This one goes back at the mechanism, because the hook was right that an
audit closes nothing.

## Two findings, and only one of them needs any transfer

### 1. The dormancy gate points the wrong way (needs no transfer at all)

Reports 121 and 133 both relocated L6's residue into the **L5×L6 coupling** — a dormant pool inside a
sanctuary. `coupled_escape.coupled_closure` decides that route and returns OPEN whenever the dormancy
wake rate `beta` "is not measured in dogs". But the coupled eradication cap is

```
cap = beta + phi * kp
```

so `d(cap)/d(beta) = 1 > 0`. **A larger wake rate makes closure easier, never harder** — a cell that
wakes leaves dormancy and enters the compartment where the kill applies. The conservative corner is
therefore `beta = 0`, verified over **405 parameter combinations with 0 violations** in
`beta_enters_the_cap_with_a_positive_sign()`, and closure at `beta = 0` is closure for every
`beta >= 0`.

A gate that withholds closure pending a measured `beta` is **withholding closure pending the arrival
of a bonus.** Removing it costs nothing in rigour: the requirement simply becomes `phi * kp > bar`,
evaluated with no credit for dormancy at all. The dormant pool's decay rate is bounded below by
`phi*kp` and above by `beta + phi*kp`; pricing the lower bound is the conservative choice and needs no
wake rate.

This is the clearest instance so far of the pattern that has blocked this route: an unmeasured
quantity treated as a reason to refuse, without checking **which direction it pushes**.

### 2. Report 142's dilemma has a third horn (this one is a transfer, and it is named)

Report 133 reduced the peripheral-nerve arm to two unmet terms of six. Four are supplied:

| term | status |
|---|---|
| resident effector in the endoneurium | ✓ PMID 32284604, 32322888 |
| competence for antibody-directed phagocytosis in this compartment | ✓ PMID 29153611 |
| **renewal across the blood-nerve barrier** — monocyte-derived macrophages engraft into the resident PNS pool | ✓ PMID 32284604 |
| clearance rate 0.3304–1.0477/day vs a 0.099/day guarded bar, worst corner, no modifier | ✓ (transferred) |
| target surface signal to engage | ✗ |
| opsonin delivery to the endoneurium of a nerve trunk | ✗ |

Report 142 framed the residue as a dilemma: endogenous marking runs through the **eIF2α node** and is
suppressible there; an exogenous opsonin is node-independent but **has no in-situ route to a nerve
trunk**. It counted 7 named mechanisms and **0** that were both node-independent and in situ.

Both horns share an assumption: that the recognition event is supplied **to the target**, as a
molecule that must arrive there. It can instead be built into **the effector**. A chimeric antigen
receptor is neither an endogenous stress signal nor a delivered molecule — and the platform has
already paid for the premise that makes this decisive. Report 133's own third term measures that
*the agent never crosses, the cell does*.

So this is **not a delivery arm**, and report 126's corollary does not refuse it. Nothing is
delivered. **No module in this package's 150 mentions a receptor-carrying phagocytic effector** — the
enumeration had a hole, not a refused entry.

## Why phagocytosis is the right kill for a dormant pool

`cd47_phagocytic_arm` already carries `momp_dependent=False` because "the target is engulfed and
destroyed in a phagolysosome". Engulfment is **effector-driven**: no S-phase in the target, no MOMP,
no caspase cascade. A division-gated cytotoxic cannot be a `kp` against a dormant pool at all — which
is the reason the coupled cap exists in the first place — whereas phagocytosis can. The arm and the
compartment are matched on exactly the property that makes the coupling hard.

## The requirement, collapsed to one number

At `beta = 0` with a **resident** effector — `phi = 1.0`, because a tissue-resident macrophage has no
penetration coefficient, and `SanctuaryReach` already carries a `trafficking` flag for reach by
cellular homing — the cap is `kp` itself:

```
kp >= 0.099 / day
```

The compartment's own bracket is 0.3304–1.0477/day. So the arm needs no *new* rate; it needs the
receptor-directed effector to retain a **fraction** of the antibody-directed rate the bracket was
built from:

| bracket corner | rate | required efficiency |
|---|---:|---:|
| floor (pessimistic) | 0.3304/day | **29.96%** |
| ceiling | 1.0477/day | 9.45% |

For contrast, a non-trafficking small molecule at report 105's φ bracket needs `kp` of
**0.4421/day** (φ = 0.224) to **0.1000/day** (φ = 0.990) — the resident effector's advantage is that
it removes φ from the problem rather than improving it.

`sweep_receptor_efficiency()` → **PARAMETER_SENSITIVE, 31.17% closing** over 0.02–1.0. The
requirement is not met across the whole plausible range, and that is reported rather than smoothed.

## Why the ratio is mechanistically expected to be of order one — and why that is not a number

Antibody-directed and receptor-directed phagocytosis differ **at the recognition step and converge
immediately after it**: both cluster an ITAM-bearing receptor, both drive the same actin machinery,
both end in a phagolysosome. Receptor density and affinity differ; the engulfment machinery does not.
That argues the efficiency ratio is of order 1 rather than of order 0.1, which is why a 29.96%
threshold is a weak one.

It is an argument about mechanism and **not a measurement**, and the module grades it as such rather
than converting it into a rate. This is the line between a rigorous model and a fabricated value, and
report 146 stays on the near side of it.

## The canine grounding, and exactly where it stops

According to PubMed:

- **PMID 32329214** (Sakai, Igase & Mizuno, *Vet Comp Oncol* 2020,
  [DOI](https://doi.org/10.1111/vco.12602)): canine CD20 CAR-T cells, **>70% transduction efficiency**
  with RetroNectin-bound retrovirus, antigen-specific cytotoxicity against CD20-expressing canine
  B-cell lymphoma cells, and **no activity against cells lacking canine CD20**. The receptor, the
  species, the antigen and the disease are all canine, and the specificity is measured.
- **PMID 34408098** ([DOI](https://doi.org/10.1292/jvms.21-0326)): a monoclonal antibody that detects
  the construct, whose scFv derives from an anti-canine CD20 therapeutic antibody.
- **PMID 32361713** (Klichinsky et al., *Nat Biotechnol* 2020,
  [DOI](https://doi.org/10.1038/s41587-020-0462-y)): human CAR **macrophages** — a chimeric adenoviral
  vector overcomes primary macrophage resistance to transduction and imparts sustained M1;
  **antigen-specific phagocytosis** and tumour clearance in vitro; reduced burden and prolonged
  survival in two solid-tumour xenografts.

**What is canine is the receptor in a T cell, read out as cytotoxicity. CAR macrophages are human.** A
PubMed search for canine monocyte-derived macrophage transduction returns exactly one paper, and it
is a mouse RAW264.7 study indexed under *Dogs* only because its comparison panel included canine renal
epithelial cells. **No canine CAR-macrophage exists**, and the module says so rather than transferring
the human result silently. Two transfer directions are named in the provenance: human → canine, and
T-cell lineage → macrophage lineage.

## What remains

1. **The binding gap: no receptor-directed phagocytic rate has been measured on this platform's
   footing** (E:T × phagocytic-index increment / measured cycle bound) in any species. The 29.96%
   threshold is a requirement, not a value.
2. Engraftment is measured into the **resident PNS pool**, not specifically into the endoneurium of a
   **nerve trunk**. PMID 1960538's fenestrated ganglionic window is accessible and the trunk is not —
   the same spatial distinction report 133 isolated, now applied to a cell rather than a molecule.
3. CD20 retention on a quiescent sanctuary-resident cell follows from CD20 being a lineage rather than
   a proliferation marker, and is not measured in this compartment. Antigen loss here would be **L2
   surfacing inside L6**.
4. On-target off-tumour phagocytosis of normal B cells is a tolerability question this module does not
   price. It prices eradication only.

## What would falsify this

A measured receptor-directed phagocytic index below 29.96% of the antibody-directed index, on
matched E:T and cycle bound, would refute the arm outright. A demonstration that transduced monocytes
engraft into epineurium but not endoneurium would relocate the residue back to the spatial term. And
if `coupled_eradication_cap` were ever changed so that `beta` entered with a negative sign, the
monotonicity finding would fail — which is why the suite asserts it over all 405 combinations rather
than trusting the algebra.

## Negative result, stated plainly

**L6 does not close.** Six of six terms are addressed and one recognition route is now both
node-independent and in situ where report 142 counted zero, but the arm's rate has not been measured
on this footing, the sweep is PARAMETER_SENSITIVE at 31.17%, and invariant 7 forbids promoting an open
route on a mechanism whose load-bearing quantity is a requirement rather than a value. The honest
statement is that **the requirement got much weaker and did not get met**: an undeliverable molecule
became a 29.96% efficiency ratio on a rate the platform already knows how to measure.
