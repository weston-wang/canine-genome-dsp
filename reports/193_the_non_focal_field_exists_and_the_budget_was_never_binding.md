# Report 193 — The non-focal field exists, and the dose budget was never the constraint

**Corrected by report 194: the per-fraction requirement below is computed on the eradication
product, which report 141 had already superseded. On report 141's per-cycle operator the
threshold is 0.3059 at a daily interval, not 0.9749. The endpoint-class defect and the corrected
9.2-10 Gy budget stand.**

**Status: computationally_predicted. L6 remains PARTIAL. The lymphoma programme remains NOT
DURABLE. Report 192's structural refusal is withdrawn. Nothing is promoted.**

## What report 192 claimed, and why it was wrong

Report 192 composed the two field-delivered marking nodes for the first time and found three
robustly closed corners. It then refused the route for a reason it called structural rather than
numerical:

> Radiation reach is a field, and a field is focal. `FIELD_ENCLOSABLE_CANINE_REPORTS = 1`: of four
> canine neurolymphomatosis reports exactly one describes involvement a single field could
> enclose.

That is wrong, and the evidence refuting it was already in this repository when the sentence was
written. **Total-body irradiation is a field that encloses the peripheral nervous system by
construction.** `l6_marking_completeness` has held the canine total-body dose constants since
report 134, and `l6_mobilisation_arm` has held the graft that makes those doses survivable since
report 121. Report 192 reasoned about radiation geometry without reading either.

## The defect: a graft-rejection threshold used as a tolerance ceiling

The disseminated stratum of `marking_strata()` is given a dose budget of
`CANINE_TBI_BARELY_LETHAL_GY = 4.5`, sourced to PMID 10360586 and described as "the cap on any
field approaching whole body".

