# 305 — The four unsearched routes, searched; the two partials, priced

**Status:** completed. Nothing here is a clinical recommendation.

## The defect in report 304

Report 304 classed four routes as `CLASS_ARGUMENT_ONLY` with the words *"no canine study was
found"*. **No search was run.** That is the same error the scrub in report 303 was written to
remove — treating an absence I had not established as though it were a finding. Invariant 1
requires a negative result to say it was looked for.

Searching all four changed two of them.

| disease | search result | verdict |
|---|---|---|
| oral_scc | 30 records; Sharma 2021 is decisive | **closed** |
| multiple_myeloma | 13 records; Jimeno Sandoval 2025 is decisive | **closed** |
| leukemia | 7 records, all **human** CML | class-argument-only *(searched)* |
| insulinoma L4 | 1 record, a cell-line study | class-argument-only *(searched)* |

**Tally moves from 6 / 2 / 4 to 8 closed / 2 partial / 2 class-argument-only.**

### oral_scc closes on surgery alone

According to PubMed, **Sharma 2021** *Vet Surg* ([DOI](https://doi.org/10.1111/vsu.13625),
PMID 33772819): 25 juvenile dogs with oral SCC treated with **surgery alone**, margins complete
in 24/25. **No dog had metastasis or recurrence.** Median follow-up 1556 days; median
disease-specific survival **not reached**; the single death was dilated cardiomyopathy. A
mutation-independent arm produced durable disease-free survival in every dog, so an unknown
resistance mutation has nothing to act on.

The same search also showed the radiation arm is the **wrong** arm here: **Gualtieri 2024**
*Radiat Res* ([DOI](https://doi.org/10.1667/RADE-24-00079.1), PMID 39478420), 98 dogs, found
osteoradionecrosis or oronasal fistula in **23/81 (28.4%)**, significantly associated with SCC
(*P* = 0.006).

### multiple_myeloma closes on margin, not genotype

According to PubMed, **Jimeno Sandoval 2025** *JAVMA*
([DOI](https://doi.org/10.2460/javma.24.10.0666), PMID 39842084): 20 dogs with rectal
plasmacytoma across 7 hospitals. Recurrence (6/19) was associated with **incomplete surgical
margins, distance from the anus, and surgeon experience** — anatomical and technical variables,
not molecular ones. Survival 95% / 72% / 66% at 1/2/3 years, with no progression to myeloma.

### The two that stay open, as searched negatives

Canine BCR-ABL/imatinib returns 7 records and **all are human CML papers** in which dogs appear
only as an MDCKII cell line or a MeSH term. Invariant 2 makes human data transfer input only, so
there is no canine evidence either way. Canine insulinoma genetics returns one record, a
pancreatic transcription-factor study (PMID 1714299). Both are now recorded as **searched**
negatives rather than assumed absences.

## The fractionation lever: report 304 mistook a schedule for a ceiling

Report 304 concluded that nasal carcinoma could not close because 67 Gy "is not deliverable to
this anatomy". That was right about total dose and **wrong about the conclusion, because it
priced exactly one schedule.** The linear-quadratic term rewards fraction *size*: at α/β = 10 Gy
the quadratic contribution grows with *d*.

Extra log-kill a second arm must supply, for a 20 cm³ GTV at 10% clonogenic fraction:

| schedule | total | α = 0.25 | α = 0.30 |
|---|---|---|---|
| conventional 10 × 4.2 Gy (Poirier 2021) | 42 Gy | 3.80 | 2.51 |
| **SBRT 5 × 8 Gy** (inside Gualtieri 2024's range) | **40 Gy** | 2.46 | **0.90** |
| SBRT 3 × 10 Gy | 30 Gy | 3.76 | 2.46 |

**40 Gy in 5 fractions out-kills 42 Gy in 10 by ~22×, on less total dose**, and brings the
residual requirement to **0.90 logs** — within one agent's reach, where the conventional schedule
needs 3.80. Gualtieri 2024 establishes canine precedent for exactly that range (12–40 Gy,
1–6 fractions, 98 dogs).

**Nasal carcinoma therefore closes on the relaxed bar and fails the strict bar.** Strict requires
a positive margin at every corner, and at α = 0.25 every schedule still needs a second arm while
canine sinonasal α is unmeasured. Hypofractionation is also not free — the 28.4% osteoradionecrosis
rate is the competing constraint, and it is in the falsifier.

## The CNS route is reported OPEN, and the obvious arm is ruled out

Cloquell 2022 (PMID 36600663) located the obstruction precisely: ICOCAV17 circulated in **9 of 10**
dogs and was recovered from only **3 of 9** tumours, with particle counts tracking anti-CAV
antibody. The vector was in the blood and not in the tumour, so this is **clearance, not a
barrier** — a barrier would have kept it out of the blood as well.

The arm that suggests itself is shielding the vector. **That was already in the tested arm:**
dCelyvir delivers ICOCAV17 *inside canine mesenchymal stem cells*, and still reached 3/9 tumours.
Proposing "shield the vector" would be proposing what already failed. What remains is serotype
switching away from canine adenovirus, against which dogs are routinely vaccinated, requiring a
**2.7-fold** rise in tumour reach from 0.33 to 0.90.

**It closes on neither bar and is reported OPEN.** No canine study measures tumour reach for a
non-CAV serotype, so no forward margin can be computed, and invariant 7 forbids promoting it.

## Final state of the twelve

**8 closed · 1 closes on the relaxed bar only (nasal) · 1 open on the arm (CNS) · 2 searched
negatives.** No atlas headline moved.

## Limitations

- The nasal result turns on **α, which is unmeasured in canine sinonasal tumours**. At the low
  end of the sweep the SBRT schedule still needs 2.46 logs.
- α/β = 10 Gy, 10⁹ cells/cm³ and the clonogenic fraction remain assumptions from external
  radiobiology. Full inter-fraction repair and no repopulation are assumed; both favour the
  protocol.
- Normal-tissue tolerance is **not modelled**. The 28.4% osteoradionecrosis figure is quoted as a
  constraint, not integrated into the TCP calculation, so no claim is made that 5 × 8 Gy is safe
  for sinonasal anatomy.
- The CNS 2.7-fold requirement assumes control needs ~90% tumour reach, which is a stipulation,
  not a measurement.
- Two routes remain unclosed with no canine evidence either way. They are reported as such.
