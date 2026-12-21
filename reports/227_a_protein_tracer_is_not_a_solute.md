# Report 227 — A protein tracer is not a solute

**Status:** computationally_predicted (a load-bearing cell retyped on new canine evidence; no route closed)
**Route:** L6 (sanctuary), canine lymphoma
**Predecessors:** 120, 126, 178, 205, 208, 215, 216/217, 219, 223, 224, 226

## The cell that was typed by the wrong molecule

The sixteen-cell access table typed `(peripheral nerve, from blood, solute partition/diffusion)`
as **`NOT_REACHED`, canine-MEASURED**, on the authority of **PMID 8235811** — an *intravenous
protein tracer* absent from dog endoneurial space of the spinal nerve root, in the same experiment
in which subarachnoid tracer crossed. The module said so in its own words: "For a solute it is
canine-MEASURED."

A protein tracer is not a solute. A 40–70 kDa protein crosses an endothelium paracellularly or not
at all; a tight junction that excludes it says nothing about an 854 Da lipophilic transcellular
permeant. **Report 208 named this transfer class — molecule-class — and the package never built its
detector. This is its first demonstrated instance on a cell that types a route.**

## The canine refutation

According to PubMed, **PMID 1850399** (Hamilton et al., *J Am Vet Med Assoc* 198(4):635-8, 1991):
a 12-year-old Golden Retriever with **mycosis fungoides** — a cutaneous T-cell lymphoma, so a dog
with a lymphoid malignancy on a vincristine-containing protocol — received 16 weekly vincristine
injections and developed peripheral neuropathy. EMG was consistent with muscle denervation, motor
nerve conduction velocity was depressed, and a **common peroneal nerve biopsy showed severe nerve
fibre degeneration**. Both resolved after 2.5 months off drug.

The common peroneal is a **distal limb nerve behind the blood–nerve barrier**, not a spinal root —
the exact sub-compartment report 223 computed as unreachable by diffusion and migration from CSF,
and report 224 priced at 1.22 effector-days per target. A drug cannot degenerate axons it does not
reach, and reversal on withdrawal makes the effect pharmacological. **A systemically administered
small molecule reaches distal canine endoneurium at pharmacodynamically active concentration**, in
the reference species, by histology, for the mode the mistyped cell names.

## The magnitude at the same barrier

**PMID 38331886** (Hu et al., *Fluids Barriers CNS* 21(1):13, 2024) measured unbound
tissue-to-plasma ratios (`Kp,uu`) for eleven small molecules at the rat sciatic nerve, DRG, brain
and spinal cord. Three statements are explicit in its prose:

| | `Kp,uu` | reading |
|---|---|---|
| paclitaxel, sciatic nerve and DRG | **≈ 4.4** | **active influx** at the blood–nerve and blood–DRG barriers |
| paclitaxel, vincristine, methotrexate, nilotinib — brain and spinal cord | **0.00074 – 0.12** | efficient efflux |
| vincristine, blood–nerve barrier | efflux-dominated, but PNS "substantially higher" than CNS | |

The peripheral-to-central exposure ratio is therefore **37- to 5946-fold**. The blood–nerve barrier
is not a blood–brain barrier for a small molecule, and **for a taxane it is not a barrier at all —
it is a pump pointing inward.**

**This needs no plasma free fraction.** `Kp,uu` is a ratio of *unbound* concentrations on both
sides, so the unowned canine free fraction cancels: whatever free concentration an arm achieves
systemically, the endoneurium sees 4.4 times it. Nothing is swept — a sweep over an unowned free
fraction until a corner cleared would be report 197's defect, and this argument has no swept factor.

**Two numbers in the source are label-ambiguous and are used nowhere.** It writes "limited
intracellular entry in the SN (`K_p,uu,SN_` 0.55 and 0.41, respectively)" inside a sentence about
*intracellular* accumulation whose neighbouring clauses use `K_p,uu,cell_`. If those were the
tissue ratios they would contradict the stated 4.4. Picking the reading that suited the argument is
exactly what invariant 1 forbids, so neither number enters the package.

## Report 126's corollary does not bind here

`L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` requires "an arm whose reach is not a geometry — one
carried to every cell by a process without a boundary." A carrier-mediated influx transporter on
the compartment's own capillary endothelium is exactly that: not a diffusion length from a surface,
but a perfusion-limited process at every capillary of a compartment whose perfusion report 224 owns
(4.4 mL/min/100 g, PMID 7899983). **The corollary is not refuted in general** — this is its third
scoped exemption, after report 203's circulating cellular effector and 206's self-amplifying one,
and the first for a solute.

## Canine taxane administrability is owned; activity is not

