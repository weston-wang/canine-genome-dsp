# Report 063 — The canine NK trial's own protocol, and the gap its authors name

**Status:** refinement of report 062 from primary full text. Route stays OPEN.
**Module:** `canine_onc.escape.nk_effector_arm` (`requirement_at_the_trial_protocol`)

---

## 1. I had borrowed the wrong dosing interval

Report 062 priced the NK arm at a **21-day** interval, taken from the CHOP cycle. The full text of
the trial that establishes the arm's obtainability (PMC11029326) says otherwise. According to
PubMed, Razmara et al., *J Immunother Cancer* 12(4), 2024
([DOI](https://doi.org/10.1136/jitc-2023-007963)) infused NK cells **on days 0 and 7** — a
**7-day** interval — with 3 µg/kg rhIL-15 subcutaneously directly after each infusion and again at
20–30 hours, alongside a two-week twice-daily inhaled IL-15 regimen.

Correcting the interval lowers L4's requirement:

| dosing interval | required NK persistence half-life |
|---|---|
| 21 d (report 062, borrowed) | 0.695 d = 16.7 h |
| **7 d (the trial's own)** | **0.232 d = 5.6 h** |

## 2. What the trial actually contains

- **9 dogs** (melanoma n=4, osteosarcoma n=5) in the autologous cohort, **no treatment-related
  serious adverse events**; a separate **5-dog** melanoma cohort received allogeneic NK after
  palliative radiotherapy.
- **One partial response and one stable disease** by RECIST; cohort median survival **145 days**,
  longest survivor **445 days**.
- **No persistence half-life is reported.**

The clinical activity is recorded and **not used**: it is 9 dogs, no control arm, in melanoma and
osteosarcoma rather than lymphoma. Inverting it to a rate would need an untreated baseline and
would transfer a rate across diseases.

The IL-15 redosing at 20–30 hours is consistent with cells being expected present then — but that
is the trial's **design intent, not a measurement**, and is labelled as such in code.

## 3. The gap is documented by the trial that would have measured it

> The authors state that "given these ongoing knowledge gaps regarding canine NK immunobiology,
> additional in-depth characterization is needed to identify factors that impact in vivo efficacy
> and **persistence**, especially in the context of clinical trials."

That matters for how this OPEN verdict reads. It is not my inference that canine NK persistence is
unmeasured — it is the stated position of the group running the first-in-dog trials.

## 4. Verdict

**L4 stays OPEN.** The requirement is now **a canine NK persistence half-life of ≥ 5.6 hours under
the trial's own 7-day schedule** — a low bar, in an arm already shown administrable to dogs without
serious adverse events, and unmet only because it is unmeasured by the authors' own account.

This is the strongest form the verdict can take: a single quantity, priced at the real protocol,
with the gap attested by the primary literature rather than asserted here.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
