# Can the 22 be separated into one branch per disease?

**No — not cleanly, and not for any of the 22.** This document says exactly what blocks it,
with measurements rather than an opinion. Re-run them with:

```
PYTHONPATH=src python3 tools/platform_dossier.py --split-audit
```

What the request wanted was reasonable: one branch per disease, each carrying that disease's
modules, its reports, and the shared core it needs. The package is not laid out that way, and
the reason is not untidiness — it is that **the platform's whole method is cross-disease**.
Its most valuable findings are comparisons *between* the 22, and a comparison cannot be
carried on a branch that holds one of the things being compared.

## 1. There is almost no per-disease code to move

Of **496** modules under `src/canine_onc/escape/`:

| | modules |
|---|--:|
| name exactly one disease | 265 |
| name two or more | 142 (16 of them name all 22) |
| name no disease at all | 89 |

The 265 look encouraging until they are broken down. **183 of them are lymphoma.** The
remaining 82 are spread over the other 21 diseases, and for **ten** of the 22 there is
exactly **one** module of their own:

| only-this-disease modules | diseases |
|--:|---|
| 183 | lymphoma |
| 24 | histiocytic sarcoma |
| 12 | CTVT |
| 3–7 | melanoma, osteosarcoma, insulinoma, hemangiosarcoma, urothelial, AGASACA, leukemia, pheochromocytoma, mammary |
| 1 | CNS tumour, gastric/intestinal, hepatocellular, MCT, multiple myeloma, nasal, oral SCC, pulmonary, soft tissue sarcoma, thyroid |

A branch holding one module is not a line of work. For twenty of the 22, the disease's
content *is* the shared machinery applied to a ten-route universe, not a body of code.

## 2. Removing a disease means editing 28 to 74 modules

Measured as the modules that name the disease key as a string literal — the edit surface
of an actual removal:

| disease | modules to edit | | disease | modules to edit |
|---|--:|---|---|--:|
| histiocytic sarcoma | 74 | | mammary | 36 |
| lymphoma | 68 | | oral SCC | 36 |
| hemangiosarcoma | 43 | | leukemia | 35 |
| melanoma | 41 | | nine others | 32–34 |
| CTVT | 40 | | gastric/intestinal | 30 |
| osteosarcoma | 39 | | pulmonary | 28 |

**There is no cheap disease.** The floor is 28 modules. Multiply by 22 branches and the
"split" is a rewrite of the package 22 times over.

## 3. The package will not import with a disease missing

`escape/__init__.py` imports **487 of the 496** submodules and re-exports them. Delete any
one disease module and the package fails to import until that file's import block and its
`__all__` entries are removed too. That is mechanical, but it means every branch diverges
from every other in a file that all 22 would need to edit — the worst possible place for a
divergence, since it is also the file a future merge has to reconcile.

## 4. The registry is generated as well as authored, so a removal does not take

This was tested rather than assumed. On a throwaway worktree, insulinoma was removed the way
a split would remove it:

1. deleted `src/canine_onc/escape/canine_insulinoma_escapes.py`
2. deleted its import and its `ESCAPE_REGISTRY` entry from `registry.py`
3. deleted its alias from `_ALIASES`
4. deleted its import block and its 9 `__all__` entries from `escape/__init__.py`

`available_cancers()` then returned **22 keys, insulinoma among them.** The reason is in
`registry.py`:

```python
**{key: (_wrap_19(key, factory),) for key, factory in uncommon_ledger_factories().items()},
```

Twelve of the 22 are **generated** by `uncommon_ledger_factories()` in `uncommon_escapes.py`,
and the hand-built entries below that line *override* the generated ones. So a disease has up
to three places it is registered from, and a per-disease branch has to unpick the generator
as well — which is shared by the other eleven diseases in that tier.

## 5. The findings worth having are the cross-disease ones

This is the real objection, and it is not about effort. The 16 modules that name all 22, and
most of the 142 that name several, exist to compute *across* the set:

- the templating census that found twelve cancers sharing one byte-identical ten-route
  universe (reports 472–475), and the pin that fails the build if a thirteenth copy appears;
- arm-registry parity, which checks that the arms a row is decided on are the arms it declares;
- citation fidelity over all 750 PMIDs, and the eleven shapes of false keyword grounding;
- the numeric-bound enforcement audit (26 declared, 26 enforced, 0 unenforced);
- the defect-class audit, the typed/definition census, the forward table.

**Those are the modules that found this branch's worst defects.** On a one-disease branch each
of them has a sample size of one, which is to say none of them works. Splitting the package
would delete the part of it that does the auditing while keeping the part that makes claims —
precisely the wrong half to keep.

## 6. And 2,931 tests are pinned on package-wide counts

The suite is a single 54,956-line file in which **108 assertions** reference a whole-set count
(271 routes, 22 signatures, 750 PMIDs, the 320/337/26 censuses). Per disease, between **51 and
99** assertions name the disease directly. A split either drops the suite, which removes the
only thing keeping the numbers honest, or rewrites it 22 times.

## What was done instead

Each of the three diseases that overlaps a disease line gets a branch carrying the platform
**whole**, plus a generated dossier stating everything the platform holds on that disease:
both verdicts, the growth bar, every enumerated escape route with its status and recorded
closing mechanism, every arm with its rate, access, flags and source, the harm pricing, the
cited PMIDs, and the platform's own list of what is missing.

That delivers what the split was *for* — a disease line can see what the platform has that it
does not — without deleting the audits, breaking the import, or forking the suite. Nothing is
merged in either direction; the lines stay independent, to be converged later.

See `docs/platform_view/` for the dossiers.
