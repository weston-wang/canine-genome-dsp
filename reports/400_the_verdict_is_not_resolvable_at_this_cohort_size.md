# Report 400 — the deciding margin is 122× smaller than the error on the quantity that sets it

Report 399 established that only one anchor is admissible as a growth estimate for histiocytic sarcoma —
Elliott 2018 (**PMID 30478839**), n=10, median survival 24 days, the one cohort whose authors state that no
patient derived discernible clinical benefit from chemotherapy — and that on it `g = 4.5/24 = 0.1875` exceeds
report 398's verdict threshold of [0.18668, 0.18680], leaving the row OPEN. **It recorded the cohort's
sampling error as a limitation and explicitly declined to quantify it.** This report discharges that debt, and
the answer explains the eight reports before it.

## The margin against the error

| quantity | value |
|---|---|
| point estimate (4.5 / 24) | 0.1875 |
| verdict threshold (upper edge) | 0.18680 |
| **deciding margin** | **0.00070 /day** |
| **standard error of the bar at n=10** | **0.0855 /day** |

**The margin that decides OPEN versus CLOSED is about 122 times smaller than the standard error on the
quantity that sets it.**

A parametric bootstrap puts the bar's 95% sampling interval at **[0.089, 0.480]** (exponential),
**[0.114, 0.354]** (Weibull k=1.5) and **[0.104, 0.335]** (lognormal σ=0.8). **The threshold lies inside all
three**, so the conclusion is not an artefact of the survival shape assumed.

## What would settle it

Requiring the 95% interval to clear the threshold gives a cohort of about **573,678 dogs** — and that is the
size needed *merely to establish that 0.1875 sits above 0.18680, given that it truly does.*

Canine histiocytic sarcoma is uncommon. The largest series this package has inventoried is **59 dogs** (PMID
17338159), and report 376 established that the conventional literature contains **no cohort that could replace
the bar at all**, because every other series reports responses to lomustine and therefore yields a *floor*
rather than an estimate. **Half a million dogs with ineffectively-treated CD18+ disease is not a study anyone
will run. It probably exceeds the total number of cases ever diagnosed.**

## What this means for the verdict

**The available evidence does not determine which side of the threshold the bar falls on.** That is a statement
about **evidence sufficiency, not a probability of durability**, and it is deliberately **not reported as
odds**: this package forbids answering a durability question with a number between zero and one, and the
interval here is on an **input parameter**, not on an outcome.

The row is reported **OPEN**, and that remains correct — **not** because the simulation resolved it against the
therapy, but because **OPEN is the conservative default when the evidence is insufficient to close a route.**
AGENTS.md requires exactly this: report OPEN routes faithfully and never promote an open route to closed. **A
route whose deciding margin sits two orders of magnitude inside the noise has not been shown closed**, and
saying so is the honest verdict rather than a failure to reach one.

## Why reports 392–399 each ended the same way

Each went looking for the biological or evidential fact that would settle this row, and each found another
reason it could not be settled: the killing is mostly unbuilt (392), the headline is forward-tier (393), the
tiers do not differ in vulnerability (394), the compartment field carries two meanings (395), the dependency
is invisible one-at-a-time (396), the span rests on agents that do not exist (397), the bar sweep never ran
(398), and the alternative anchor is a floor (399).

**The reason is arithmetic. No amount of reading, re-pricing or re-enumeration moves a verdict whose margin is
below the resolution of its own input.**

## Limitations

The standard error is **asymptotic** and understates the true spread at n=10 — the bootstrap is the better
guide there, and both appear above. The bootstrap assumes a parametric survival model; three shapes were tried
and agreed, but all three are smooth unimodal families and none is fitted to the actual Elliott data, which is
not published per-animal. The required-cohort figure inverts the same asymptotic formula and is therefore an
order-of-magnitude statement, not a power calculation. **It also assumes the point estimate is correct**; if the
true growth rate is lower, no cohort size closes the row because the premise fails instead. **No route was
closed, no bar was changed, and no constant was touched.**

> **Extended to all 22 at report 401.** The sampling-error question this report raised for histiocytic sarcoma
> was put to every other row: the 21 closures carry a MEDIAN HEADROOM OF 4.16x their assigned bar and a MINIMUM
> OF 1.92x, so each survives its bar being doubled -- the right order against the tens-of-per-cent error found
> here. But SEVEN diseases share a critical bar of ~0.1247 despite all 22 arm sets being distinct, and FIFTEEN
> of the 21 closures exist only because of the shared forward layer. BAR ERROR IS INDEPENDENT; ARM-PRICING
> ERROR IS PERFECTLY SHARED.
