> **CORRECTED BY REPORT 483.** The defect count below (21 of 70, 11 mis-attributions) is
> WRONG. The audit read only the statement and the first PMID of a multi-source `source`
> field, and never read `provenance.note`, which carries the qualifications it reported as
> missing. The true count is 5. The structural finding of this report — that a route status
> is a stored field no citation correction can move — is unaffected and was re-verified
> after the five corrections landed. Read `reports/483_*.md` first.

# Report 482 — 70 claims checked against their papers, and why the corrections move neither verdict

**What was asked:** the organ lines found that this branch's summaries of its sources drift in a
favourable direction. This report checks the claims that sit behind the route statuses against the
papers they cite, counts the defects, and asks what correcting them would do.

**The short answer:** the defect rate is real (21 of 70, 30%) and every defect runs the same way,
but **correcting them changes neither verdict, because the evidence layer is not an input to either
computation.** That is the finding that matters.

## 1. The denominator is 78, not 750

Measured over all 22 registry ledgers:

| | |
|---|--:|
| route closures | 271 |
| carrying an evidence `Claim` | 162 |
| **carrying no evidence object at all** | **109** |
| of the 162: statement contains a number | 98 |
| of those: PMID-sourced, so checkable from an abstract | **78** |
| claim sources | 101 PMID / 37 consensus / 24 other |

The "750 PMIDs, 0 defects" figure is the package-wide citation count. Most of those 750 sit in prose
and module docstrings. **Only 78 numeric, PMID-sourced claims sit behind a route status**, and those
are the ones worth auditing.

`load_bearing` is `True` on all 162, so that flag does not discriminate between claims; it cannot be
used to select a subset.

## 2. All 109 unevidenced routes are OPEN

This is important and it runs **against** the alarming reading. Every route with no evidence object
carries status `OPEN`. **Every CLOSED and every PARTIAL route has an evidence object.** An OPEN route
asserts that nothing closes it, which is the null and the conservative direction, so 109 unevidenced
routes is a gap in documentation rather than an unsupported claim of success.

## 3. 21 of 70 claims carry a defect, and they are nearly all one kind

70 of the 78 were checked against their abstracts (the remaining 8 share PMIDs already scored).

| defect class | n | what it is |
|---|--:|---|
| **mis-attribution** | 11 | a second figure, from a different paper, appended to a claim that cites one PMID, with no label |
| sample size undisclosed | 4 | a single case report (n=1) or a two-case series presented as a finding |
| harm or caveat omitted | 4 | a death, a toxicity or a censoring rate reported by the paper and absent from the claim |
| contradicts the source | 1 | `pulmonary/L1` says "all dogs survived to discharge"; the paper says 29 of 30 |
| mechanism beyond measurement | 1 | an anti-CD20 claim asserts ADCC/CDC; the trial measured B-cell depletion by flow cytometry |

**Nothing was fabricated.** Every PMID resolves, every paper is real and on-topic, and the *first*
figure in a claim is almost always verbatim-correct. Two mis-attributions were traced to their true
source: the hepatocellular `77%, 55%, 12%` belongs to PMID:40762420, not PMID:42567185; the AGASACA
`16-53% hypercalcaemic` belongs to PMID:39728969, not PMID:41192467.

**The convention for labelling a cross-reference already exists in this package** — `cns_tumour/L6`
writes "in the randomised trial" and `pheochromocytoma/L11` writes "in a separate 65-dog comparison",
both correctly. So the 11 unlabelled ones are an inconsistency, not a house style.

**Direction.** Of the 21, not one errs against the programme. Every omission removes a death, a
toxicity, a censoring rate or a sample-size limit; every appended figure is more favourable or more
precise than the cited paper supports. That one-sidedness is the finding, not the rate.

Counted the other way: many claims are **scrupulous**. `thyroid/L11` carries three deaths during
radiotherapy and the authors' warning that previous studies over-estimate survival. `nasal/L11` is
entirely a harm claim. `cns_tumour/L12` carries the confound that neurodisability improved *before*
radiotherapy. `myeloma/L8`, `pulmonary/L4`, `leukemia/L5` and `nasal/L5` all carry null results
faithfully. The failure is not uniform carelessness; it is an unlabelled-append habit.

## 4. Four routes carry a population outcome where a mechanism belongs

Screened by asking whether a claim's statement shares any mechanism vocabulary with its route. Four
hits, and **all four are the same row**:

| row | the evidence attached to "Apoptosis resistance" |
|---|---|
| `hemangiosarcoma/L4` | "Splenectomy + doxorubicin extends median survival only modestly" |
| `histiocytic_sarcoma/L4` | "Lomustine gives a 46% overall response rate … median survival 106 days" |
| `osteosarcoma/L4` | "Amputation + carboplatin gives MST ~279 d" |
| `urothelial/L4` | "Sorafenib + piroxicam produces measurable tumour response (ORR 62.8%)" |

A survival or response figure for the standard-care programme is consistent with apoptosis
resistance — and equally with efflux, heterogeneity, sanctuary sites or immune evasion. The same
sentence would serve under any of the ten routes, which makes it **unfalsifiable as mechanism
evidence** and inflates how well-grounded the route list looks without any citation being wrong.
(`lymphoma/L4` was a false positive of the screen: its claim is about nuclear TP53 restoration, which
is genuinely the mechanism.) Found by the `project/spleen` line.

## 5. Correcting the claims moves neither verdict. Here is the proof.

```
RouteClosure fields: ['route', 'status', 'closing_mechanism', 'evidence', 'sites_open']
status is a stored field, not a property: True

ClosureLedger.is_closed:  return all(c.status is ClosureStatus.CLOSED for c in self.closures)
derived_route_status mentions evidence or Claim: False
```

`status` is **stored**, not derived. The published conjunction reads `status` and nothing else — the
word "evidence" appears in `is_closed`'s docstring and nowhere in its body. The computed path,
`derived_route_status`, never touches `Claim` or `evidence` at all; it runs on `Arm` objects, which
carry their own separate `source` strings.

So:

- **Published verdict: unchanged.** 43 CLOSED / 63 PARTIAL / 165 OPEN, no cancer durable today.
- **Computed verdict: unchanged.** The claims are not on that code path.

**This is why a 30% claim-defect rate coexists with "750 PMIDs, 0 defects".** The citation audit
checks that a source exists and is on-topic; nothing checks that the claim matches the paper's
conclusion; and nothing at all makes a route status depend on either. **The evidence layer is
documentation attached to hand-written verdicts.** Its defects are a problem for a reader — which is
exactly how the organ lines found them, by reading it — and not for the arithmetic.

Two consequences worth carrying:

1. Correcting the 21 claims is worth doing **for honesty, not for the result**. Nobody should expect
   a number to move, and a report that implies otherwise would be overstating it.
2. The deeper repair is not a better citation audit. It is making a route status a **function** of
   its graded claims, so that weakening a claim can weaken a status. Until that exists, auditing the
   citations improves the prose and leaves the conclusions where they are.

## Method, so the numbers can be rechecked

Census and screens: `python3 tools/platform_dossier.py --split-audit` style enumeration over
`registry.ledgers_for`, with the mechanism-vocabulary screen described in section 4. Claim checking:
PubMed abstracts for 44 distinct PMIDs, compared field by field against each claim's `statement`.
Abstract-level checking cannot see a figure that sits only in a paper's full text, so a claim marked
here as "not in the cited paper" may be in its body; three of the eleven were traced to a *different*
paper in this same package, which argues against that explanation for those three.
