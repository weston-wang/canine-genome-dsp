# Report 409 — The compartment is the wrong sort of object. Fixing its kind closes one row.

**Status:** completed. **Rows closed: 1** — the first closure in an arc of six reports that closed nothing.

## Route membership, now grounded for four of seven

Report 406 asserted seven diseases carry a recognised canine CNS route on clinical judgement. According to PubMed, four now rest on canine case series:

| disease | canine grounding |
|---|---|
| `cns_tumour` | definitionally |
| histiocytic sarcoma | **5 of 173** canine *primary* intracranial tumours ([DOI](https://doi.org/10.1892/0891-6640(2006)20[669:cipnc]2.0.co;2)) |
| lymphoma | **7 of 173** primary CNS lymphoma, same series |
| nasal carcinoma | **5 of 50** canine intracranial tumours were *intracranially invading nasal tumours* ([DOI](https://doi.org/10.1111/j.1939-1676.1997.tb00094.x)) |

`leukemia`, hemangiosarcoma and melanoma remain clinical judgement and are still labelled so.

## The grounded cases are not the mechanism the engine models

`simulate_program` seeds its CNS compartment as a fraction of systemic burden — a **metastatically seeded reservoir**: cells arriving through the circulation and hiding behind a barrier.

**Every canine case the indexed literature documents is a different mechanism.** Primary intracranial histiocytic sarcoma and primary CNS lymphoma **arise in** the compartment. An intracranially invading nasal tumour reaches the brain **by growing through a bone plate** — contiguous extension, not circulation.

So the compartment is misspecified **in kind**, and the error is **not uniform in sign**. For a seeded reservoir, near-zero access for an external beam is right. **For contiguous extension it is wrong, because the irradiated volume and the compartment are the same volume.**

## The consequence, and it is narrow

Nasal carcinoma carries definitive-intent radiation at 0.20/day, which this project's own classifier scored at **0.000** parenchymal access as "a local field elsewhere". For a tumour whose canine route into the brain is cribriform invasion, **the field is not elsewhere.** Credited for that contiguity: **7 open routes → 0**, stable at 64, 128 and 256 draws.

## The same move rescues nothing else — which is the point

Melanoma, hemangiosarcoma and lymphoma have **no local field scored at zero at all**, so there is nothing to re-credit. Histiocytic sarcoma has one, `radiation to a localised lesion`, and it is **not eligible**: a field aimed at a localised peripheral lesion is not contiguous with the brain, and that disease's documented canine CNS presentation is *primary intracranial*, which such a field does not treat. (That row also closes at no potency whatever, so the restraint costs nothing — but the correction is applied by mechanism, not by sign.)

**One row closes and three do not.** A correction that moved every row the same way would be exactly the fingerprint report 406 warned about.

## Where the program stands

Under corrected access: **2/22 → 3/22**. Open list **5 → 4**: hemangiosarcoma, histiocytic sarcoma, lymphoma, melanoma. **All three closures rest on radiation**, which is unambiguous about where it is delivered — the property report 408 found carrying the other two.

## Falsification

A nasal-carcinoma radiation plan that spares the brain would void this closure for that patient. The claim is about definitive-intent treatment of a tumour invading the cribriform plate.

## Limitations

Crediting the field for contiguity assumes the planned volume includes the intracranial extension — ordinary practice for definitive-intent treatment of cribriform invasion, but a **planning assumption, not a measurement**. The 0.20/day potency is the catalogue's systemic figure and its applicability to the intracranial portion is assumed. Three of seven memberships are still clinical judgement.

> **Advanced by report 410.** The per-disease canine brain-involvement frequencies named
> above as missing are published. They **ground** hemangiosarcoma and melanoma (taking
> grounded memberships to 6 of 7), **refute** osteosarcoma, mast cell tumour and multiple
> myeloma, which appear nowhere in a 58-dog brain-metastasis series, and leave CTVT,
> insulinoma and phaeochromocytoma undecided as too rare for absence to count.

> **Corroborated independently by report 414.** PMID 33898276 documents a canine nasal-cavity
> carcinoma invading the cribriform plate, meninges and brain, with immunohistochemistry
> confirming the brain infiltrate shared the nasal tumour's origin — the contiguity mechanism
> this report credited, from a second source. The same dog carried a concurrent oral squamous
> cell carcinoma that did **not** invade.
