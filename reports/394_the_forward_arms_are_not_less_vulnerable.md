# Report 394 — the forward arms are not under-vulnerable; the licensed tier carries the larger exposure

Report 393 flagged — **without resolving it** — that twelve diseases share an identical licensed-tier
open-route signature and the forward layer closes fifteen of them uniformly, which is the pattern report 333
caught when an unvulnerable GPX4 arm closed all 119 routes across 16 diseases. **This report runs that audit
and largely refutes its own suspicion.**

## Measuring declared vulnerability

| tier | arms | declared defeats | per arm | declaring none |
|---|---|---|---|---|
| forward | 6 | 3 | **0.50** | 3 (**50%**) |
| licensed | 63 | 36 | **0.57** | 29 (**46%**) |

**The two measures disagree in direction.** By defeats per arm the forward tier is marginally lower (0.50 vs
0.57 — a gap of 0.07 on a 0–3 scale); by the share of arms declaring *no* defeat at all the forward tier is
**worse** (50% vs 46%). **A difference that reverses between two measures of the same thing is not a
difference.** The forward arms are not modelled as invulnerable, and **report 393's suspicion does not hold
as a relative claim — it is withdrawn in that form.**

## What the forward layer's advantage actually is

| axis | forward | licensed |
|---|---|---|
| mean `cns_access` | **0.72** | **0.52** |
| mean `quiescent_retention` | 0.57 | 0.51 |
| mean `adherent_retention` | 0.78 | 0.76 |

Adhesion is identical and quiescence nearly so. **The forward layer closes routes because its arms reach the
sanctuary compartment, not because they are exempt from resistance.** That is a **specific, auditable
modelling choice** rather than a blanket exemption — which also matches report 389, where the one surviving
state was cleared by *any* arm with compartment access and by *no* arm without it, at any potency.

So the right question is **not** "are these arms too invulnerable" but **"is a `cns_access` of 0.72 defensible
for an unbuilt agent."** **This report does not answer that;** it names it correctly for the first time.

## The exposure is larger in the tier this programme calls deliverable

**Twenty-nine of sixty-three licensed arms — 46% — declare no trait-defeat at all**, against three of six
forward arms. In absolute count the under-specification concern is **ten times larger in the licensed tier**,
and the licensed tier is the one report 393 just promoted as the honest headline.

**So the corrected "6 of 22" is itself optimistic:** it rests on arms nearly half of which have no declared
way to fail. **A defect hunted in the forward layer was found, larger, in the layer used to correct it.**

## Limitations

The audit counts **declared** vulnerability, which is a property of the model's specification and not of the
drugs; an arm with no flag may be genuinely robust or merely unexamined, and **this census cannot tell those
apart** — that is precisely why it is reported as an exposure rather than a defect count. Graded retentions
are compared as **unweighted means across arms**, ignoring that arms differ in kill rate and in how often they
appear across diseases. **No arm's flags were edited:** an audit that changed what it audits would answer a
different question, and report 389 established that one such flag is load-bearing for an entire row.
Remediation is left to a report that can price each arm's resistance against real evidence. **No route was
closed.**

> **Explained at report 395.** The cns_access gap reported here (0.72 forward vs 0.52 licensed) is NOT a
> modelling judgement about unbuilt agents: it is simply how often each tier drew SANCTUARY_ACCESS_WELL_PERFUSED
> (0.85), a constant whose own docstring describes LUNG, LIVER AND NODE rather than the CNS. 39 of 69 arms sit
> in that band, 35 of them LICENSED. Fourteen of the 21 forward-tier closures do not survive a CSF-band value.
