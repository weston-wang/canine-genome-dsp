# Report 420 — A dog got the intervention I called for. It worked in 24 hours and lasted 3 weeks.

**Status:** completed. **Routes closed: 0. Verdicts changed: 0.** Lymphoma stays **open**.

This is the strongest single document in the arc, and it is evidence against my own framing.

## The case

According to PubMed, a 4-year-old crossbred dog with stage Vb multicentric lymphoblastic B-cell lymphoma achieved **complete clinical remission** on a modified L-LOP protocol with cytosine arabinoside. Four weeks later it deteriorated neurologically — spinal pain, proprioceptive deficits — **without peripheral lymphadenomegaly**, with MRI and CSF analysis consistent with meningeal and spinal cord infiltration at L3. Intrathecal cytarabine and methotrexate were given **into the cisterna magna**. **Clinical signs resolved within 24 hours** and the dog was asymptomatic for 3.5 weeks. CNS relapse was then suspected, repeat intrathecal chemotherapy was declined, and the dog was euthanised 9 weeks after diagnosis ([DOI](https://doi.org/10.3389/fvets.2023.1209935)).

The authors report it as the first description of clinical benefit from intrathecal methotrexate and cytarabine for canine CNS lymphoma, and state their conclusion plainly: this approach **can induce a short-lasting CNS clinical remission (3 weeks)**.

## What it confirms

**The sanctuary escape is observed, not inferred.** Systemic complete remission, then compartment relapse with no peripheral disease. That is the failure mode this entire analysis exists to predict, seen directly in a dog. It is the second such case the arc has found after the CTVT dog of report 417 — and the cleaner one, because here the systemic disease was *still controlled* when the compartment failed.

**The direct route is not hypothetical.** Report 418 scored "in the compartment" at access 1.0 and named it one of only two modalities reaching the thresholds. A dog received exactly that, and the 24-hour resolution says delivery and kill both happened. Report 419 could not find canine evidence for the *cell* route; this is canine evidence for the *direct* route, and it is positive.

## What it refutes, which is my own framing

Report 418 computed an access threshold per open row and treated reaching it as the thing the row waits on. Here access was effectively **1.0**, kill was evidently delivered, **and the row did not close.** Three weeks is not durability on any reading.

**So the threshold is a lower bound, not a closure condition.** Report 418 establishes what is *necessary*. This case establishes that it is *not sufficient*.

## And my engine cannot represent why

Report 408 recorded that the program simulation has **no exposure-duration term** — an arm contributes a kill rate that persists for the whole horizon. A single cisternal bolus is the opposite of that. The observed shape, response in a day and relapse at three weeks, is what a bolus produces against a population with a quiescent fraction: dividing cells die, non-dividing cells are untouched, and they resume. My lattice *carries* quiescence — that is what the 2×2 block is for — but has no way to say the drug was present for a day and gone after, so **it cannot produce this curve at all.** The defect is structural, it was already named, and this is the first canine observation that makes it bite.

## The forward path sharpens

Not *reach the compartment* but **maintain exposure inside it**. In this dog repeat intrathecal chemotherapy was **declined, not tried and failed** — so the one comparison distinguishing a delivery failure from a duration failure was never run. That makes repeated or constant-rate intracompartmental administration the deciding experiment for this row, which is what this project had already named, and this case shows *why* it is the right one rather than merely a reasonable one.

## Sixth correction, third against closure

Three toward, **three against**. The ratio is now even, and all three against were found by testing a claim this project had made rather than by seeking more support for it.

## Limitations

One dog. **No CSF drug concentration was measured**, so this case supplies no access *number* and cannot be used to grade the 1.0 — resolution of clinical signs is an inference about kill, not a measurement of it. The 3-week relapse was *suspected* clinically, not confirmed by imaging or cytology. Repeat dosing was declined by the owner, so the duration hypothesis is untested in either direction. Euthanasia at 9 weeks truncates everything. Lymphoma stays open; this makes its open verdict better founded and considerably more specific.

> **Built in report 421.** The missing exposure-duration term now exists, and its first result is
> negative: **11 of 24 sampled parameter combinations** reproduce this dog's three-week relapse,
> so the case identifies no parameter. The **dosing interval** is identifiable regardless — redose
> inside ~80% of the single-dose remission duration, i.e. **inside ~19 days** for this dog.
