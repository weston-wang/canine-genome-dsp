# Report 240 — The regimen report 228 called unnamed is named, and it separated two compartments

**Claim level:** computationally_predicted *(the measurement is `Grade.MEASURED`; the inference from
it is n = 1)*
**Route:** L6 (sanctuary), lymphoma. **Status after this report: PARTIAL. Unchanged.**
**Programme verdict: NOT DURABLE.** Closed 9, partial `('L6',)`, open 0.
**Direction: this cuts AGAINST closure.**

## The correction

Report 228 built `l6_no_dog_failed_only_in_the_nerve` to narrow L6's clearance refusal to what the
canine cases actually support. Its central finding was a zero — `no_dog_failed_only_in_the_nerve` —
and it rested on one record:

> `regimen="chemotherapy, agent and schedule NOT NAMED by the report"`

Its module docstring describes the case table as **"every canine neurolymphomatosis report, read in
full rather than by abstract fragment."** For PMID 40702997 it was read by abstract fragment. The
abstract says only *"Chemotherapy ensued with no improvement of clinical signs."*

According to PubMed, the full text of **PMID 40702997**
([DOI](https://doi.org/10.1111/jvim.70189), Müller et al., *J Vet Intern Med* 39(4):e70189, 2025,
PMC12287653) names the regimen, gives every dose and interval, states why those agents were chosen,
and reports the CSF cell count and protein **before and after, as numbers**.

## What the full text says

A 10-year-old mixed-breed dog with **primary** peripheral-nervous-system T-cell lymphoma (CD3+ in
>95% of CSF cells, PAX5+ in <3%) received:

| agent | dose | day |
|---|---|---|
| cytarabine | 150 mg/m² SC q12h × 48 h | 0 |
| prednisolone | 40 mg/m² PO q24h → 30 → 20 | 0 onward |
| vincristine | 0.7 mg/m² IV bolus | 7 |
| lomustine | 60 mg/m² | 14 |

The report states the agents *"were chosen based on their documented ability of crossing the
blood–brain barrier in dogs."* Toxicity was VCOG grade II then grade I diarrhoea, with **no
neutropenic or thrombocytopenic event and no hospitalisation** — so dose intensity was not
compromised. L-asparaginase was unavailable and not given.

**Compartment 1 — CSF, over 21 days:**

| | day 0 | day 21 | fold |
|---|---|---|---|
| nucleated cells /µL | 837 | **22** | **38.0×** |
| protein mg/L | 14,843.8 | **1,840.3** | **8.1×** |

**Compartment 2 — nerve, over the same 21 days:** new facial paralysis, new Horner's syndrome on the
left, segmental reflexes gone from "markedly reduced" to **completely absent** in three limbs,
euthanasia. Necropsy: severe-to-complete subdural, intraneural and intra-ganglionic infiltration at
**C6, C7, L2, L3 and L6**, diffuse intraneural infiltration of the left brachial plexus, thickened
spinal nerve roots and ganglia, spheroids and Wallerian degeneration in the sciatic nerve.

## Why this is the observation report 228 said did not exist

`the_decisive_observation()` states the required shape: *"one dog in documented systemic remission
with progressive neurolymphomatosis."*

This dog is a **cleaner** instance than the one asked for, because there was **no systemic disease to
confound it**: the report establishes the lymphoma as primary to the PNS, with spleen and abdominal
lymph nodes histologically free of neoplastic cells. The only two compartments with a measurable
readout were CSF and nerve. A named, multi-agent, deliberately CNS-penetrant regimen cleared one
38-fold and failed in the other, **in the same animal, over the same 21 days**, with the failure
ascertained by necropsy rather than inferred.

That is a compartment-specific treatment failure. `compartment_specific_failure` is corrected from
`False` to `True` in report 228's own table; `n_with_compartment_specific_failure` goes 0 → 1 and
`no_dog_failed_only_in_the_nerve` goes True → **False**.

**What report 228 got right and keeps:** its reading of PMID 24419974, whose lomustine-plus-radiation
failed against bulk disease in four organs and a thoracic mass and therefore discriminates nothing.
That finding is untouched, and it is precisely why a second case was needed.

## The arithmetic

- CSF net decline **0.17328/day** (ln 38.0455 / 21).
- Gross kill **≥ 0.26328/day**, adding back the 0.090/day growth bar. One-way bound: faster growth
  means more kill.
- **2.659 ×** the guarded bar (0.099), and **97.5%** of `BACKBONE_KILL_SWEEP`'s upper end (0.270) — a
  sweep bound that until now had no canine CSF measurement behind it at all.
- Nerve compartment: net rate **≥ 0**, bounded by clinical progression, **not measured**. No number
  is asserted for it.
- **Differential ≥ 0.17328/day = 1.750 × the guarded bar.** A bound at both ends: the CSF figure
  under-states the kill and the nerve floor under-states the growth.

## A check the package gains, and one it loses

Two of the four agents are priced in `ARM_TABLE` — nitrosourea 0.150/day at `cns_access` 0.6 and
prednisolone 0.100/day at 0.4. The additive CNS-delivered model predicts **0.130/day**. Measured net
is 0.173/day; derived gross is ≥0.263/day. **The model under-predicts the only canine CSF measurement
available, by 1.33× on net and 2.02× on gross**, counting two of four agents — cytarabine and
vincristine are priced nowhere in this package.

That bears on report 234's named-and-unbuilt act of changing `cns_delivered_rate` from a sum to a
conjunction. A conjunction is smaller than a sum, so **that correction moves the prediction further
away from the data**. It may still be right on mechanism; this report records that its direction runs
against the one measurement there is, which is the kind of thing that should be known before it is
done.

## Where the deficit moves

The dorsal root **ganglion** was severely infiltrated at death. Per PMID 12168661
([DOI](https://doi.org/10.1016/S0736-0266(01)00170-X)) the canine DRG has fenestrated vessels and
**no blood-nerve barrier** — it is the accessible sub-compartment, the one a barrier argument
predicts should have been served by a CNS-penetrant regimen. It was not.

**So a barrier alone does not explain the failure.** The deficit moves from *delivery*, which this
package has priced across many reports, toward *the kill rate achievable in situ* — report 133's
quantity that exists in no species. Three reports already pointed there:

- **126** — the residue is extravascular and non-focal, so no delivery arm reaches it.
- **133** — the rate a marking or opsonising signal produces in the endoneurium is unowned.
- **238** — an endoneurial cell is packed between fibres it must displace, 2.24–2.45 profiles each.

The mechanistic reading: **a cell in CSF is in suspension and fully exposed to the bulk
concentration; a cell in the endoneurium is one of a packed sheet.** The same plasma concentration
does not buy the same per-cell exposure. This case is the first canine observation *consistent* with
that being the operative difference — and consistency is not demonstration. What would test it is an
in-vitro comparison of suspended against packed canine lymphoma at equal bulk concentration, which is
not a dog study.

## The direction, stated plainly

**This makes L6 harder to close, not easier.** It is evidence that the peripheral-nerve stratum
behaves as a sanctuary rather than as a compartment that merely received an inadequate regimen.
`cleared_systemically` stays `False`, `is_served` stays `False`, `binding_stratum_served` stays UNMET,
L6 stays PARTIAL, the programme stays NOT DURABLE.

What changes is the **quality of the refusal**. Report 228 showed the `False` was not discriminating;
this report shows it now is. A refusal with better grounds is a better refusal, and under this
repository's rules that is an output.

It also **costs** the programme something. Report 228 had left open the reading that this stratum
might be an L5 (persister) or L8 (niche) route expressed in a particular anatomy — both of which are
CLOSED here. One dog now speaks against that cheaper classification.

## What this does not establish

`what_the_separation_does_not_establish()` returns eight limits, led by **n = 1**. The governing
others: a nucleated cell count is a **concentration, not a burden**, and CSF volume was unmeasured
(the 8.1-fold protein fall corroborates but does not measure volume); **prednisolone is directly
lympholytic** against a steroid-sensitive lineage, so 0.173/day is not a general cytotoxic kill rate;
**21 days is short** and the owner then declined further therapy, with the report itself speculating
that a longer course might have helped; two of four agents are unpriced; and the
suspension-versus-packed-sheet reading is consistent with reports 126, 133 and 238 and demonstrated
by none — four reports sharing an author are not independent corroboration.

## Provenance

`the_separation_claim()`: `Grade.MEASURED`, scope `individual`, `load_bearing=True`, source PMID
40702997 full text. Three stipulated inputs, each with the direction its error runs.

## Credit

The case table, the sanctuary-observation criterion it is judged against, and the correct reading of
PMID 24419974 are all report 228's. The ganglion barrier datum is PMID 12168661, via report 216. The
packed-sheet geometry is report 238. The missing in-situ rate is report 133.
