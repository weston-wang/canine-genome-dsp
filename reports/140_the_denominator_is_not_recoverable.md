# Report 140 — The denominator is not recoverable by literature search, and here is why

**Status:** computationally_predicted (negative result). **Route status unchanged: L6 PARTIAL.**
Programme verdict: **NOT DURABLE.**
**Module:** `canine_onc.escape.l6_field_denominator`
**Refutes:** report 139's own proposed next step.

## What report 139 proposed, and what happened

Report 139 left the sonodynamic arm parameter-sensitive on one unowned quantity — the number of
nucleated cells in the visual field in which an apoptotic index of 42.5 was counted
(PMID 33470897) — and named the remedy as *a literature search rather than an experiment*, on the
grounds that field area and tissue cell density are each reported elsewhere.

**I ran that search. It does not work, and the reason is structural.**

## A high-power field is not a defined area, and pathology has said so since 1989

A count "per high-power field" is not a measurement of a density. The volume-corrected mitotic
index exists precisely because "[t]he microscope fields vary in size in different microscopes,
which makes comparisons arbitrary", which is why that index expresses activity "as the number of
mitotic figures per square millimeter" instead (PMID 2626364). The same problem was restated when
it was revisited with digital pathology: "different microscopes, variable field selection, and
areas have led to possible misclassification" (PMID 32150458).

So the denominator is **not missing from the literature by oversight — it is not carried by the
per-field reduction at all**. It is a property of the microscope and graticule of that study, not
of the tissue, so no other paper can supply it. Only calibration of the original sections does.

## What the search did establish

Where a study reports **both** a per-mm² and a per-field index **on the same material**, the field
area is recoverable by division. One does: a standardized mitotic index of 42.6/mm² alongside a
mitotic activity index of 30.5 per 10 HPF on 300 invasive breast carcinomas (PMID 12181262) →
**0.0716 mm² per field**. Against a nominal field for a 22 mm field-number eyepiece at 40×
objective (0.2376 mm², optics rather than measurement), that is **3.32× smaller**.

That is not a discrepancy to explain away. It *is* the variation the 1989 paper described.

Carrying the bracket into report 139's arithmetic — 237 cells per field needed to meet the
0.099/day guarded bar:

| field area | required nucleated cell density |
|---|---|
| 0.0716 mm² (derived) | **3305 /mm²** |
| 0.2376 mm² (nominal) | **996 /mm²** |

Both ends sit inside the range ordinary cellular tumour tissue occupies.
`sweep_nuclear_density()` → **PARAMETER_SENSITIVE, 537/2002**, evaluated at the *more favourable*
field area, so the failure is at the better corner. The question is **relocated from one unowned
number to another, not resolved**.

## The avenue is closed, and that is the output

Report 139 proposed a tractable step. It is recorded here as **REFUTED**. A standing proposal
invites a future reader to attempt it again; a refuted one does not. Recording it is worth more
than leaving it open.

What actually remains is unchanged and now fully specified: **the field area and magnification of
the original TUNEL sections, which exist but are unpublished**, together with a delivery route
reaching a deep nerve trunk and in-species confirmation.

## An eighth form for the defect class

Following report 137's seventh: **a quantity derived from a count per unspecified field carries
non-recoverable denominator uncertainty.**

- *Signature*: a source reports a count "per visual field" or "per high-power field" without
  stating the field area, and the platform converts it to a fraction or a density.
- *Why further literature does not retire it*: the field area belongs to that study's microscope,
  not to the tissue.
- *Cheap check*: of any per-field number entering the platform, ask whether the source states the
  field area. **If it does not, the quantity may be used as a ratio against a same-field control
  and never as a density.**
- *Applied to the report that prompted it*: report 139 used the 38.6-fold ratio and refused to
  convert the 42.5 count into a fraction. **It passes its own test.**

Forms now enumerated: 8. Covered syntactically: still 3. This one is detectable in principle — a
per-field phrase in a source string next to a division — but no such check is implemented, so it is
enumerated and not detected. Claiming otherwise would be the defect class in another costume.

## Limitations

The derived field area belongs to one series of Nigerian breast carcinomas and is a property of
that study's microscope; it is carried here to demonstrate the spread and is **explicitly not
claimed** to be the neurofibroma study's field — the module records that disclaimer as a stipulated
input. The nominal area is optics, not measurement, and is labelled so. No nucleated cell density
for cutaneous neurofibroma is asserted; the module reports the density the bar would *require* and
leaves the comparison open.

## Falsifiers

- If the source study, or a correspondence about it, states the field area and magnification, this
  report's non-recoverability claim fails for that instance and the sonodynamic arm becomes
  decidable.
- If a measured nucleated cell density for cutaneous neurofibroma falls outside 996–3305 /mm², the
  arm is decided by that measurement in whichever direction it falls.
