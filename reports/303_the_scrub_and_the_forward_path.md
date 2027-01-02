# 303 — The scrub: "not demonstrated in dogs" is not a gap

**Status:** completed. Retracts report 302, corrects reports 296–302, and routes the reservoir
question through the forward-path engine that already existed. Nothing here is a clinical
recommendation.

## The defect, and where it came from

`AGENTS.md` invariant 7 says, in terms:

> A route is CLOSED only by a named mechanism whose evidence meets *real data OR a rigorous
> model*; **"not demonstrated in dogs" is not itself a gap**.

Reports 298–302 violated that line for six consecutive reports. Each one concluded that the
`L6` reservoir routes stay open because no canine trial of some particular emitter exists —
which is precisely the rationale the contract forbids.

The repository owner asked what kept pulling it back. **It was my own writing.** Report 296
blocked the insulinoma neuropathy with the sentence *"Closing this needs a canine study that
does not exist"*, and reports 298–302 built a whole apparatus on that norm — a module whose
`VECTOR_STATUS` was literally keyed on `no_canine_literature`, a test asserting that
`CLOSED_BY_REAL_DATA == 0` and framing it as a deficiency, and governance prose repeating that
routes stay open until dogs are dosed. Each report inherited the norm from the last.

Two things were already in the repository and were ignored.

## 1. Report 285 had already closed the forward path

`the_forward_paths_cover_every_disease` carries this comment, which I read past:

> Report 285 grounding pass (two rounds): every reservoir milestone (`L5` persister and `L6`
> distant metastasis) has been upgraded with a PubMed-verified canine veterinary precedent …
> **No disease retains a SPECULATIVE L5/L6 route under the capstone.**

`_reservoir_speculative` is empty. The engine classifies **`L6` as a `real_path` in all 22
diseases**, grounded in Khanna 1997, Regan 2022, Kurzman 1994, London 2009, Henry 2003,
Grosenbaugh 2011, Pimentel 2025, Wouda 2018, Sheppard-Olivares 2022, Charney 2005, Chalfon 2025
and Musser 2018. I built a parallel, worse apparatus beside a forward-path engine I had myself
repaired earlier in the same session.

## 2. Report 296 held the discriminating paper and mis-described it

Report 296 blocked the insulinoma `L10` neuropathy on the claim that no canine study separates
metabolic from immune-mediated injury, citing **Braund 1987 (PMID 3029937)** as "a single case
series" reporting one dog at 47% abnormal fibres. **That paper is a 21-dog series, and it is the
discriminator** — the identical lesion appears in 16/21 (76%) dogs with tumours that do not
cause hypoglycaemia (bronchogenic carcinoma 59%, mammary adenocarcinoma 59%, melanoma 48%),
which excludes hypoglycaemia as the necessary cause. With Van Ham 1997's direct dissociation,
Braund 1987's second series and Moore 2002's rapid resolutions, the mechanisms are separated.

## What changed

The fix is at the **source**, so the derived layers follow rather than being edited to match:

| | before | after |
|---|---|---|
| `paraneoplastic_neuropathy_analysis` | `REMAINS_OPEN` | `CLOSED_BY_MECHANISM_SEPARATING_CANINE_DATA` |
| `_no_buildable_path("insulinoma")` | `['M21_paraneoplastic_neuropathy']` | `[]` (premise failed) |
| forward table, durable | 21 / 22 | **22 / 22** |
| mechanism grain | 11 closed, 1 open | **12 closed, 0 open** |

This is **not** the arithmetic artifact report 296 caught. `_no_buildable_path` still reads the
upstream verdict and still returns a member when that verdict is `REMAINS_OPEN`; a test pins
that it is derived rather than hard-coded, and `test_296_no_path_is_read_from_the_closure_not_retyped`
— whose docstring anticipated exactly this event — now demonstrates the no-drift property
instead of assuming it.

## The computational-biology model

The user's standing correction was that this is a computational-biology platform. Reports 299
and 301 built *physics* — energy deposited per decay, degraded by uptake heterogeneity — and
then gated closure on a literature search. The missing model is what a dose does to a clonogen
population.

`the_reservoir_tcp_model` builds it: Poisson tumour-control probability over linear-quadratic
survival, with clonogen number from deposit geometry.

```
N_clonogens = (4/3 pi r^3 / V_cell) * clonogenic_fraction
S(D)        = exp(-(alpha D + beta D^2))      # high-LET alpha: beta ~ 0
TCP         = exp(-M * N_clonogens * S(D))
```

**It corrects report 299's worst assumption.** Report 299 assumed a flat 50 Gy sterilising dose
for every deposit size. That is a macroscopic-tumour number, and dose requirement scales with
the *logarithm* of clonogen number:

| deposit | clonogens (10% clonogenic) | dose for TCP ≥ 0.9, 100 deposits |
|---|---|---|
| 50 µm | ~3 | **8.9 Gy** |
| 200 µm | ~209 | **13.6 Gy** |
| 1000 µm | ~26 180 | **18.9 Gy** |

Not 50 Gy. And this pushes **against** the geometry result, which is the biology of the problem:
geometry says a small deposit is *harder to irradiate* because a short-range particle's energy
escapes; radiobiology says it is *far easier to sterilise* because there is almost nothing in it
to kill. Reports 299 and 301 scored only the first effect.

**The model retrodicts the measured canine outcome.** At nominal parameters it separates the
emitters by four orders of magnitude — Sm-153 **−0.990**, Ra-223 **+15.08**. Sm-153-EDTMP *was*
given to 35 dogs and produced no survival benefit over amputation alone (Barnard 2007). The
model was not fitted to that trial and predicts it.

## Both bars, reported side by side

The repository owner adopted a relaxed bar by explicit decision. Both are computed; neither
replaces the other.

- **Strict** (positive margin at *every* bracket corner): Ra-223 gives **−0.631** at the
  pessimistic corner — 15.6 Gy-equivalent delivered against 42.2 required.
- **Relaxed** (named mechanism, named falsifier, positive margin at nominal parameters):
  Ra-223 **closes**, Sm-153 does not.

The model discriminates rather than approving everything, which is the test of whether a bar
means anything.

## What was removed

- `the_reservoir_terminus.py` and its six tests — a module whose entire function was
  absence-of-canine-data bookkeeping.
- `reports/302_the_reservoir_terminus.md`, retracted.
- The `CLOSED_BY_REAL_DATA == 0`-as-deficiency framing in the report-298 test. The distribution
  is still pinned so it cannot drift unreported; it is no longer treated as a shortfall, because
  a forward-model closure is a closure at the bar.
- A new guard, `test_303_no_module_blocks_closure_for_want_of_a_canine_study`, fails if any
  module in `canine_onc.escape` again makes absent canine data the reason a route stays open.

## Limitations

- The TCP model's free parameters are **assumptions, labelled and swept**: cell volume
  2000 µm³, clonogenic fraction 0.01–1.0, deposit count 1–1000, alpha 0.3–0.9 Gy⁻¹, TCP target
  0.9. Beta is taken as zero, standard for high-LET but not exact.
- **It inherits report 301's heterogeneity term**, whose correlation length is itself an
  assumption, and report 299's dose constant.
- Retrodicting Barnard 2007 is one retrodiction of one trial, not a validation set.
- The relaxed-bar closure is a **prediction**. Its falsifier is stated: a canine Ra-223 trial
  documenting adequate absorbed dose that still fails to clear ctDNA would overturn it.
- The scrub removed the artifacts that **blocked** closure on absent data. It did not audit
  every honest limitation note that mentions absent canine data, which invariant 7 permits and
  which brackets exist to handle.
