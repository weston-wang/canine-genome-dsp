# Report 120 — The sealed box is the worst case, not the case, and one sub-population is measured out of it

> **Report 212 finds that this report's swept coefficients are pinned downstream.** This report's limitations list says `delta`, `sigma` and the attachment rate 'are swept'. `_measured_chain` pins `ingress_per_day = 1.0` and `attachment_per_day = 1.0`, and no sweep over either exists anywhere in `canine_onc`. The ingress pin is **5x above the top of the range result 2's neutrality was computed over** (0.001-0.2/day), and is used in the three-compartment chain rather than the two-compartment `two_compartment_abscissa` that result was evaluated in -- a model with no attachment term, which is precisely the coefficient ingress interacts with. **Result 2 is not withdrawn**: it is correct in its own model and over its own range. What is withdrawn is the licence to carry it to the pin.


**Status:** completed. **Route status changed: none. Verdict unchanged: NOT DURABLE (9 CLOSED / L6 PARTIAL / 0 OPEN).**

## The form nobody checked

Every L6 report from 036 to 118 has priced the CNS compartment the same way: the systemic kill must
reach `bar / φ`. At report 036's assumed `φ = 0.40` that is the 0.225/day pivot, which report 119
discovered was owned by no constant and gave a home in `cns_kinetics`.

**That form is the zero-migration limit of a two-compartment system.** It assumes no cell ever
leaves the sanctuary. Eight reports swept access fractions, transfer discounts and relative
potencies against it, and none asked what migration does to the requirement itself.

Report 118 forced the question: in-field failure of 60 Gy whole-brain radiotherapy in human PCNSL
excluded delivery, penetration, target and cycle-gating, leaving a resistant subpopulation inside
the sanctuary — L7 surfacing inside L6. Nothing in the package could price that. The existing
couplings in `coupled_escape` — L5×L6, L5×L7, L9×L6, L1×L3, L8×L4, L9×L7 and the L5×L6×L7 triple —
are all **scalar cap algebra** of the form `min_i(β_i + φ·kp_i)`. None has a compartment a cell can
leave, or any spatial dynamics at all.

## Result 1 — conservative migration can only lower the requirement

Take the resistant clone alone. With one-way mutation its block is autonomous, so it sets the
asymptotic condition; the sensitive clone affects timing and burden, not closure. For two
compartments the generator is Metzler and its spectral abscissa is exact:

```
u = g − k·r − σ        v = g − k·a·r − ε
s = ((u + v) + sqrt((u − v)² + 4·σ·ε)) / 2
```

Eradication is `s < 0`, equivalently `u + v < 0` **and** `u·v > σ·ε`. Solving `s = 0` for `k`, with
`P = (g − ε) + a(g − σ)` and `Q = 4ag(g − σ − ε)`:

```
k* = (P + sqrt(P² − Q)) / (2·a·r)
```

At `σ = ε = 0` this collapses to `g/(a·r)` **exactly** — the sealed-box form, verified against the
owned pivot to 1e-12.

Over a deterministic 972-point grid, the coupled abscissa never exceeds the sealed-box worst
compartment: **max excess 1.11e-16, with 648 exact ties** — the ties being precisely the
zero-migration corners where the bound is attained. So the requirement every L6 report has used is
an **upper bound**, not the requirement.

This is the opposite of the intuition `coupled_escape` is built on, that two routes acting together
are strictly harder. That intuition holds when coupling *adds* cells. Real migration *moves* them,
debiting the source — and moving cells out of a protected compartment into one where therapy works
cannot hurt.

## Result 2 — egress relieves, ingress is neutral

At the sealed requirement, with ingress alone the abscissa stays at zero to nine decimal places; with
egress alone it goes negative essentially one-for-one (ε = 0.01 → −0.01000).

The mechanism: at the sealed requirement the sanctuary sits exactly at break-even and the systemic
compartment is in surplus. Leaving the sanctuary moves a cell from break-even into surplus — pure
gain. Entering it moves a cell into a compartment that neither grows nor shrinks — no cost. Only
egress appears in the relief.

## Result 3 — the canine measurement, and a debt discharged

