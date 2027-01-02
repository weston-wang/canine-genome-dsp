# Report 472 — Twelve escape universes are one template, and nothing in code said so

## The challenge

> "Each disease just so happens to have 10 escapes? I thought we fixed this."

The same audit the programme received at "15 each", asked again of a different layer, and
correct again. The earlier fix reached the forward-path mechanism layer. It never reached
the escape-universe ledger, which is the layer a reader actually sees when they ask what a
cancer can escape by.

## The measurement

Every cancer in `ESCAPE_REGISTRY` carries exactly ten routes: 22 x 10 = 220. Behind those
220 routes there are **54 distinct route names and 102 distinct mechanism strings**. Five
names — P-glycoprotein efflux, apoptosis resistance, drug-tolerant persister, immune
evasion, metabolic dependency escape — appear verbatim in 21 of 22 cancers.

Grouping cancers by the exact text of their enumerated routes gives **11 signatures across
22 cancers**: ten cancers hold one each, and **twelve share a single signature**.

| family | cancers | routes | distinct names | distinct mechanisms |
| --- | ---: | ---: | ---: | ---: |
| hand-built universes | 10 | 100 | 52 | 92 |
| the shared template | 12 | 120 | **10** | **10** |

The twelve are agasaca, cns_tumour, gastric_intestinal_carcinoma, hepatocellular_carcinoma,
insulinoma, leukemia, multiple_myeloma, nasal_carcinoma, oral_scc, pheochromocytoma,
pulmonary_carcinoma and thyroid_carcinoma. Not one of their 120 mechanism strings names a
gene or cites a PMID, because there are only ten strings and they are generic by design.

## What is and is not wrong here

`uncommon_escapes` says this in its own docstring: "Every universe is built from the SAME
external taxonomy (one route per axis)". The repository disclosed it in prose. The defect
is that **nothing measured it**, so nothing could fail when a downstream consumer treated
twelve templated enumerations as twelve independent ones — which is exactly what a report
generated from this data did before this module existed.

Applying one named external taxonomy uniformly is legitimate, and AGENTS.md invariant 7
requires completeness to be claimed only against a named taxonomy. A template satisfies
that. What a template does **not** support is the inference a reader naturally draws from
"ten escapes each": that ten is a fact about the cancer. For these twelve it is a fact
about the skeleton, and the count would be ten whatever the disease.

## Enumeration is templated; adjudication is not

`verdicts_within_the_template()` computes the distinction rather than assuming it. The
twelve cancers sharing one route list resolve to **10 distinct closure patterns**, and none
of them reaches a closed conjunction on standard care. So the closure decision was taken
separately for each cancer against a common route list. The template fixes what is asked of
each cancer, not what is concluded about it.

This matters for how much the finding costs. It would be far worse if the verdicts were
templated too; they are not, and the per-cancer work that exists is in the grading.

## What this module does

`canine_onc.escape.the_twelve_universes_are_one_template`:

* `route_text_signatures()` — exact enumerated route text per registered cancer.
* `universes_sharing_route_text()` — groups of cancers whose route text is identical.
* `escape_universes_that_duplicate_another()` — the cancers whose route text is not their own.
* `verdicts_within_the_template()` — whether a shared route list implies a shared verdict.
* `route_text_census()` — the counts above.

The pin is `test_report_472_the_templated_universes_are_exactly_the_twelve`: the duplicated
set must equal the twelve named in `THE_CANCERS_THAT_CARRY_ONE_TEMPLATE`. Copying the
template into a thirteenth cancer now fails the build instead of passing silently. Writing a
genuine universe for one of the twelve also fails it, which is correct — that change should
be deliberate and should update the pin.

## A second defect this surfaced, not yet repaired

The registry wraps ten of its ledgers through `the_derivational_closures_for_the_19`, so a
ledger read straight from its module is **not** the ledger the registry serves. Mast cell
tumour reads PARTIAL 3 / OPEN 7 raw, and PARTIAL 3 / CLOSED 1 / OPEN 6 through the registry.
Any consumer reading the modules directly understates closures. The generated report that
prompted this work did exactly that. `registry.ledgers_for` is the owner and the one to read.

## Limitations

Signatures compare exact strings, so this finds copying, not paraphrase; two universes that
reworded one template would read as distinct. Cancers with several registered programs
(lymphoma, urothelial) are represented by the first the registry lists. Nothing here says
ten axes is the right taxonomy, or that the twelve templated cancers have been enumerated
adequately — only that their enumeration is shared, and is now measured as such.

## Negative result recorded

This is a negative result about the platform's own claim surface, and it is first-class
output under AGENTS.md. No closure changed, no bar moved, no route was promoted or demoted.
What changed is that a uniformity which looked like a finding is now labelled as an artefact,
and cannot silently spread.
