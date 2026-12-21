# Report 229 — The intracellular step is owned for the wrong cell

**Status:** self-correction plus a negative result. L6 stays PARTIAL; the programme
stays NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_intracellular_step_is_owned_for_the_wrong_cell`
**Follows:** report 227 (a protein tracer is not a solute), report 228 (no dog failed
only in the nerve).
**Source:** PMID 38331886 (Hu et al., *Fluids Barriers CNS* 21(1):13, 2024), read in full.

## What report 227 got wrong about its own evidence

Report 227 recorded two numbers from PMID 38331886 — **0.55** for paclitaxel and **0.41**
for vincristine — as label-ambiguous between the tissue ratio and the intracellular ratio,
declined to use either, and stated that only *"the source's Fig. 3A/3B values, or a
correction from its authors"* could resolve it.

**That statement is withdrawn.** The paper resolves the ambiguity itself, in prose, in its
results, one paragraph before the sentence report 227 quoted:

> "the entry of these two drugs into SN parenchymal cells was limited, reflected by
> K_p,uu,cell,SN < 1"

The label is explicit, the tissue is named, and no figure is transcribed. **0.55 and 0.41
are the intracellular ratios.** Report 227 had the full text in hand and did not read far
enough.

The *caution* was right — using an ambiguous number would have been the failure mode
AGENTS.md invariant 1 forbids, and had the reading gone the other way the numbers would
have contradicted the stated 4.4. Only the claim about what disambiguation would require
was wrong. Report 227's field is kept verbatim in the source, labelled
`AS WRITTEN AT REPORT 227`, with the correction stated beside it, so the error stays
legible rather than being edited away.

## Resolving it runs against the route, twice

### 1. The enrichment is a product, and report 227 priced one factor

Tubulin is intracellular, so a taxane's target sits behind **two** barriers in series: the
blood-nerve barrier (active influx, `K_p,uu,SN` ≈ 4.4) and the parenchymal cell membrane
(`K_p,uu,cell,SN` ≈ 0.55, a **1.8-fold loss**).

| Site | interstitial | intracellular | **composite** |
|---|---|---|---|
| sciatic nerve | 4.4 | 0.55 | **2.42** |
| dorsal root ganglion | 4.4 | 1.4 | **6.16** |

The enrichment that acts at the target is **2.42, not 4.4**. It is still above unity — the
drug does concentrate — but the correction is adverse by a factor of 1.8, and an enrichment
is not a kill rate in any case.

The two PNS sites differ **2.5-fold** in composite enrichment. Report 226's partition names
neither: it names *"peripheral nerve"*. A quantity owned for one does not price the other.

### 2. The second factor was measured in the wrong cell

`K_p,uu,cell,SN` was measured on **nerve parenchymal cells** — Schwann cells and axons. The
source states the mechanism itself: it attributes the SN / DRG / brain spread to **neuron
number and β-tubulin expression levels** in those tissues, i.e. to properties of the
resident neural cells.

The target of a lymphoma arm in the endoneurium is an **infiltrating lymphoma cell**. It
shares the interstitium with Schwann cells and nothing else — not their tubulin content,
not their transporter complement. Using 0.55 to price a lymphoma arm is a transfer across
**cell type**.

That is the **eighth** member of the transfer-class family: endpoint (193), arm (197),
regimen (205), quantity (207), molecule (208), compartment (209), objection (213), and now
cell type. Report 227 demonstrated molecule-class transfer on a cell that **types** a route;
this is the same failure one level down, on the quantity that would **price** one. **All
eight were found by reading. None has a detector.**

## A third finding: the backbone's own vinca is pumped out at that barrier

From the same reading, independent of the above: the source states that *"active efflux
dominated the transport of vincristine … at the BDB and BNB"*, and gives
`K_p,uu,cell,SN` = **0.41**.

**Vincristine is in the CHOP backbone this programme prices.** So the backbone's own
microtubule arm is effluxed at the blood-nerve barrier and excluded from nerve parenchymal
cells. The two microtubule agents behave **oppositely** at the same barrier despite sharing
a target.

This is a named mechanism for why that arm does not serve this stratum, and it is
independent of report 228's ascertainment problem. It is a statement about the **arm**, not
the anatomy: it neither makes the stratum a sanctuary nor opens the route, and it does not
resolve report 228's UNDETERMINED. What it does say is that the microtubule agent worth
pricing here is the influx-dominated one — which is not the one already in the protocol.

The barrier-level statement survives the cell-type caveat because it is a property of the
endothelium. The 0.41 does not: it prices vincristine's entry into Schwann cells.

## Report 228's limit 5, answered

Report 228 flagged that reports 122 and 123, which ground the **intraparenchymal** stratum's
clearance evidence, might carry the same necropsy-ascertainment weakness.

**They do not.** They rest on prospective murine orthotopic **experiments** in which every
arm reached morbidity — a finite median measured under a planned endpoint, which report
034's rule refuses on its own terms. A planned endpoint is not a death-conditioned case
series: an animal that cleared would be observed and reported, so the counter-example is not
structurally excluded. Those reports do carry a mouse→dog species transfer, which their
provenance already declares, and a recorded 1.5–10.3× rate gap. Neither is an ascertainment
problem.

The check was run and found nothing. That is recorded as a negative result.

## Net effect on closure

The solute route report 227 made priceable is **still unpriced** — but the reason has
changed. Report 227 said the one quantity needed was a canine lymphoma kill rate for a
taxane arm. It is not: the **intracellular factor is owned for the wrong cell type**, and
for the right one it is owned in no species. What would own it is an unbound
intracellular-to-interstitial ratio for a taxane in a canine lymphoma cell — measurable in
CLBL-1 or CL-1, against a canine lymphoma potency.

`binding_stratum_served` stays unmet. `program_closure_summary()` reports
`partial = ('L6',)`, `verdict = 'NOT DURABLE'`, `conjunction_holds = False`.

## Detector state

Every pin is unchanged: `constants_with_an_inferable_kind` 292,
`stale_claim_census` 14/14, `audit_dependent_quantities` `no_drift_detected` True,
`enforcement_census` 24 bounds / 0 unenforced, `saturation_scan` 11,
`kind_agreement_scan` 6, `regional_averaging_audit` 4 sites / 0 undeclared,
`conjunct_staleness_scan` 9. The six new ratio constants are **untyped** by the kind
inference — a dimensionless ratio matches no pattern, which is report 224's named and
unbuilt dimensionless-kind table extension, now with six more instances.

## What this does not establish

1. It does not close L6. Resolving an ambiguity *against* the route is not progress toward
   closing it.
2. It does not price the solute arm.
3. It does not establish that a taxane would **fail** in the endoneurium. A lymphoma cell's
   intracellular ratio could be above or below a Schwann cell's; the point is that nothing
   owns it.
4. It re-measures nothing. Both factors are rat values read out of one paper's prose, and
   the composite assumes independence the source does not test.
5. It does not resolve report 228's UNDETERMINED.
6. It does not build the cell-type-class detector it names.
7. It does not audit the rest of report 227 for the same under-reading. The systematic
   citation audit across the package's 360+ PMIDs, now offered **five** times, would be the
   way to find out whether there are others.
8. It does not check whether the DRG rather than the sciatic nerve is the relevant sub-site
   for canine neurolymphomatosis — and they differ 2.5-fold.
