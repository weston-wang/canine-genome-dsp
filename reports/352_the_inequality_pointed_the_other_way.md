# Report 352 — Report 351 read its own bound backwards

Report 351 anchored five diseases, capped arms at `L·ln(10)/T`, and concluded that **every closure
verdict rests on forward mechanisms delivering four to six times what any measured canine therapy
has achieved.** The arithmetic was right. The direction was not, and the correction runs the other
way.

## What the quantity actually is

`L·ln(10)/T` bounds the **net** rate at which a cohort traversed the burden span: at most that
fast, because at most `L` logs were crossed in `T` days.

Report 348 used it correctly, on cohorts whose therapy was *explicitly ineffective* — prednisone
alone, splenectomy alone, lomustine with "no discernible clinical benefit." There the delivered
kill is near zero, so the net rate **is** the growth bar.

On a cohort that received an **active** therapy and still progressed, the net rate is growth minus
delivered kill, and it is positive:

```
net = g − K > 0   and   net ≤ L·ln(10)/T
⟹  K ≥ g − L·ln(10)/T
```

That is a **floor under** the delivered kill, not a ceiling over it. Report 351 capped arms at a
progression rate and described the result as holding them to a measured therapeutic rate. Those are
different quantities, and the inequality runs the other way.

## What the floors are

| disease | PMID | window | bar | delivered kill ≥ |
|---|---|---|---|---|
| leukemia | 36153810 | 344 d remission | 0.12 | **0.11** |
| hemangiosarcoma | 29210452 | 172 d MST | 0.09 | 0.06 |
| melanoma | 32323424 | 260 d PFS | 0.05 | 0.03 |
| lymphoma | 32064697 | 63 d PFS | 0.09 | 0.02 |
| osteosarcoma, agasaca, insulinoma, multiple_myeloma | — | — | — | 0.01 |

The forward arms are priced 0.08–0.13/day. **Five of the six sit at or below 0.11**, and the
fastest is **1.18×** that floor — not four to six times it. The forward rates are within the range
a measured canine protocol already implies.

The caveat, stated rather than buried: the 0.11 floor comes from a **responders-only** subgroup,
seven of eleven dogs, and is the most optimistic anchor in the set. On the next-highest floor —
hemangiosarcoma's 0.06 — the forward arms run **1.3–2.2×** above measurement. Either reading leaves
report 351's "four to six times" wrong.

## What survives from report 351, and what does not

**Survives:** the forward layer is load-bearing. The cap test's row values are real, and report 348
reached the same conclusion independently — four of six forward arms close routes no other arm
closes. Nothing here promotes an open route or retracts that.

**Does not survive:** the claim that closure rests on rates four to six times beyond any canine
measurement. It rested on reading a progression rate as a therapeutic ceiling.

## Two more diseases anchored

- **leukemia**, PMID 36153810 (Matsuyama 2023, Vet Comp Oncol): 11 dogs with myeloid neoplasia on
  doxorubicin and cytarabine, median remission duration **344 d** in the seven responders. Small
  and responder-selected, which is why the caveat above attaches to it.
- **gastric_intestinal_carcinoma**, PMID 31140634 (Abrams 2019, Vet Surg): a Veterinary Society of
  Surgical Oncology multi-institutional series of **40 dogs**, median progression-free interval
  **54 d**.

Thirteen of twenty-two diseases are now anchored.

## A fourth bar contradicted

Gastric carcinoma's bar is 0.03/day. A 54-day median PFI implies a net rate of up to **0.08**, and
gastrectomy is not a no-benefit therapy, so the true growth bar is at least that — report 348's
histiocytic sarcoma finding in a fourth disease. The verdict does not move: gastric carcinoma opens
the same seven routes on its own program and closes with the forward layer at every bar tested from
0.03 to 0.10. The bar's **basis** was wrong, not its verdict.

## Limitations

Nine of twenty-two diseases remain unanchored. The floors inherit `l5_burden_scale`'s lethal-burden
span, a cross-disease transfer, so they are order-of-magnitude statements. A floor derived from a
median says what the median cohort's therapy delivered, not what any individual dog received. The
leukemia floor is responders-only and should be read as the optimistic end.

> **Tempered at report 353.** The correction of report 351 above stands on the inequality's
> DIRECTION. Its consequence is over-read: since `net > 0` on any cohort that progressed, the floor
> `K ≥ g − net` is strictly below the growth bar, so no progression window can imply a delivered
> rate above its own disease's bar. Five of six forward arms sitting below a g-capped floor is close
> to an identity, not evidence of achievability. Progression windows cannot decide the question
> either way. See `reports/353_a_window_cannot_exceed_its_own_bar.md`.
