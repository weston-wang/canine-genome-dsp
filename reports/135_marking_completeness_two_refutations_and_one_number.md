# Report 135 — Marking completeness: two refutations and one unowned number

**Status:** computationally_predicted. **Route status: L6 PARTIAL. Programme verdict: NOT DURABLE.**
Nothing here promotes an open route. Two of the three results are negative.

## The premise report 134 got wrong

Report 134 left closure resting on two quantities and declined to price either. Of the first it
said: *"unmeasured in every species, because all studies report fluorescence intensity rather than
per-cent positive."*

That is true of the reported statistic and **false of what the statistic implies.** PMID 31807524
states it plainly — *"The median fluorescence intensity was calculated by FlowJo"* — and a median
is a **rank statistic**. A population whose median moves 1.5–2.4× constrains how much of that
population moved. Calling it a measurement gap was the easy move; computing the constraint is the
right one.

## Result 1 — the implied marked fraction never reaches the requirement

Two-population mixture: a fraction *p* of cells become marked, the rest stay at the unmarked
log-normal distribution with geometric spread σ_g. For *p* < 0.5 the population median is the
0.5/(1−*p*) quantile of the unmarked distribution, so *F* = σ_g^Φ⁻¹(0.5/(1−p)) and *p* follows.
Above one half a median carries no information about the marked fraction, so the implied value
**saturates at 0.50**.

| σ_g | implied *p* at F = 1.5 | implied *p* at F = 2.4 |
|---|---|---|
| 1.2 | 0.4934 | **0.5000** |
| 1.5 | 0.4057 | 0.4922 |
| 2.0 | 0.3062 | 0.4424 |
| 2.5 | 0.2548 | 0.3978 |

**Implied: 0.2548–0.5000. Required: 0.5386–0.5792.** The gap at the arm's single best corner —
top of the measured fold bracket, tightest instrument spread, most forgiving burden — is **0.0386**,
and it is in the wrong direction. `sweep_flow_spread` → **ROBUSTLY_OPEN, 0/2002**.

Treating the marked population as cleanly separated from the unmarked one is conservative in the
direction that matters: overlap *lowers* the implied fraction and never raises it. So this is a
ceiling, not an estimate.

## Result 2 — the disseminated stratum is REFUTED, not open

A field enclosing disseminated peripheral nervous system disease approaches total body, and canine
total-body tolerance is **measured, in species**:

- **450 cGy is the "barely 'lethal' dose"** — almost 60% of DLA-identical marrow grafts failed at
  it, n = 39 (PMID 10360586).
- **10 Gy is "a uniformly lethal dose in dogs"** (PMID 9039935).

At 2 Gy per fraction that budget buys **two fractions**, which demand a per-fraction marking
probability of **0.99998**. The median shift implies at most 0.50 — a shortfall of 2.0× on a
quantity bounded above by 0.5 at every spread. No endoplasmic-reticulum stress response closes it.

**This is a refutation on in-species dose data, not a route awaiting an assay.** Negative results
are first-class outputs.

Independently corroborated: dogs on doxorubicin-containing protocols still present with
nerve-compartment disease, and the one canine case inside this compartment that combined
irradiation with systemic therapy recorded it as "ineffective" (PMID 24419974) — which under report
034's rule refutes. A systemic marking agent that must cross the barrier is refuted here twice over.

## Result 3 — the enclosable stratum reduces to one number the platform does not own

At the best implied marking probability (0.50) and the maximum tolerated canine course
(25 × 2 Gy = 50 Gy), the compartment contains no unmarked cell **iff its burden is below
3.36 × 10⁷ cells**.

Run it the other way: assuming the full systemic lethal burden sits in the sanctuary, completeness
needs **32 fractions = 64 Gy**, which is **9 Gy over** the 50–55 Gy canine ceiling. So the arm fails
by a margin on dose, not by a hair — *unless* the sanctuary burden is small.

