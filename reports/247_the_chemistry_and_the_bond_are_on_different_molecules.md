# Report 247 — the cationising chemistry and the load-bearing bonds are on different molecules

Report 246 refused L6's closure on a molecule-class transfer and converted the requirement into one
number: polyamine-modified CV1-hIgG4 must retain **≥ 93.47 %** of its CD47-blocking activity, a
tolerance of **6.53 %**. It called that "one assay on one molecule" and stopped.

This report answers it from structure, without an assay and without owning the one quantity report
246's framing needed.

## Report 246 propagated the loss the wrong way

Report 246 treated retained blocking activity as a **linear coefficient on delivered penetration**.
That is the right model for *outright inactivation*: a molecule either works or it does not, and the
effective dose scales with the working share.

Cationisation does not inactivate. According to PubMed it converts **superficial carboxyl groups**
into extended primary amino groups (Hervé et al. 2001, *J Soc Biol* 195:201–27, PMID 11833458). At
a binding interface that removes whatever each modified carboxylate contributed — an **affinity
shift**, which in this arm enters through `blocked_fraction_at`, i.e. `C/(C + IC50)`, and therefore
**saturates**. Report 246's 93.47 % threshold is a requirement on the wrong quantity. Its arithmetic
stands and its refusal was correctly grounded in the molecule-class transfer; the propagation is
corrected here, in the favourable direction, which is why this report and not report 246 prices it.

## The stoichiometric question report 211 named, counted

`l6_penetration_threshold` already said what the real question was, at report 211, in
`THE_BLOCKER_WAS_NOT_BINARY`: abolishing binding "requires modifying a carboxylate inside the
contact interface — **a stoichiometric question**." It named it and did not count. Thirty-six
reports later, the count:

The package already owns the contact interface. `l6_interface_resolution` computed it at a 4.5 Å
heavy-atom cutoff from three crystal forms of the human CD47–SIRPα complex (`2JJS`, `2JJT`, `4CMM`)
and identified **eight cross-interface ion pairs**, each scored on both sides for survival in dog.
Split those eight by **which molecule carries the carboxylate**:

| anchored on | count | reachable by cationising the drug? |
|---|---|---|
| a **CD47** carboxylate, paired to a SIRPα Lys/Arg/His | **6** | **no** — the carboxylate is on the target cell |
| a **SIRPα** carboxylate | **2** | only these |

Of those two, **(84, 24) does not form against canine CD47 at all**: the package's own
`salt_bridge_survival()` records canine CD47 position 24 as **isoleucine** where human carries the
lysine the pair needs, and already scores that pair **LOST**.

> **Against the canine target, the administered protein presents exactly ONE
> cationisation-vulnerable ion pair out of seven that form** — Asp130 to canine Lys57, canine-
> preserved on the target side.

Nothing structural is re-typed here. `the_bonds_the_chemistry_can_reach()` reads
`salt_bridge_survival()` and classifies each pair by its own residue codes; a test asserts the count
matches the package's `n_bridges`.

## The engineered agent is the favourable case, not the unfavourable one

The arm is not wild-type SIRPα. It is **CV1-hIgG4**, an affinity-matured variant. Reading a
deposited complex of a sibling variant from the same directed-evolution campaign — `4KJY`, *"Complex
of high-affinity SIRPa variant FD6 with CD47"* — in **both crystallographic copies**:

| | `2JJS` wild type | `4KJY` engineered |
|---|---|---|
| interface residues (4.5 Å) | 22 | 22 |
| SIRPα-side interface carboxylates | **3** | **1** |
| SIRPα-side interface basic residues | 6 | 5 |
| ion pairs with the carboxylate on SIRPα | **2** | **1** |
| ion pairs with the carboxylate on CD47 | 6 | 6 |

Affinity maturation against CD47's acidic face selected **basic** residues onto the administered
side: five of FD6's six charged interface residues are arginine or lysine. The engineered interface
is therefore *less* exposed to carboxyl chemistry than the wild-type protein the package had been
reasoning about — and the bound of one vulnerable pair holds whichever of the two the agent
resembles, because wild type's second SIRPα-side pair is the one canine CD47 refuses.

`scripts/derive_interface_ion_pairs.py` regenerates this census from the deposited coordinates. It
is not run in CI (it needs network), and the numbers it reproduces are transcribed into the module
as `WILD_TYPE_CENSUS` and `ENGINEERED_VARIANT_CENSUS`.

## The worst case needs no modification extent

Report 246's pivot needed the **extent** of modification. Nothing in the package owns it, and a
sweep between invented bounds would have manufactured it — report 197's named defect class. It is
not needed.

Price the **complete** loss of the one reachable bond — every molecule, every copy — at the top of
`l6_interface_resolution`'s own stipulated per-bridge energy, and feed it through this arm's own
dose arithmetic at the 111× delivery report 211's corner spends. Every other input is imported from
its owner at that owner's demanding corner.

