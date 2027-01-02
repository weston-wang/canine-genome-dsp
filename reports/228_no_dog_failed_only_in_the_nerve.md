# Report 228 — No dog failed only in the nerve

**Status:** negative result. L6 stays PARTIAL; the programme stays NOT DURABLE.
**Module:** `canine_onc.escape.l6_no_dog_failed_only_in_the_nerve`
**Follows:** report 226 (the stratum's access limit is declared), report 227 (a protein
tracer is not a solute).

## What this report did

Report 227 ended on an unanswered question: PMID 24419974 gave **lomustine with
irradiation** and it did not work. A nitrosourea is the most brain-penetrant class the
package carries, and nerve admits small molecules at least as well as brain, so that
failure looked like evidence about *pharmacodynamics* rather than *access* — which would
move the nerve stratum's refusal out of L6 (sanctuary) and into L5 or L8, both already
closed.

So I read the canine neurolymphomatosis literature **in full**, rather than by the
abstract fragments it has been cited by for a hundred reports, and censused what it can
actually discriminate.

## The shape of the observation that is missing

A sanctuary is **differential** failure: the arm works where it reaches and fails where
it does not. The establishing observation is therefore specific — *systemic disease
controlled, disease in the compartment progressing*. A regimen that fails everywhere
discriminates nothing, because there is no compartment in which it worked.

That observation **has never been made in a dog.**

## The census

PubMed indexes seven papers for neurolymphomatosis in dogs. Two are excluded with
reasons (PMID 22964430 is feline; PMID 168723 is a 1975 review of avian
neurolymphomatosis and canine reticulum cell sarcoma). The remaining **five** are the
canine case material and the one cohort. This is not a sample of the literature; it is
the literature.

| PMID | Treated | What it can discriminate |
|---|---|---|
| 24419974 | yes — lomustine + irradiation | **nothing about compartments.** Ineffective against bulk disease in liver, pancreas, kidneys *and a large caudal thoracic mass*. It failed **everywhere** |
| 40702997 | yes — regimen **not named** by the report | **the wrong direction.** CSF lymphocytic pleocytosis went from **marked to mild** on reanalysis — an improvement in the one compartment that was measured |
| 21900543 | no | anatomy and existence only |
| 30129396 | no | anatomy and existence only |
| 27511313 | n/a — 37-dog necropsy cohort, 36/37 secondary | pattern, not response |

**Two treated dogs in the whole literature. Zero compartment-specific failures.**

## The absence is uninformative twice over

**First, it is underpowered.** With two treated dogs, the probability of observing no
compartment-specific failure is, at a stipulated per-treated-dog rate of 0.3 / 0.5 /
0.7 / 0.9, **0.49 / 0.25 / 0.09 / 0.01**; seeing one with 95% confidence needs
**9 / 5 / 3 / 2** treated dogs. No value of the rate is owned and none is picked — the
table spans the range to show the conclusion holds across all of it. A sanctuary acting
in *half* of all treated animals would still be missed a quarter of the time at n=2.

**Second, and decisively, it is ascertained on death.** All five reports are
necropsy-confirmed. A dog whose nerve compartment *cleared* does not generate a
neurolymphomatosis necropsy report — it generates no report at all. The literature is
conditioned on the outcome, so the probability that the counter-example appears in it is
near zero **whatever the truth is**. Underpowering is fixed by more cases; ascertainment
is not. More necropsy cases move the power and not the conditioning.

## What moved, and what did not

`cleared_systemically` on the peripheral-nerve stratum **stays False.** PMID 24419974
gave therapy and the dog died with intraneural disease; that is a real negative outcome
and the value records it. What is narrowed is the recorded **evidence**: it now states
that no case of clearance appears in a literature conditioned on death — *not* that an
adequate systemic arm failed here specifically. No canine case shows that.

Narrowing a refusal is not promoting it. Under report 034's rule a reported finite
outcome is positive evidence of an open route, and nothing here converts a
better-characterised negative into a positive.

The stratum's **existence** is untouched: five independent canine reports across both
lineages plus a 37-dog necropsy cohort. What is now explicitly undetermined is its
**character**. Three readings remain live and the census separates none of them: a true
sanctuary; an inadequate regimen; or an L5 / L8 route expressed in a particular anatomy.
`sanctuary_character == "UNDETERMINED"`.

**UNDETERMINED is not CLOSED.** `binding_stratum_served` stays unmet,
`program_closure_summary()` still reports `partial = ('L6',)` and
`verdict = 'NOT DURABLE'`, and `conjunction_holds` is False.

## Detector state

`constants_with_an_inferable_kind` moved **290 → 292**, and unlike report 227 both new
types are **correct** — the two neural-involvement fractions are population fractions and
are typed as such. One of them is a two-tuple bracket rather than a scalar, which the
inference does not notice: the same unbuilt check report 227 named, met here by a
constant whose kind is right anyway, so it is a latent gap and not a mistype. Every other
pin is unchanged, including `stale_claim_census`'s 14/14 and
`audit_dependent_quantities`'s `no_drift_detected`.

## What this does not establish

1. It does not close L6 and does not meet `binding_stratum_served`.
2. It does not establish that the stratum is **not** a sanctuary.
3. It does not touch the stratum's existence.
4. It does not move `cleared_systemically` off False.
5. It does not show whether **reports 122 and 123**, which ground the *intraparenchymal*
   stratum's clearance evidence, have the same ascertainment weakness. That is a
   different body of work and this report did not re-read it — which is now an obvious
   thing to check.
6. It does not establish that L5's or L8's closures cover this sub-population. If the
   classification resolved toward them, their `scope_fraction` and `scope_basis` would
   each have to be shown to reach the endoneurium, and neither was written with that in
   mind.
7. It does not resolve report 227's question. *Why* lomustine with irradiation failed is
   still unanswered — the answer here is that the case cannot tell us, not that we know.
8. It performs no audit of whether the package's **other** cited evidence is read as
   fully as this. A hundred reports cited these five papers by abstract fragment; the
   same could be true of any citation in the package, and the systematic citation audit
   offered three times is still not done.

## The thing that would settle it

PMID 27511313 ends by saying *"prospective studies are needed."* A prospective cohort
with per-compartment response assessment — systemic burden and nerve burden scored
separately in treated dogs — is the study its own taxonomy calls for, and it is the only
design that escapes the conditioning. Nothing computational substitutes for it, because
the missing thing is an **observation**, not a magnitude: the question is categorical.
The only arithmetic that bears on it is the power arithmetic above, which runs over
measured cohort sizes.
