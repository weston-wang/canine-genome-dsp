# Report 065 — L3 substitutes a per-dog prevalence for a signalling-flux fraction

**Status:** correction, and the **unfinished half of report 057**. L3 stays PARTIAL.
**Module:** `canine_onc.escape.l3_flux_fraction_audit`

---

## 1. The correction I owed

Report 057 found the ledger reading PMID 39922874's frequencies — **11/43 = 25.6%** (TP53) and
**25/43 = 58.1%** (TRAF3) of *dogs* — as within-tumour cell fractions. It corrected the TP53 case on
L4. The TRAF3 case belongs to **L3** and was left uncorrected. Here it is — and the error is of a
worse kind.

## 2. Three levels, not two

L4's conflation was dogs for cells. L3 passes `0.581` to `BypassKinetics.primary_frac`, which the
model defines as **the share of baseline total effector flux** — cyclin-D → RB-phosphorylation →
S-phase entry — carried by the inhibitor-sensitive node.

| quantity | what it counts |
|---|---|
| 25/43 = 58.1% | **dogs** carrying a recurrent TRAF3 mutation |
| a cell fraction | **cells** within one tumour |
| `primary_frac` | **signalling flux** through one node in one cell |

Nothing converts between them. The route this parameter governs is a verdinexor/XPO1 axis whose
share of proliferative flux bears no relation to how many dogs carry a TRAF3 mutation. The ledger's
note — *"the 58.1% TRAF3 founder fraction is measured in canine lymphoma"* — is **true of a
prevalence and false of what the parameter is**.

## 3. The clonal correction points the same way it did for L4

TRAF3 loss is a **founder** lesion, so in a carrier dog it is clonal. At the worst swept
compensation gain:

| reading | required bypass suppression | vs the 0.90 achievable |
|---|---|---|
| published 0.581 | 0.9197 | fails |
| clonal (1.0) | **0.9500** | **fails worse** |

Monotherapy floor rises 6.229 → 10.0. As in report 057, **correcting the reading makes the carrier
stratum harder.**

## 4. And no point value for this parameter is conservative

The monotherapy floor is

```
floor = (1 − p) + c·p  =  1 + (c − 1)·p
```

so the **sign of p's effect is the sign of (c − 1)**:

| compensation gain c | effect of a larger primary share |
|---|---|
| 0.1 | **better** |
| 0.5 | better |
| **1.0** | **irrelevant** |
| 2.0 | worse |
| 10.0 | **worse** |

> No single value of p can be defended as erring on the safe side, because **the direction of safety
> depends on the other unknown.** That is a stronger objection than mis-scaling, and it holds
> whatever the true flux fraction turns out to be.

L3's decision sweeps the gain at a **fixed** p — a line through a two-dimensional space, not the
space. Sampled jointly (p uniform on [0,1], c log-uniform over 0.1–10, corners included):
**95.2% of the box closes and the conjunction fails.** Report 058's shape, for report 058's reason.

## 5. Verdict

**L3 stays PARTIAL.** Its status does not move; its foundation does. This module does not claim to
know the true flux fraction — only that **0.581 has no title to be it**, and that the parameter
cannot be given a point value safely.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
