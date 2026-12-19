# Report 154 — A refuted hypothesis, and a claim this platform repeated three times

**Status:** computationally_predicted (CP-129). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open). **Corrects:** CP-125, CP-126, CP-127.

## The hypothesis, and its refutation

Report 150 closed nerve-arm term 5 by finding the *activating* signal constitutively present and the
blocking deficit imported from a setting where it does not apply. The symmetric question for term 7:
**is the brake even engaged on this effector?** If endoneurial macrophages carry little SIRPα, no
release is needed and term 7 is satisfied constitutively, exactly as term 5 proved to be.

**Refuted, directly and in the right tissue.** According to PubMed:

- **PMID 21401967** ([DOI](https://doi.org/10.1186/1742-2094-8-24)): *"microglia and macrophages
  express both CD47 and SIRPα"*, and blocking CD47–SIRPα binding with monoclonal antibodies
  **augments** myelin phagocytosis — the brake is not merely present but actively restraining
  engulfment in nerve.
- **PMID 31883525** ([DOI](https://doi.org/10.1186/s12974-019-1679-x)): *"macrophages but not
  Schwann cells expressed SIRPα in wild-type mice."*

Recorded as a negative result rather than dropped.

## And in refuting it, the search found a false claim

Reports **148, 151 and 152** each stated that the effector-side route — an engrafting phagocyte whose
own SIRPα is disrupted — has **"no construct in any species."**

PMID 31883525 is titled ***"Deletion of SIRPα promotes phagocytic clearance of myelin debris in
Wallerian degeneration, axon regeneration, and recovery from nerve injury,"*** and reports:

> *"SIRPα−/− macrophages phagocytosed significantly more than wild-type macrophages"*

> *"Myelin debris removal, axon regeneration, and the recovery of functions were all faster in
> SIRPα−/− mice than in wild-type mice"*

That is **effector-side brake release, in vivo, in the peripheral nerve, with a functional readout.**
The platform asserted its non-existence while the experiment was in print. The claim was written once
in report 148 and copied forward twice without being checked — **the same failure mode report 152
found for the blockade constant, two reports later and in the same arm.** `defect_class_audit` tracks
duplicated *numbers*; nothing tracks duplicated *assertions*.

PMID 37872624 ([DOI](https://doi.org/10.1186/s12974-023-02929-0)) adds that deleting CD47 from
Schwann cells and from macrophages each accelerates clearance independently, so the brake in nerve is
**layered, not single** — three interactions, enumerated in `BRAKE_LAYERS_IN_NERVE`.

## Corrected in place, not merely superseded

`the_remaining_term_is_the_brake()` returned `effector_side_construct_exists: False`. A returned value
that is false must stop being returned. All four live instances across two modules are corrected with
pointers to this report, and the test that pinned the false key now pins the true ones:

```
effector_side_mechanism_demonstrated_in_vivo: True
effector_side_mechanism_source: "PMID 31883525 (...)"
effector_side_vehicle_exists: False
```

## Why this matters for the arm

Report 153 reduced the **delivered-antagonist** route to two blockers: the 0.002 penetration
coefficient (every dose inverse-linear in it) and tolerability of 99.53% erythrocyte CD47 occupancy
(the mechanism of the published anemia). **The effector-side route is subject to neither** — nothing
is delivered into the compartment, and nothing systemic blocks CD47, so there is no erythrocyte sink
and no on-target anemia.

| route | blockers |
|---|---|
| delivered antagonist | penetration coefficient; erythrocyte-sink tolerability |
| **effector-side disruption** | **a vehicle for canine monocytes** |

**The blockers are disjoint**, so neither route refutes the other. That is the reason to hold the arm
open rather than refuse it.

## What this does not do

`rate_assigned: None`. Five items in `what_the_knockout_does_not_show()`:

1. **A germline knockout is not a therapy** — null from conception, every tissue, a mouse.
2. **The readout was myelin debris, not a lymphoma cell.** Magnitude against a haematopoietic tumour
   target is unknown, and none of these papers reports a phagocytic index on this platform's footing.
3. All three sources are **murine**; no canine SIRPα-disrupted phagocyte exists.
4. The only knockdown here (PMID 21401967's SIRPα-shRNA) was **primary culture, not engrafted** — it
   demonstrates the cell biology, not the delivery.
5. **No vehicle exists** for disrupting SIRPα in a dog's monocytes, and that single item is now the
   whole of this route's gap.

The module computes nothing and prices no rate; a test asserts there is no `sweep` and no `per_day`
quantity in it.

**L6 remains PARTIAL; the programme remains NOT DURABLE.** What moved is a false statement out of the
platform: the gap narrows from *non-existence* to *a missing translational vehicle*.

## Falsification

- Transduce or edit canine monocytes to disrupt SIRPα and measure engraftment into nerve. **Failure to
  engraft refutes this route**, independently of the delivered one.
- Measure phagocytic index of a SIRPα-null phagocyte against a lymphoma target on this platform's
  footing. A value below 0.099/day refutes the arm on measured data.
- Deplete SIRPα in a canine macrophage and repeat PMID 27856424's phagocytosis assay. No increase
  would mean the murine nerve finding does not transfer to a canine lymphoma target.