| total interface energy lost | antagonism constant | dose required | ceiling |
|---|---|---|---|
| 0 (intact) | 2.920 nM | **15.6710 mg/kg** | 30 mg/kg |
| 0.5 kcal/mol (stipulation floor) | 6.572 nM | 15.8175 mg/kg | 30 mg/kg |
| **2.0 kcal/mol (stipulation top)** | **74.933 nM** | **18.5598 mg/kg** | **30 mg/kg** |

Complete loss of the only reachable bond costs **2.8887 mg/kg** and leaves **11.4402 mg/kg spare**
under the tolerated ceiling. The ceiling is first reached at a total **2.9675 kcal/mol** — a Kd
degradation of 123.33× — which is **1.4838×** the top of the stipulation for a single bond. A Monte
Carlo over the stipulated span clears the ceiling in **2000 of 2000** draws.

The reason the cost is small is in the arithmetic, not in the stipulation. At 111× delivery the
free-target term is **5.63 nM** against an erythrocyte CD47 sink of **747.24 nM**: the dose is
**sink-dominated**, and an affinity shift moves the smaller of two addends.

## The corner that fails

**Two** lost bonds at the top of the stipulation total 4.0 kcal/mol, degrade the constant 658-fold
to 1922.94 nM and require **92.69 mg/kg** — the ceiling is breached. The structures put the second
bond outside the chemistry's reach against canine CD47, but that rests on **one residue assignment
in an unreviewed canine annotation**, as `l6_interface_resolution` already records about its own
inputs. This report states that as load-bearing rather than omitting the corner. The Monte Carlo
reports the two-bond case clearing in only **64.7 %** of draws.

## What this report does not do

1. No modified molecule was measured. This prices the loss the structures permit; it is not an assay
   on polyamine-modified CV1-hIgG4.
2. The per-ion-pair energy is a **stipulation** the package already carried, not a measurement. The
   conclusion survives a 1.4838× overshoot of its top, and no further.
3. The engineered complex read is a **sibling** variant, not the administered agent. The one-bond
   bound holds for wild type too, which is why that transfer is not load-bearing for the count.
4. Cationisation modifies non-interface carboxylates as well. Folding, stability, aggregation and
   immunogenicity after modification are not modelled anywhere in this package.
5. The canine residue assignments are unreviewed automatic annotations. The (84, 24) pair's absence
   in dog rests on one of them and is load-bearing for the two-bond corner.
6. The interface carries a third SIRPα carboxylate that makes **no** ion pair in either form read
   (SIRPα 100; its nearest CD47 partner is itself acidic). It is priced at nothing. If it
   contributes non-ionic binding energy the count is two — the corner that fails.
7. Nothing here touches **delivery**. The 111× enhancement is still PMID 8627316's rat figure and
   still carries report 246's molecule-class flag on the enhancement itself.
8. **It sets no clearance value and moves no route.**

## Verdict

`decide_the_chemistry_reach()` reports the ledger exactly as it stands:

```
program_verdict  NOT DURABLE
closed           L1 L2 L3 L4 L5 L7 L8 L9 L10   (9)
partial          L6                             (1)
open             —                              (0)
```

**L6 stays PARTIAL on `binding_stratum_served`. The programme stays NOT DURABLE.** What changed is
that report 246's residue — "one retained-activity assay on one molecule" — is answered: the
chemistry can reach exactly one of the seven bonds that hold the complex together against the canine
target, and losing that one completely costs 2.89 mg/kg out of an 11.44 mg/kg margin.

## Credit

The interface, the eight ion pairs, their canine survival and the 0.5–2.0 kcal/mol per-bridge
stipulation are `l6_interface_resolution`'s (reports 176–190). The antagonism constant is
`l6_measured_blockade_constant`'s (report 152; PMID 27856424). The blocked-share requirement, the
erythrocyte sink, the distribution volume and the 30 mg/kg ceiling are `l6_dose_to_compartment`'s.
The 111× delivery and the surviving corner are `l6_penetration_threshold`'s (report 211). The
molecule-class defect and the pivot are report 246's. New here: the `4KJY` census, the
carboxylate-side split of the eight pairs, and the dose arithmetic under complete loss.

**Sources read at this report, according to PubMed:** Hervé, Ouzilou-Girod & Scherrmann 2001,
*J Soc Biol* 195:201–27 (PMID 11833458) — cationisation converts superficial carboxyl groups into
extended primary amino groups, and can compromise binding affinity. Girod et al. 1999,
*J Neurochem* 73:2002–8 (PMID 10537059) — cationisation did not alter anti-tetanus Fab'2 affinity.
Poduslo & Curran 1996, *J Neurochem* 66:1599–609,
[DOI](https://doi.org/10.1046/j.1471-4159.1996.66041599.x) — PUT-IgG raised the
permeability-surface-area product 111–349-fold at nerve and brain. Poduslo, Curran & Berg 1994,
*Proc Natl Acad Sci USA* 91:5705–9, [DOI](https://doi.org/10.1073/pnas.91.12.5705) — the blood-nerve
and blood-brain permeability-surface-area products for IgG, albumin, transferrin, NGF and insulin,
measured in the same animals by the same method.
