# 180 — One drug's penetration times another drug's potency

> **Prescription settled by report 208.** This report's recommendation -- decide L6 on endoneurial reach rather than CNS penetration -- cannot be executed as stated: no stratum-resolved nitrosourea penetration exists for the endoneurium, and PMID 8627316's blood-nerve 21.1-fold sits INSIDE the blood-brain 17.6-23.6-fold regional range, so the swap licenses neither a harder nor an easier requirement. Report 208 performs what can be performed: an arm-agnostic `binding_stratum_served` conjunct, unmet on l6_site_resolution's structured fields.

> **Quantified by report 205, still unfixed.** This report found that `_decide_l6` decides L6 on a
> CNS sweep while reports 120, 126 and 133 put the binding sub-compartment in peripheral nerve.
> Report 205 shows what that cost: in the CNS compartment the requirement is already met by an arm
> in the program's own table (the tandem CD19/CD20 effector, 0.1410/day against a margin-guarded
> bar of 0.0990/day, MOMP-independent, from a figure recorded as a pessimistic floor), so the
> quantity this route's sweep varies is **non-binding** — the nitrosourea's penetration can be set
> to zero and the compartment still clears. Ninety-five reports refined a quantity that cannot
> change the CNS verdict. The predicate is **not** changed by report 205; the fix belongs with a
> deliberate restatement of L6's conjuncts about endoneurial reach. **L6 remains PARTIAL.**

> **WIRED (report 200).** The arm match is now live: `_phi_closes` compares the nitrosourea's penetration against its own 0.150/day, a requirement of 0.600. The remaining finding of this report -- that L6's status is decided on a CNS sweep while the binding sub-compartment is peripheral nerve -- is NOT fixed. See `reports/200_two_corrections_close_the_barrier_conjunct_and_the_guard_decides_it.md`.

**Status:** computationally_predicted (CP-156). **Route L6 remains PARTIAL. The
programme verdict remains NOT DURABLE.** Nothing here is wired.

## The question this answers

Report 178 found that L6's deciding bracket applies the wrong estimator and that
correcting it takes the barrier sweep to ROBUSTLY_CLOSED. Report 179 found that
L6's status is a function of that sweep alone, so the correction — wired as the
code stands — would close the route and flip the programme verdict to DURABLE.

That left one question outstanding: **is the predicate that would do the closing a
coherent quantity?** It is not.

## The composition defect

`_phi_closes` tests `phi >= required_penetration(BACKBONE_KILL_SWEEP[1])`, i.e.
`phi >= bar / 0.270`.

- **`phi` is the nitrosourea's** CNS penetration. Its bracket is derived from
  ACNU's CSF half-life (PMID 9754986), and ACNU *is* nimustine.
- **`BACKBONE_KILL_SWEEP[1] = 0.270/day` is verdinexor alone** — the best single
  agent in `program_simulation.ARM_TABLE`, as that constant's own docstring has
  said since report 108. Verdinexor is an oral XPO1 inhibitor carrying
  `cns_access = 0.05`.
- The same table prices the **nitrosourea at 0.150/day**.

So the predicate attenuates drug B's systemic potency by drug A's barrier
penetration and compares the product to the bar. **That product is not a rate
achieved by any agent in the programme.**

This is not a reading imposed from outside. `l6_schedule_closure` performs the
same computation with the matched pair — the nitrosourea's penetration against the
nitrosourea's own 0.150/day — and observes that "0.600 × 0.150 lands on the growth
bar to the digit". A sibling module already does it correctly; only the deciding
predicate does not. What report 108 noticed was that `BACKBONE_KILL_SWEEP` is one
agent rather than the programme. What it did not notice is that L6's predicate
pairs that agent's *rate* with a different agent's *penetration*.

## What the matched pair does to report 178's correction

Required penetration is `bar / k_sys`, so naming the right drug raises the
threshold from 0.3333 to 0.600 — and report 178's corrected φ low end of 0.613447
lands just above it.

| pairing | k_sys | required φ | corrected φ | verdict |
|---|---|---|---|---|
| φ(nitrosourea) × verdinexor's rate — **as wired** | 0.270 | 0.3333 | 0.613447 | clears by **84.0%** |
| φ(nitrosourea) × the nitrosourea's own rate | 0.150 | 0.6000 | 0.613447 | clears by **2.2%** |
| the matched pair, against the guarded bar | 0.150 | 0.6600 | 0.613447 | **fails by 7.1%** |

