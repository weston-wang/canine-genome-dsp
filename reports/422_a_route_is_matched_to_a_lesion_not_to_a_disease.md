# Report 422 — A route is matched to a lesion, not to a disease

**Status:** completed. **Routes closed: 0. Verdicts changed: 0.** All four rows stay open.

The one route with positive canine evidence serves **exactly one** of the three delivery-limited rows, and the match is decided by **where the lesions are** — not by how much kill the agent carries.

## The route lands in a compartment, and the compartments are measured separately

This project holds two measured canine-relevant access figures, four-fold apart:

| compartment | access | source |
|---|---|---|
| parenchymal, small molecule, systemic | **0.021** | ported, report 403 |
| leptomeningeal, chlorambucil, systemic | **0.005** | 0.1 ng/mL in CSF against 20.0 in serum, report 412 |

Report 420's intrathecal dose **inverts the direction.** A drug injected into the cisterna magna *starts* in CSF, so its leptomeningeal access is essentially complete and its parenchymal access is whatever diffusion from a fluid surface into solid tissue gives — which falls away over millimetres, not centimetres.

## So the question is what the lesions are

| row | canine lesion geometry | verdict |
|---|---|---|
| **lymphoma** | meningeal and spinal cord infiltration — a sheet on the fluid surface | **route matched** |
| hemangiosarcoma | metastatic masses in parenchyma (Snyder series, 51/177) | route mismatched |
| melanoma | metastatic masses in parenchyma (necropsy series) | route mismatched |

A cisternal dose cannot deliver to a parenchymal mass what it delivers to a meningeal sheet. **That is anatomy**, and it depends on no assumption this project makes about potency, growth bars or quiescence.

## What this corrects in report 418

**Access is not one number per disease.** Report 418 computed a single critical access per open row against a single access per modality. The real quantity is indexed by three things — **modality, compartment, and lesion geometry** — and collapsing them loses precisely the distinction that separates lymphoma from the other two.

**And report 418's headline agreement is partly an artefact.** That report found the three thresholds agreeing within 14% and read it as evidence the requirement is a property of the compartment rather than of the disease. Half right, half circular: **my engine has one CNS compartment** — a single scalar per arm — where the sibling branch carries three. Thresholds computed against one compartment will agree because they are computed against one compartment. The agreement is weaker evidence than report 418 claimed.

## What it means for each row

**Lymphoma's forward path is genuinely further along**, and now for a stated reason rather than because it happened to be searched first: the route exists, has been performed in a dog, produced a response in 24 hours, and lands in the compartment its lesions occupy. What it lacks is **the second dose**.

**Hemangiosarcoma and melanoma need a route that reaches parenchyma**, which intrathecal administration does not. The candidates are convection-enhanced delivery, BBB opening by focused ultrasound, and a cell product that traffics into tissue — and **none of the three has canine delivered-kill evidence** in this project's holdings. Report 419 looked for the cell one and found the opposite. So those rows are open for a reason one step more specific than "delivery": **the only delivered route anyone has shown in a dog is the wrong one for their lesions.**

## Seventh correction, fourth against closure

Three toward, **four against**. The ratio has tipped against, and all four against came from testing this project's own claims rather than seeking more support for them.

## Limitations

Lesion geometry is read from series this project already holds, and "metastatic mass in parenchyma" is the ordinary description in those series rather than a measured depth from a fluid surface; a superficial cortical metastasis abutting a sulcus is closer to CSF than this binary allows. The millimetre-scale diffusion claim is standard pharmacology and is **not measured here for any canine agent**. Nothing says a lymphoma dog cannot also carry parenchymal disease, and the one case had spinal cord involvement that may itself be partly parenchymal.

> **Confirmed from the opposite direction by report 423.** Four of the six forward arms assign
> `cns_access` a constant documented as meaning *lung, liver, regional node* — 40× the measured
> canine parenchymal figure. Substituting the parenchymal measurement takes the project from 6 open
> routes to **119**, reopening 16 rows; substituting the **CSF-under-infusion** measurement changes
> almost nothing. The three-way index is not optional.