According to PubMed, that paper (Barsoukov et al., *Transplantation* 1999;67(10):1329-35,
[DOI](https://doi.org/10.1097/00007890-199905270-00007)) reports: "When recipients of genotypically
DLA-identical marrow were conditioned by the barely 'lethal' dose of 450 cGy TBI alone, almost 60%
of grafts **failed** (n=39)." The failure mode is host-versus-graft rejection. The dogs did not
die of the dose — the authors call 450 cGy "a relatively nontoxic but otherwise suboptimal dose",
and state that "to accomplish a comparable rate of engraftment in the absence of anti-TCRαβ
antibody, **920 cGy TBI were needed**".

The platform took the dose below which a graft is *rejected* and enforced it as the dose above
which a dog *dies*.

This is a defect class report 190 named but did not generalise. Report 190 found a quantity
enforced in the wrong **unit** class — an optical fluence from a photodynamic trial policing a
mechanical acoustic arm. This is a quantity enforced in the wrong **endpoint** class. Both numbers
here are doses, in Gy, of the same dimension; only the event they are the dose *for* differs. So:

| detector | why it is blind to this |
|---|---|
| `kind_agreement_audit` | dimensional only; 4.5 Gy and 9.2 Gy are the same kind |
| `bound_enforcement_audit` | counts whether a bound is enforced, not what it is enforced against |
| `defect_class_audit` | ownership and drift, not semantics |

Three censuses pass clean over this error. It was found by reading the source paper.

## The corrected budget, in species

According to PubMed, Burroughs et al., *Blood* 2005;106(12):4002-8,
[DOI](https://doi.org/10.1182/blood-2005-05-1937) (PMID 16105977) gave **nine dogs 920 cGy TBI**
followed by AMD3100-mobilised peripheral-blood mononuclear cells — four autologous, five
DLA-identical allogeneic. Neutrophils recovered at a median of 9 and 8 days, platelets at 25 and
26 days, **marrow function was normal at one year**, and donor chimerism was 97–100% at a median
follow-up of 53 weeks (range 33–61).

Kolb et al., *Transplantation* 1997;63(3):430-6,
[DOI](https://doi.org/10.1097/00007890-199702150-00017) (PMID 9039935) conditioned dogs with 10 Gy
— "a uniformly lethal dose in dogs" *without* rescue — and with marrow six of nine became
persistent chimeras, two surviving to donor lymphocyte transfusions at 2 and 4.5 years.

So the rescue arm is **not a marking node**. It contributes no marked cells. It raises the dose
budget of the node that does — a term the programme's arithmetic has no slot for, exactly as
report 121 observed of the mobiliser that changes a transport coefficient instead of a kill rate.

| budget | dose | fractions at 2 Gy | what it measures |
|---|---|---|---|
| barely lethal, no graft | 4.5 Gy | 2 | 60% of 39 grafts **rejected**; dose called nontoxic |
| conditioning with graft | 9.2 Gy | 4 | sustained engraftment, normal marrow at 1 y, 9 dogs |
| lethal without rescue | 10.0 Gy | 5 | survived with marrow; 6/9 persistent chimeras |

## And correcting it does not move the route

This is the finding, and it is negative.

The eradication criterion `(1-p)^n · burden < 1` inverts to `p = 1 - burden^(-1/n)`. Carrying the
budget from 4.5 to 9.2 Gy takes the disseminated stratum from 2 fractions to 4, and the required
per-fraction marking probability from **0.99998 to 0.99553** — a relief of **0.00445**. The inverse
of a large logarithm divided by a small integer is still a large logarithm. Doubling a
two-fraction course is worth almost nothing.

Composing report 191's rescoping of the burden to the compartment with report 192's two-node
composition gives 27 corners. **Exactly one closes**, and it sits at the favourable end of every
axis at once:

| corner | required | radiation alone | worst corr. | independent | ratio |
|---|---|---|---|---|---|
| 9.2 Gy, 4 fx, share 1e-3, spread 1.0 | 0.9749 | 0.5013 | 0.5013 | 0.6210 | **0.637** |
| 9.2 Gy, 4 fx, share 1e-3, spread 3.5 | 0.9749 | 0.7614 | 0.7614 | 0.8187 | 0.840 |
| 9.2 Gy, 4 fx, share 1e-6, spread 3.5 | 0.8586 | 0.7614 | 0.7614 | 0.8187 | 0.954 |
| 10 Gy, 5 fx, share 1e-6, spread 3.5 | 0.7909 | 0.7614 | 0.7614 | 0.8187 | **1.035** ✓ |

The one that closes needs the 10 Gy budget, five fractions, a seeding share of 1e-6 at the
*bottom* of the declared range, the widest flow-cytometry overlap, and independence between nodes.
Report 120's least-accessible rule puts the binding corner at the other end of all five. **No
corner closes at worst correlation.** Monte Carlo over the declared seeding range, 2002 samples
per corner: seven of eight ROBUSTLY_OPEN, one PARAMETER_SENSITIVE, none ROBUSTLY_CLOSED.

## Where the obstruction actually is

Neither the focality report 192 blamed nor the dose budget this report corrects. It is the
**per-fraction marking probability** itself, which the criterion drives to unity because a
compartment of 10⁶–10⁹ cells cannot be emptied by a handful of exposures at any smaller value.

At the binding corner the two composed nodes leave a per-fraction residue of 0.379 where 0.0252 is
tolerable — **15.1-fold too large**. Closing that by composition alone would take about **ten
further nodes** at the measured ultrasound node's strength. The platform has priced four marking
nodes in eighty-three reports and two of them reach this compartment. Ten more is not a programme.

## What would settle it

One flow-cytometry readout of **per-cent surface-calreticulin-positive** canine lymphoma cells
after a 2 Gy fraction. Every study in hand reports median fluorescence *intensity*, which is why
report 137's estimator is censored at 0.5 and why the available number is a floor rather than a
value. A per-cent positive **above 0.975** closes the disseminated stratum at four fractions and a
seeding share of 1e-3; **below 0.94** it is refuted even at five.

That is a falsification test with a named threshold in both directions, which report 192's
structural framing had foreclosed.

## Limits

Nine stated in `what_the_nonfocal_field_does_not_establish()`. The load-bearing ones:

1. The nine dogs were **healthy transplant models**, not lymphoma-bearing animals. Marrow reserve,
   prior cytotoxic exposure and tumour burden all differ and none is priced.
2. **Autologous rescue risks reinfusing disease.** Only the five allogeneic DLA-identical dogs are
   clean on that point, and that arm needs a littermate donor.
3. The 2 Gy fraction size is imported from canine **brain** tolerance. With marrow rescue the
   limiting organ of a total-body course is lung, and no canine total-body fractionation schedule
   at 2 Gy is cited. The fraction count is a budget division, not a delivered schedule.
4. Shrinking the fraction size would buy more fractions arithmetically and is deliberately **not**
   done — less dose per fraction delivers less surface calreticulin per fraction, and the
   criterion would be gamed rather than met.
5. **Total-body irradiation is immunosuppressive.** Every closed L6 route depending on a resident
   effector population would need re-pricing against a conditioned animal. That coupling is not
   computed, and it is the most likely place this correction creates a new debt.
6. `CANINE_TBI_BARELY_LETHAL_GY` is left as written in `l6_marking_completeness`, whose docstring
   declares it an audit trail. This report corrects the reading, not the file, in the manner of
   reports 129, 161 and 190.

## Verdict

`program_closure_summary()` is read, not asserted: closed 9, partial `('L6',)`, open `()`,
verdict **NOT DURABLE**. Report 192's structural claim is withdrawn and its numerical replacement
is worse for the arm, not better: the obstruction has a name, a threshold, and a falsification
test, and the route is still open.