And against the duration criterion `l6_sphase_ceiling.required_compartment_rate`
imposes — the compartment must empty inside the systemic programme's own window —
the required penetration is **1.280 at the floor of the seeding sweep and 1.421 at
its top**. Both exceed 1.0, so no penetration whatever suffices for this arm.

**The more coherent the predicate, the further L6 sits from closure.**

Report 178's two findings run in opposite directions and very nearly cancel. The
estimator correction multiplies the available φ by 2.74×; naming the right drug
multiplies the requirement by 1.80×. What survives is a 2.2% margin on the bare bar
and a 7.1% shortfall against the guard — the same shape report 157 found at its
surviving corner: over the bare bar, under the guard. Two unrelated lines of
analysis landing in the same place is worth recording, and it is recorded here as a
coincidence of shape, not as mutual confirmation.

**So report 178's correction closes L6 only under the mispaired predicate.** That
is the answer to the question report 179 deferred, and it is the opposite of what
report 178's consequence table suggested in isolation.

## What the arm table's own access figure cannot do

`ARM_TABLE` carries the nitrosourea at `cns_access = 0.60`, which sits strikingly
close to report 178's corrected 0.613447. It is tempting to read that as
independent corroboration. **It is not available as corroboration.** The source
annotates it as "within report 042's derived phi bracket 0.194–0.994": it is a
midpoint pick inside a five-fold bracket, not a measurement, and
`l6_schedule_closure` identified it as such first. A value chosen inside a bracket
cannot corroborate another value in that same bracket — it measures the choice of
bracket. Report 150's rule, and it is being applied here against the conclusion it
would have been convenient to draw.

## On the two dogs

L6's `mechanism` field names two dogs with censored survival (PMID 37756055). The
abstract reads "(>2583 days and 1218 days)", where the `>` attaches only to the
first figure, so the label needed checking against the full text. **It holds, for a
reason the abstract does not give.**

- **Case 1** "lived for more than 7 years (2583 days) after the initial
  presentation without any neurological symptoms" — censored, no CNS relapse.
- **Case 2** died on day 1218 of **bladder transitional cell carcinoma followed by
  end-stage renal disease**, with "no relapse of neurological deficits until the
  1107th day". That is a **competing-risk** death, so Case 2 is censored for the
  disease-specific endpoint.

Two dogs, **zero CNS-lymphoma events, 3801 dog-days**.

The same text shows the regimen is a **finite, toxicity-limited course**: four
infusions, dose-reduced at every step for grade 2–3 myelosuppression (Case 1:
50/45/40/35 mg/m²; Case 2: 35/35/32/30), after which **no chemotherapy at all** for
the remaining ~2430 and ~1100 days. Case 1's opening dose was exactly **2.0×** the
phase-I dose their reference 26 established, and the authors call it "apparently
high in dogs", recommending 25–30 mg/m².

That matters for interpretation. The model prices a **continuous rate**; the
evidence regimen is **four pulses followed by years of nothing**. A finite course
that does not relapse is an *eradication* statement, not a *rate* statement, and
the two are not the same quantity. Pricing the finite course is **not attempted
here** — it is named as the right question and left open.

## Limitations

`what_the_composition_does_not_establish()` returns five items. The two that matter
most: the nitrosourea's 0.150/day is itself "alkylator class pricing", not a canine
measurement, so a different rate moves the threshold again; and the other routes
are not audited for the same composition defect, though `BACKBONE_KILL_SWEEP`
decides several of them.

Nothing is rewired — not the predicate, not report 178's estimator correction, not
the status.

## Sources

According to PubMed:

- Mizutani Y, Inoue Y, Goda Y, Mizutani S, Asanuma T, Miura N, Hidaka Y, Sato R,
  Satoh H. *Successful Treatment of Central Nervous System Lymphoma with
  Combination Therapy of Nimustine and Prednisolone in Two Dogs.* Vet Sci. 2023 Aug
  22;10(9):533. PMID 37756055.
  DOI: [10.3390/vetsci10090533](https://doi.org/10.3390/vetsci10090533)
- Morikawa N, Mori T, Kawashima H, Fujiki M, Abe T, Kaku T, Konisi Y, Takeyama M,
  Hori S. *Pharmacokinetics of nimustine, methotrexate, and cytosine arabinoside
  during cerebrospinal fluid perfusion chemotherapy in patients with disseminated
  brain tumors.* Eur J Clin Pharmacol. 1998 Jul;54(5):415–20. PMID 9754986.
  DOI: [10.1007/s002280050485](https://doi.org/10.1007/s002280050485)
