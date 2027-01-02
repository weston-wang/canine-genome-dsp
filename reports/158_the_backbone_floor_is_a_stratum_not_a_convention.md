# Report 158 — The backbone floor is a stratum, not a convention

**Status:** computationally_predicted — **a negative result.**
**Route:** lymphoma L6. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.** No rate assigned.
**Module:** `canine_onc.escape.l6_backbone_floor_is_a_stratum` (16 exports, 5 tests).

## 1. The hypothesis, and why it was worth testing

Report 157 left exactly one corner of sixteen refusing closure, and named its exit: a backbone kill
of **0.11455/day** would close it, against a sweep floor of 0.09/day. That floor invited suspicion.
`BACKBONE_KILL_SWEEP` is documented as running "the bar to the best **single** agent", and its floor
is *numerically equal to the growth bar* — the degenerate case of an agent that exactly offsets
growth and so does nothing net. The same docstring records that the arm table's seven arms sum to
0.635–1.030/day. A floor chosen to equal the bar looks like a convention, and a gap that exists only
because of a convention is an artifact, not a finding.

**Hypothesis:** report 157's surviving corner is an artifact of a conventional backbone floor.

**Verdict: REFUTED.** By canine data, and the refutation is the report.

## 2. The floor is populated by measurement

According to PubMed, PMID 17338160 ([DOI](https://doi.org/10.1892/0891-6640(2007)21[127:ccwlla]2.0.co;2))
treated 31 dogs with relapsed or refractory multicentric lymphoma with **lomustine** — a nitrosourea,
the same class as this route's arm — plus L-asparaginase and prednisone. Overall response rate was
87%, 27 of 31. **Four dogs of 31 did not respond.**

A dog whose burden does not fall has net kill at most zero, so its gross kill is at most the growth
bar. The 0.090/day floor is therefore not a convention: it is the **measured non-responder stratum**,
sized at **12.90%** of a refractory cohort. Report 120's rule — the least accessible sub-population
sets the requirement — makes that stratum decisive, so report 157's surviving corner is a real
sub-population and the refusal of closure stands on firmer ground than it did.

## 3. The median dog is not in that corner

The same paper reports a **median time to response of 21 days**. Inverting that against the growth
bar (gross = net + bar, the programme's convention) gives:

| reading of "response" | net kill | gross kill | clears 0.11455/day |
|---|---|---|---|
| 50% reduction in burden (volume) | 0.03301/day | **0.12301/day** | ✓ |
| RECIST-style 30% reduction in diameter | 0.05095/day | **0.14095/day** | ✓ |
| 50% reduction in diameter | 0.09902/day | **0.18902/day** | ✓ |

The abstract does not state which criterion it used, so all three are carried and the conclusion is
required to hold under each. It does. A responder may take up to **28.2 days** on the most
conservative reading — 43.6 and 84.7 on the others — before the corner reopens.

`sweep_time_to_response()` returns **PARAMETER_SENSITIVE at 0.4701** over a bracket of 7–120 days.
That bracket is set by the protocol, not by the verdict: the floor is about one dosing interval
(lomustine at three-week intervals), and the ceiling sits just past the same paper's 63-day median
time to progression, because a "response" arriving after the median dog has progressed is not a
response to this protocol. The critical time falls strictly inside it, and the module raises if it
ever does not — so the sweep cannot go vacuous.

## 4. What this does and does not change

`decide_backbone_floor()` returns `hypothesis_verdict: "REFUTED"`, `rate_assigned: None`,
`route_moved: False`, `route_verdict: "PARTIAL"`, `programme_verdict: "NOT DURABLE"`,
`surviving_corners: 1`.

Nothing in the verdict changes and something in its standing does. Report 157 refused closure because
one corner of a swept box failed the margin — which a reader could fairly have read as an artifact of
how the box was drawn. This report shows that corner is a measured non-responder stratum of four dogs
in thirty-one. **No simulation makes those four dogs respond.**

The picture is now sharper in both directions at once. For a dog whose backbone works at the median
rate, L6's combined arm closes at every corner of the measured box. For the 12.9% whose backbone does
nothing, it does not close at the pessimistic permeability and phagocytic corner. The programme grades
on the latter, so **L6 stays PARTIAL**.

## 5. What this does not show

`what_the_backbone_inversion_does_not_show()` lists five limits. The load-bearing one: **the
median-dog figure does not raise the floor.** PMID 17338160's protocol is three agents, while
`BACKBONE_KILL_SWEEP` prices the best *single* agent at its top; the inversion therefore bounds a
combination, and it is used here only to show the surviving corner is not the typical dog — never to
move the floor. Also: non-response means a rate *at most* the bar, not exactly it, so the true floor
for those four dogs may be lower, which would **widen** the corner rather than narrow it. The 12.9%
is a refractory-population figure, which is the harder population and also the one a sanctuary route
concerns. And a response scored in peripheral lymph nodes bounds the *systemic* rate, which is what
the sweep prices; the compartment rate is that multiplied by a penetration fraction, and nothing here
measures penetration.

## 6. Falsification

- A first-line canine cohort with a measured 100% response rate would empty the non-responder stratum
  and remove the corner; the 12.9% is the figure to beat.
- A measured single-agent nitrosourea kill rate above 0.11455/day in non-responding dogs would
  contradict the inference that non-response implies a rate at or below the bar.
- A stated response criterion stricter than a 50% diameter reduction would raise all three
  median-dog figures and leave the conclusion unchanged; one weaker than a 50% volume reduction
  would lower them and could reopen the corner for the median dog as well.