**The platform has no measurement of the sanctuary burden, and I am not assigning one.** Taking a
fraction of the systemic lethal burden and calling it the compartment's is precisely the move report
129 was retracted for. The threshold is stated; the quantity is left unowned and named as the next
measurement.

## The second marking route was refused in the direction it was wanted

Phosphatidylserine was the obvious candidate for an independent eat-me signal: the joint
per-fraction probability 1−(1−p_CRT)(1−p_PS) would clear 0.579 with each route at only ~0.4,
closing the gap in Result 1 without either route reaching threshold alone.

Irradiation does expose it. **And it is the canonical efferocytosis ligand.** The published
combination that works *blocks* it: anti-PS antibody with 10 Gy whole-brain irradiation doubled
median survival and rendered 13% of rats with intracerebral F98 glioma disease free, because
irradiation-induced PS exposure "likely suppresses tumor antigen presentation, and 2aG4 blocks this
tolerogenic effect" (PMID 19887482).

One distinction is worth keeping rather than discarding with the finding: **tolerogenic efferocytosis
still removes the cell.** L6 asks for clearance from a sanctuary, not for priming — priming is L9's
route and is already closed. So PS-mediated clearance would satisfy L6 while being useless for L9.
No magnitude is taken from it all the same, for two reasons: the irradiation-induced PS in that work
is on tumour **vasculature** rather than on lymphoma cells, and the canine in-compartment experiment
above was ineffective.

## What changed and what did not

**L6 remains PARTIAL. The lymphoma programme remains NOT DURABLE.** Report 134 replaced a missing
term with two numbers; this report decides both:

| Residue from report 134 | Status now |
|---|---|
| Per-fraction marking probability "unmeasured" | **Bounded above at 0.50** by the published median statistic; requirement 0.539–0.579 never met; sweep ROBUSTLY_OPEN 0/2002 |
| Field enclosability of the nerve compartment | **REFUTED** for the disseminated stratum (3 of 4 canine reports) on canine TBI data |
| — | Enclosable stratum (1 of 4) reduces to **one unowned number**: sanctuary burden < 3.36 × 10⁷ |

**A stratum claim is not a population claim.** Report 040 built the scope machinery for exactly
this, and closure available on a stratum covering one of four canine presentations cannot be
reported as closure of L6.

## Falsifiers

1. A flow-cytometry readout giving ecto-calreticulin **per-cent positive** (not MFI) on canine
   B-cell lymphoma after 2–4 Gy. Sustained *p* > 0.58 refutes the bound derived here and closes
   completeness; *p* < 0.58 confirms it and refutes the arm.
2. A measurement of the sanctuary burden in canine neurolymphomatosis or CNS lymphoma below
   3.36 × 10⁷ cells closes the enclosable stratum. Above it, the stratum is refuted too.
3. Evidence that the unmarked flow distribution in PMID 31807524 is tighter than σ_g = 1.2 would
   raise the implied fraction — but it saturates at 0.5, so no spread value closes the gap. This
   falsifier **cannot** succeed, which is why the sweep is ROBUSTLY_OPEN rather than sensitive.
4. A marking modality with no dose budget at all — one whose completeness does not scale with
   delivered dose — would bypass Results 2 and 3 together. None is enumerated.

## Limitations

σ_g is a conventional instrument parameter, not reported by PMID 31807524, and is swept 1.2–2.5.
The mixture model assumes clean separation (conservative). Canine total-body tolerance is quoted
from marrow-transplant conditioning studies whose endpoint is engraftment and lethality, not
marking, and is used only as a dose budget. The 3.36 × 10⁷ threshold inherits every assumption of
the independence model above it.

## Verdict

The marking arm as published **cannot deliver completeness over a canine-tolerated course**, and
for three of four canine presentations it cannot be delivered at all. L6 stays PARTIAL. Twenty-five
consecutive reports have failed to close it.