| | IV (PMID 22072863) | oral + encequidar (PMID 40010801) |
|---|---|---|
| cohort | 3 normal hound dogs | **19 client-owned dogs with spontaneous malignancy** |
| MTD | **120 mg/m²** | **90 mg/m²** × 3 d/wk × 3 wk |
| DLT | grade 4 neutropenia (160, 240 mg/m²) | grade 3–4 GI, grade 4 neutropenia, AKI (120 mg/m²) |
| hypersensitivity | none, no premedication | — |
| C_max / AUC(0–24) / t½ | 319–4531 ng/mL / 285–1316 ng·h/mL / 9.9–203.4 h | — |

The PK is carried as ranges, never as central values: C_max is non-monotonic in dose and the source
attributes the variability to the suspension. **Neither study reports lymphoma activity** — one was
in normal dogs, the other a mixed-histology tolerability study. Administrability is not activity and
no kill rate is derived from a dose ceiling.

Encequidar is worth naming for a second reason: PMID 38331886 reports vincristine's transport at
the blood–nerve barrier as efflux-dominated, and a co-administered P-gp inhibitor with an
established canine MTD is a **named, dosable partner for that specific obstacle** — a combination
to price, not a closure.

## The error ran adverse to the package's own conclusion

The mistyping made L6 look **more** sealed than the evidence supports. The package refused a route
on evidence that does not bear on it. That is conservatism in the wrong direction, and it is
recorded here as an error rather than as caution.

## Two detector misfires, one of a new shape

Both constants this report adds to the kind table are typed wrong:

- **`CANINE_TAXANE_HALF_LIFE_HOURS` → TIME_DAYS.** Right dimension, wrong unit — report 178's
  unit-within-dimension gap, **fourth** demonstrated instance (report 223 found
  `CHEMOKINE_HALF_LIFE_HOURS` under the same pattern). Because TIME_DAYS and RATE_PER_DAY are a
  declared incompatible pair, the mistype **suppresses** findings: a false negative.
- **`THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION` → POPULATION_FRACTION.** The pattern `_fraction`
  matched the last word of a *sentence used as a constant name*. **A new shape:** report 224's gap
  was that `_fraction` need not mean a population's; this constant is not dimensionless — it is not
  a number. No dimensionless-kind table fixes it; the inference must check that a constant holds a
  number before assigning it a kind.

Neither constant was renamed. The triage vocabulary also gained a kind: a module written to refute
a superseded claim must **quote** it, and the staleness scan cannot tell an assertion from its
quotation, so `QUOTED TO BE REFUTED` was added rather than `INCIDENTAL MENTION` stretched to fit.
Report 227's own prose broke `every_candidate_matched_exactly_once`; it is restored at 14/14.

## What did not move

```
closed   ('L1','L2','L3','L4','L5','L7','L8','L9','L10')   9 routes
partial  ('L6',)       open  ()
verdict  NOT DURABLE        conjunction_holds  False
L6 conjuncts: barrier True | magnitude True | binding_stratum_served False
access-table census: NOT_REACHED 4, REACHED 5, UNOWNED_HERE 4,
                     EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED 2, UNTESTED 1
```

**No route closes.** The conjunct holding L6 open asks for *clearance*, and arrival — however well
quantified — is not clearance. The **deciding cell is the cellular one** and is untouched.

What changed is that **the solute route into the binding stratum is priceable for the first time**.
It was barred a priori twice over — by a cell typed `NOT_REACHED` and by report 126's corollary —
and both bars are lifted for this molecule class, neither in general. **The one quantity now needed
is a canine lymphoma kill rate for a taxane arm against the guarded bar of 0.099/day.**

## Limitations

See `what_the_retyping_does_not_establish()` — eight. The most consequential: **it does not explain
why lomustine with irradiation failed in PMID 24419974.** A nitrosourea is the most brain-penetrant
class the package carries, and if nerve admits small molecules at least as well as brain, that
failure points at *pharmacodynamics* rather than access — which would move the nerve stratum's
refusal out of L6 (sanctuary) and into L5/L8. This report does not pursue that, and it is the single
most informative thing left to pursue about this stratum.

Also: the 4.4-fold influx is rat-measured and transferred as a ratio; a canine measurement could be
below unity. PMID 8235811 is **re-scoped to macromolecules, not retracted**, and remains
load-bearing for every antibody and protein arm. And the molecule-class detector report 208 named
is still not built — one instance is now demonstrated, and no audit would find the next.

## Reproduce

```bash
PYTHONPATH=src python3 -c "
from canine_onc import escape as e
print(e.decide_solute_mode_retyping()['status'])
print(e.the_peripheral_to_central_exposure_ratio()['pns_to_cns_ratio_span'])
print(e.program_closure_summary()['verdict'])"
PYTHONPATH=src pytest tests/test_onc_escape.py -k report_227
```
