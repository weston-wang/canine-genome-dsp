# Report 423 — Sixteen closures rest on a constant that says it means lung, liver and node

**Status:** completed. **Rows reopened: 0. Verdicts changed: 0.** This is an audit of this project's own top-line claim.

## What the constant says about itself

`SANCTUARY_ACCESS_WELL_PERFUSED = 0.85` is documented *at its own definition* as the fraction of a systemic agent's kill that reaches "a well-perfused distant compartment (**lung, liver, regional node**)".

**Four of the six forward candidate arms assign exactly that constant to `cns_access`.**

The brain is not a well-perfused distant compartment in the sense that matters, and this project holds two measured canine figures saying so: **0.021** parenchymal for a systemic small molecule (report 403) and **0.005** leptomeningeal for chlorambucil (report 412). The shipped value is **40×** the first and **170×** the second. That `cns_access` carries two meanings was *already documented in this package* — and the forward arms still use the wrong one.

## The substitution sweep

Replacing only the arms carrying the well-perfused constant, 128 draws, all 22 diseases:

| value | what it is | open routes |
|---|---|---|
| **0.85** | as shipped — the lung/liver/node constant | **6** |
| 0.62 | measured canine CSF:plasma under a 12-h infusion (PMID 1742843) | 7 |
| 0.021 | measured canine parenchymal, systemic | **119** |
| 0.005 | measured canine leptomeningeal, systemic | **119** |

**Sixteen rows that close at 0.85 reopen at 0.021**, each to seven routes.

## Which is not the whole story, and the rest matters

The closures **survive** the one measured canine CNS figure that applies to an agent given by constant-rate infusion against a CSF-reachable target: at 0.62 the count moves from six to seven. So the finding is **not that sixteen rows are wrong.** It is that **sixteen rows' closures are conditional on a route and a compartment the shipped constant never stated** — and the condition is satisfiable for a CSF-reachable target and not for a parenchymal one.

That is report 422's conclusion reached from the opposite direction, and it is the stronger form, because this time **the arithmetic ran against the project.**

## Five rows do not depend on the constant at all

`cns_tumour`, `ctvt`, `leukemia`, `lymphoma` and `pulmonary_carcinoma` close at every value tested, including 0.005 — their closures come from arms carrying their own access values (lymphoma's tandem effector at 1.000, its nitrosourea at 0.600) rather than the substituted constant. **Those five are robust to this defect.** The other sixteen are not, and histiocytic sarcoma is open at every value — a **fourth** independent confirmation that its deficit is potency, not delivery.

## And the templating is still there, one layer down

On the base catalogue, before any forward arm is added, the 22 diseases produce **four distinct open-route signatures**, and **twelve share one byte-identical set** of seven routes in the same order. This project was challenged on exactly this shape when nineteen diseases each reported fifteen mechanisms; reports 294–295 fixed it at the enumeration layer. **It survived at the route-closure layer, and nobody looked until now.**

## What this does not claim

It does not reopen sixteen rows. A verdict change needs a decision about which access figure governs which arm against which lesion — report 422's three-way index of modality, compartment and geometry — and **no row has been re-decided against it.** What this establishes is that the decision was never made, that the shipped default silently makes it the most permissive way, and that the top-line number is conditional in a way the top-line number does not say.

## Limitations

The sweep substitutes one value uniformly for every arm carrying the constant, which is itself the error being reported — a correct treatment prices each arm's access against its own modality and target. The 0.021 and 0.005 figures are systemic-dosing measurements and are the wrong comparator for an intrathecally delivered or infused agent. Route counts come from one seed at 128 draws. Five rows surviving at 0.005 is not evidence their arms are right, only that they do not rest on this constant.

> **Repaired, and the repair does not settle it — report 424.** Pricing each forward arm to its own
> modality leaves the verdict **undetermined for eleven of twenty-two**, because the checkpoint arm's
> index is an interpretive choice with no canine measurement behind it: **25 open routes** if the
> effector is the T cell, **105** if it is the immunoglobulin. The honest output is a bracket —
> **7 closed, 4 open, 11 undetermined**.