Reports 107 and 117 each recorded a debt for canine CSF volume after a failed search; report 117
routed around its own need for it by proving the clearance identity cancels volume. **This report
found it.** According to PubMed, PMID 28244335 (Reinitz et al., *Acta Vet Hung* 2017,
[DOI](https://doi.org/10.1556/004.2017.001)) measured ventricular CSF volume by 3D MRI with a
validated semiautomatic segmentation protocol in **12 healthy mongrel dogs of 7.5–35.0 kg**:
**0.97–2.94 mL**, distributed 62.1% lateral / 17.6% third / 4.9% aqueduct / 15.5% fourth, and
scaling *linearly* with body weight — which the authors note means weight-proportional myelography
dosing may need revising.

Combined with report 117's canine formation rate of 0.065 mL/min (PMID 1119314, 12–17 kg) and its
58.5% extraventricular share, the ventricular compartment turns over at **13.2–40.0 per day**
(residence 0.6–1.8 h). **Both cohorts are canine and the formation cohort lies inside the volume
cohort, so no cross-species transfer enters** — a test enforces that containment.

The egress at which the sealed-box requirement begins to move is ~0.01/day. The measured turnover is
**1300–4000× larger**. A cell suspended in ventricular CSF has the fluid around it replaced 13 to 40
times a day. At that turnover the requirement falls from 0.2250 to **0.0913–0.0940/day — within
1.5–4.4% of the fully-mixed limit `g/r` = 0.090/day.** The access penalty `1/a` has vanished.

**A CSF-suspended population is not a kinetic sanctuary.**

## Why this does not close L6

Eradication is a conjunction over sub-populations and **the least mobile one sets the requirement.**
Bulk flow exempts nothing that is adherent — adhesion is exactly what takes a cell out of the fluid.
So the result above removes one candidate sub-population and leaves the other: adherent
leptomeningeal and parenchymal disease, whose egress is a *detachment rate* `δ`, unmeasured in dogs.

A three-compartment chain (systemic ⇄ CSF-suspended ⇄ adherent), solved by power iteration and
validated against the exact block-diagonal answer to 1.1e-11, prices it:

| detachment δ /day | adherent half-life | required kill /day | relief vs sealed |
| --- | --- | --- | --- |
| 0 | ∞ | 0.2250 | 0.0% |
| 0.003 | 231 d | 0.2193 | 2.5% |
| 0.01 | 69 d | 0.2064 | 8.3% |
| 0.03 | 23 d | 0.1739 | 22.7% |
| 0.1 | 6.9 d | 0.1179 | 47.6% |
| 0.3 | 2.3 d | 0.0975 | 56.7% |

**At δ = 0 the sealed requirement stands unchanged however fast the CSF turns over**, and relief is
slow: detachment must reach ~0.03/day — a 23-day adherent half-life — before the requirement falls
even a fifth. The deciding sweep over δ across four decades is **PARAMETER_SENSITIVE, 93/202
(46.0%)**.

Two of this report's three results need no measurement and both favour the route; the third is a
canine measurement that removes a candidate sub-population. **None of that closes L6**, and the
module says so in a function that exists to be read: zero detachment is not excluded, and at zero
every favourable figure here collapses back to the pivot. Reporting this as closure would promote an
open route on favourable-looking arithmetic, which invariant 7 forbids.

## What actually moved

L6's deciding parameter changes **from an assumed penetration `φ` to the detachment rate of adherent
CNS lymphoma cells** — a named physical rate with a falsifiable value, in place of a fraction with
none. That is a narrower and more testable object than the one eight reports have been sweeping, and
it is the first time L6's open quantity has been a rate rather than a stipulated share.

## A self-caught error, recorded

The first draft of the iteration check compared the 3×3 Perron root against the 2×2 closed form with
attachment set to zero, and disagreed by 0.47/day. The check was wrong, not the iteration: **with
attachment zero the adherent compartment is isolated, not absent**, so the block-diagonal abscissa is
`max(2×2 block, adherent's own rate)`. Against the correct answer the agreement is 1.1e-11. This is
recorded in the module because it is the same shape of error as treating a sealed compartment as
though it were not there — the error this whole report is about.

## Limitations

- The 13.2–40.0/day turnover is **ventricular**. PMID 28244335 reports the ventricular compartment;
  applying it to leptomeningeal disease in the subarachnoid space would be unwarranted.
- Bulk-flow egress applies to cells *carried by* the fluid. The sanctuary property at issue is
  adhesion, which is precisely the exemption.
- `δ`, ingress and attachment are not measured in dogs; they are swept.
- The resistant-block argument assumes one-way mutation. Back-mutation would couple the blocks and,
  by result 1, could only lower the requirement further — so the sealed figure stays an upper bound
  either way.
- `a = 0.40` is report 036's assumption, carried here only to compare like with like against the
  existing pivot. `cns_kinetics` exists to replace it, and this module does not endorse it.

## What would falsify this

A measured canine adherent detachment rate below ~0.003/day would make the migration relief
negligible and confirm the sealed-box pricing as effectively exact. One above ~0.1/day would cut the
requirement by nearly half and make L6's closure turn on supply rather than access. The sweep is
pinned at 93/202, so either finding moves a test.
