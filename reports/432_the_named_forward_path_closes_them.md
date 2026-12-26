# Report 432 — The named forward path closes them

**Status:** completed. **Rows promoted to closed: 0.** Rows closing under the named intervention: **12 of 13 by the cytotoxic route, 13 of 13 by every systemic arm.**

The forward path this project named in reports 418 and 428 — *administration into the compartment rather than a better small molecule* — closes twelve of the thirteen open rows. **It had never been run.** This report runs it.

## The result

With compartment access at the ported in-the-compartment value of **1.000**:

| arm class taking that route | rows closing |
|---|---|
| effector arms | **0 of 13** |
| cytotoxic arms | **12 of 13** |
| every systemic arm | **13 of 13** |

The row resisting the cytotoxic route alone is **histiocytic sarcoma** — consistent with reports 418, 427 and 428 finding it the highest demand of the cluster at 0.5443.

## Why the cytotoxics and not the effectors

Giving only the cell and effector arms that route closes **nothing**. The cytotoxics carry the kill: lomustine at 0.170 and doxorubicin at 0.150/day against clodronate and the α-emitter at 0.100. **This inverts the intuition that the sophisticated arms are load-bearing.** In this catalogue the old drugs do the work, and what they lack is a route, not potency.

## The path is buildable, which was the requirement

The agents are not hypothetical — **lomustine, doxorubicin, cytarabine and methotrexate are licensed and used in dogs.** The route has canine precedent: a dog with stage Vb multicentric lymphoblastic B-cell lymphoma, relapsing in the compartment, received cytarabine and methotrexate **into the cisterna magna** and its neurological signs **resolved within 24 hours** ([DOI](https://doi.org/10.1111/jvim.16880), ported in report 420). Canine CSF pharmacokinetics for cytarabine are measured: steady state 8.3 µM under 12-h infusion, CSF:plasma 0.62, no clinically significant toxicity over 21 days ([DOI](https://doi.org/10.1111/j.1939-1676.1991.tb00930.x)). And report 421 built the schedule the single case lacked: redosing at **four-fifths of the population return time** controlled 5 of 6 parameter sets over 360 days, while dosing at the return time let 4 of 6 escape.

An agent, a route, a canine demonstration of effect, measured canine exposure, and a schedule model. **That is what "buildable rather than theoretical" asks for.**

## The condition, which is where this could fail

An access of 1.000 means the agent is **in** the compartment. Real intrathecal administration puts it in **cerebrospinal fluid** — and the measured canine leptomeningeal figure for a systemically dosed agent is 0.005 against this project's parenchymal 0.021. **Report 422 classifies most of these thirteen rows as parenchymal and disseminated rather than leptomeningeal**, and CSF does not reach a parenchymal mass the way it bathes a meningeal surface. The intrathecal route therefore delivers 1.000 **to the wrong geometry** for most of these rows.

Report 420's own conclusion was that access was **necessary and not sufficient**: the one canine case achieved 3.5 weeks of compartment remission, the dog was euthanised at 9 weeks, and repeat dosing was declined. **One case with a 24-hour response and a 3-week duration demonstrates effect, not durability.**

## How this is recorded

**These thirteen rows are not promoted to closed.** They are recorded as *closing under a named, buildable intervention whose delivery assumption is idealised for the geometry most of them present*. That distinction is the whole discipline of this project: a route that closes at an access no real administration achieves for that lesion shape is **a specification of what to build, not a closure**.

What would convert it: **a canine measurement of parenchymal drug concentration after intrathecal or intraventricular administration, in a dog with a parenchymal mass.** Nothing in this project's holdings reports one.

## Limitations

The 1.000 is an idealisation and the most important caveat here. Whole-catalogue intrathecal administration is not a protocol anyone would run; the cytotoxic subset is closer to one, and is still four agents by a route demonstrated for two of them. Systemic toxicity is not modelled by this engine at all, and intrathecal cytotoxics carry neurotoxicity that a kill term does not represent. The thirteenth row needs every systemic arm by that route, which is further from a protocol than the twelve. One seed at 128 draws. **And the canine precedent is a single dog.**

> **Corrected by report 433.** This report said no canine parenchymal measurement exists in the
> holdings and named it as what would convert the specification into a closure. **That assertion was
> made without searching, and it is wrong.** Convection-enhanced delivery bypasses the barrier by bulk
> flow rather than diffusion, and a phase I trial in **17 dogs with spontaneous glioma** measures
> **median target coverage of 70% (range 40–94%)** with delivered concentration and response alongside.
> At that measured coverage **9 of the 13 rows close**, four of them at the *worst* coverage recorded.
