# Report 060 — L4's second coordinate resolved; the route reduces to one number

**Status:** a coordinate **resolved**, a route **not** closed. L4 remains the only OPEN route.
**Module:** `canine_onc.escape.glucocorticoid_p53_independence`

---

## 1. The question was topology, not magnitude

Report 059 left L4 as a region in two bounded coordinates: the lethal-burden depth `L` and `φ`,
the share of glucocorticoid killing that survives TP53 loss. `φ` is answerable, because the
question is not *how hard* glucocorticoids kill — it is **whether glucocorticoid-receptor
signalling routes through p53** on its way to the mitochondrial pore. Pathway topology is exactly
what transfers across species; a rate is not.

According to PubMed, two independent studies answer it in the right cell type:

- **Lotem & Sachs**, *Blood* 82(4):1092–6, 1993 (PMID 8353276) — resistance to apoptosis in
  p53-deficient mice appeared in irradiated thymocytes **"but not in thymocytes treated with
  dexamethasone"**, concluding that "there are wild-type p53-dependent and -independent pathways
  of normal cell apoptosis".
- **Mori et al.**, *Oncogene* 18(29):4282–5, 1999
  ([DOI](https://doi.org/10.1038/sj.onc.1202719)) — glucocorticoid-induced apoptosis was
  **"enhanced in the p53 hemizygous mice and considerably increased in the p53 nullizygous mice"**,
  while radiation-induced apoptosis in the same animals was **reduced**.

Glucocorticoid-induced lymphoid apoptosis is not merely preserved without p53 — in the second
study it is *increased*. So **φ = 1.0 is the conservative reading**, not the optimistic one, and
L4's requirement of `φ ≥ 0.717` is met. The value is deliberately **not** set above 1.0: an in
vivo thymocyte apoptosis assay is not a rate multiplier for a canine lymphoma kill rate.

## 2. Graded as the transfer it is

Canine is this repository's reference, and mouse thymocyte data never becomes a canine
measurement. The claim is `Grade.TRANSFERRED`, direction *mouse thymocyte in vivo apoptosis →
canine B-cell lymphoma*, with the written justification `evidence.py` requires: NR3C1 and BCL2L11
are conserved in the dog, the glucocorticoid receptor is **itself** the transcription factor that
induces BIM, and the finding is the *absence* of a p53 requirement in that route. It sets a floor
on a share already bounded in [0, 1] and contradicts no canine number, there being none. A canine
B-cell result showing a p53-dependent component of glucocorticoid killing reopens the coordinate.

## 3. The same papers cut against the radiation arm — an honest negative

Radiation-induced apoptosis **is** p53-dependent in both studies. In a TP53-null cell the
apoptotic component of radiation kill is precisely what is lost, so the surviving kill is mitotic
catastrophe — which gives the catastrophe *fraction* a derived floor from the linear-quadratic
split, the β term being binary misrepair into exchange aberrations that kill at mitosis:

```
f ≥ D/((α/β) + D) = 2/(10 + 2) = 0.1667
```

A real gain over report 052's "unmeasured across 0–1". **It changes nothing.** At the bottom of
report 045's rate bracket it yields `0.1667 × 0.0096 = 0.0016/day` — **1.8% of the bar**. A floor
on a fraction cannot rescue a rate whose own bracket reaches zero. That is report 058's asymmetry
appearing a second time, and it confirms 058's prediction rather than escaping it.

## 4. Where L4 now stands

| | before 060 | after 060 |
|---|---|---|
| coordinates | 2 (`L`, `φ`) | **1 (`L`)** |
| admissible region closing | 6.0% of a box | **36.1% of a line** |
| requirement | depth ≤ 0.706 logs **and** φ ≥ 0.717 | **depth ≤ 0.706 logs** |

> **L4 closes if and only if the lethal-burden depth is at most 0.7058 logs** — a 5.08-fold rise
> in burden from presentation to death — against a derived ceiling of 1.9543 logs.

The depth is a measurable property of canine lymphoma **geometry**: how far a tumour that presents
with generalised lymphadenopathy must still grow to kill. It is not a property of any drug, and
nothing in this repository pins it.

## 5. Verdict

**L4 stays OPEN.** A route is CLOSED by a named mechanism whose evidence meets the bar — not by a
requirement that *would* be met if an unpinned parameter fell in the right part of its range.
Resolving `φ` removed one coordinate; it did not supply the other. Promoting L4 here would be
exactly the move this program has refused five times.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
