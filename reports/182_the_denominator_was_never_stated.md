# Report 182 — The denominator was never stated

**Status:** computationally_predicted (CP-158). **Corrects CP-157 (report 181).**
**Route touched:** L6 (CNS pharmacological sanctuary), lymphoma. **Route moved:** no.
**Module:** `canine_onc.escape.l6_denominator_and_taxonomy`.

## The correction

Report 181 established that the two nimustine-treated dogs of PMID 37756055 were
**eradicated**, not merely controlled. That deduction stands: it rests on the dogs'
own off-therapy survival (2430 and 1100 days) against the 18-dog cohort's growth
floor of 0.020263/day, both canine, no cross-species transfer, and no denominator
enters it anywhere.

Report 181 then took a second step, and that step is where it went wrong. It wrote
"two eradications in two attempts", formed Beta(3, 1), and reported a 36.8% floor on
the eradicated stratum. **The numerator is right. The denominator was a selection,
and it was never stated.** It counted the nimustine paper and no other canine CNS
lymphoma treated to a recorded outcome.

A PubMed sweep of canine CNS lymphoma finds treated **failures**, including one
treated with a **same-class nitrosourea**:

| PMID | dogs | regimen | outcome |
|---|---|---|---|
| 37756055 | 2 | nimustine + prednisolone, primary | eradicated (censored 2583 d, 1218 d) |
| 41495378 | 1 | CHOP-type then **lomustine**, salvage | progressed; euthanized |
| 40702997 | 1 | chemotherapy, neurolymphomatosis | no improvement; fatal |
| 37265807 | 1 | surgery then observation, brain relapse | euthanized on deterioration |

### The floor is a function of a choice report 181 did not state

| inclusion rule | s/n | posterior | 5th percentile |
|---|---|---|---|
| nimustine, primary intent (report 181's) | 2/2 | Beta(3, 1) | **0.368** |
| + same-class nitrosourea salvage failure | 2/3 | Beta(3, 2) | **0.249** |
| + every treated failure found here | 2/5 | Beta(3, 4) | **0.153** |

A **2.4-fold span**. Which rule is right is genuinely arguable — the lomustine case
was salvage in a dog already failing systemic therapy, not primary intent, and a
neurolymphomatosis is a different anatomical problem. The point is not that 0.153 is
the right answer. The point is that **an unstated inclusion rule is an unstated
result**, and report 181 silently took the most favourable one.

Report 150's rule in another guise: a comparison that could not have refused measures
the choice of range. A denominator that counted only the successes could not have
produced a low floor.

**What is unchanged:** every rule leaves the complement open, so L6's status does not
turn on which one is picked. A stratum is not a population (report 120). L6 stays
PARTIAL either way.

## Second finding — a named external taxonomy exists, and L6 does not resolve it

Invariant 7 permits a completeness claim **only against a named external taxonomy**.
One is now available. Fonti et al. classify 92 nervous-system lymphomas, **45 of them
canine**, into **nine pathological patterns** (PMID 36899719), among them extradural
spinal (the most prevalent spinal pattern in both species), forebrain meningeal, and
lymphomatosis cerebri — first described in a dog in that series. *The remaining
patterns are not named in this report: the abstract names only some of the nine, and
inventing the rest would be fabrication.*

L6 carries **one cell** — "CNS pharmacological sanctuary" — decided by **one
penetration parameter**. That cannot be the right model for all nine patterns, and
the mismatch does not run in one direction:

- **Intravascular lymphoma** (PMID 36329600, twelve dogs) has vessels "plugged by
  neoplastic lymphocytes and fibrin". The neoplastic cells are **inside the lumen**,
  on the *blood* side of the barrier. This is not a barrier-penetration problem at all.
- **Neurolymphomatosis** (PMID 40702997) infiltrates nerve roots and ganglia, behind
  a **blood-nerve** barrier rather than the blood-brain barrier.
- **Extradural spinal masses** — the most prevalent spinal pattern — are not behind
  the blood-brain barrier either.

So some patterns need *less* penetration than L6 models and some sit behind a
*different* barrier. The mismatch cannot be signed without re-enumerating the route,
which this report does not do. What it does do is record, against the one named
taxonomy available, that **L6's enumeration is not complete**.

## Third finding — the barrier is treatment-induced

Hyokai et al. examined three recurrent canine lymphomas and found P-glycoprotein and
BCRP **negative before** anticancer drug administration and **positive after**,
expressed in capillary endothelium "such as in brain capillaries acting as the
blood–brain barrier", and proposed a blood–tumour barrier (PMID 33518631). Three
dogs, immunohistochemistry, no rate.

Every penetration figure in L6 is a **constant**. If efflux at the barrier is induced
by the course itself, penetration falls across cycles and a four-infusion course does
not deliver four equal pulses — its later pulses are worth less than its first. That
is the same direction as report 178's observation that CSF half-lives "tended to
decrease with repeated CSF perfusion chemotherapy". No rate is available, so nothing
here is priced; the direction is on the record and the magnitude is not.

## What this does not establish

1. It is **not an exhaustive enumeration**. A PubMed search is not a systematic
   review, so the denominators are *cases found*, not *cases existing* — even 0.153
   may be optimistic.
2. It does not establish which inclusion rule is correct.
3. It does not re-enumerate L6 against the nine-pattern taxonomy.
4. It does not price efflux induction: three dogs and immunohistochemistry give a
   direction, not a rate.
5. It does not disturb report 181's eradication deduction, which is independent of
   any denominator.

## Verdict

L6 remains **PARTIAL**; the programme remains **NOT DURABLE** (9 closed, L6 partial,
0 open — read from `program_closure_summary()`, not asserted). All three findings
move L6 **further** from closure, which is the honest direction. Nothing was rewired.

## Sources

According to PubMed:

- Mizutani S, et al. *Vet Sci* 2023;10(9):533. [10.3390/vetsci10090533](https://doi.org/10.3390/vetsci10090533) (PMID 37756055)
- Jung J, et al. *Vet Med Sci* 2026;12(1):e70783. [10.1002/vms3.70783](https://doi.org/10.1002/vms3.70783) (PMID 41495378)
- Müller N, et al. *J Vet Intern Med* 2025;39(4):e70189. [10.1111/jvim.70189](https://doi.org/10.1111/jvim.70189) (PMID 40702997)
- Brunati A, et al. *Can Vet J* 2023;64(6):529–533 (PMID 37265807)
- Fonti N, et al. *Animals* 2023;13(5):862. [10.3390/ani13050862](https://doi.org/10.3390/ani13050862) (PMID 36899719)
- Mattei C, et al. *Vet Radiol Ultrasound* 2023;64(2):294–305. [10.1111/vru.13165](https://doi.org/10.1111/vru.13165) (PMID 36329600)
- Hyokai T, et al. *J Vet Med Sci* 2021;83(3):473–477. [10.1292/jvms.20-0718](https://doi.org/10.1292/jvms.20-0718) (PMID 33518631)
