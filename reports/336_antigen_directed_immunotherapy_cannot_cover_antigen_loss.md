# 336 — Immunology and vaccines, added; and a hypothesis about them refuted

**Status:** completed, computationally_predicted. Negative results are the main output.

## 1. The gap was real: the forward tier was almost entirely small molecules

Reports 333–335 built a six-arm forward tier in which exactly one arm (checkpoint blockade)
engaged the immune system. That is a defective enumeration, because cytotoxic lymphocytes have a
trait profile no small molecule has — they kill targets that are adherent and not cycling, which
is what the lattice's L8 and L5 axes describe. Two immune arms are added here, with the canine
evidence that exists for each.

## 2. The central canine finding is NEGATIVE, and it is about historical controls

Canine tumour-antigen vaccination supplies the cleanest replication test in this literature, and
it failed. According to PubMed:

| study | n | comparator | result |
|---|---|---|---|
| Mason 2016, *Clin Cancer Res* (PMID 26994144) | **18** | historical control | IFNγ response 15/18; reduced metastasis; **significantly improved survival** |
| Mason 2025, *Mol Ther* (PMID 39955616) | **118** | historical cohort | **no significant difference in median DFI or OS** |

Same agent (ADXS31-164, HER2/neu *Listeria*), same disease (appendicular osteosarcoma), same
comparator design, six times the dogs — and the Phase I survival signal did not replicate. The
immunology did: elite survivors (DFI > 490 d) showed transient pyrexia, raised IL-6 and TNF-α, and
robust cytotoxic PBMC transcriptomic activity that short-term survivors lacked. The *survival
benefit* did not.

This does not only indict this vaccine. Five arms in this package rest on historical or
retrospective comparators, and `historical_control_replication_audit()` now collects them:

| arm | n | comparator | prospectively retested? |
|---|---|---|---|
| HER2 *Listeria* vaccine | 18 | historical | **yes — FAILED (118 dogs)** |
| melanoma tyrosinase vaccine (Oncept) | 58 | 53 historical | no |
| anti-PD-L1 c4G12 | 29 | 15 historical | no |
| splenic-HSA low-dose oral chemo | 9 | 24 retrospective | no |
| cytarabine constant-rate infusion | 80 | historical dosing | no |

**Observed replication rate of the historical-control design in this literature: 0 of 1.** A
denominator of one is not a probability and must not be read as one, but it is the only direct
evidence available, and it points the wrong way for every other row. This is what
`rests_on_a_ceiling` is for.

Adoptive cell therapy is at an earlier stage: Panjwani 2016, *Mol Ther* (PMID 27401141) gave
autologous CD20 CAR T cells to **one** dog with relapsed B-cell lymphoma — well tolerated, "modest,
but transient, antitumor activity", the authors concluding that stable CAR expression is needed
for durable remission. The arm here is therefore the *stable* construct, which does not yet exist
in dogs.

## 3. The hypothesis was wrong, twice over

Report 335 found exactly one load-bearing forward arm: the triple adhesion blocker, whose removal
re-opens 16 routes and whose canine anchor mobilised *normal* progenitors. The natural hypothesis
was that lymphocytes would cover those 16 states, letting better-evidenced mechanisms carry the
weakest link. Probed rather than assumed:

| probe | open routes |
|---|---|
| all six forward arms | 0 |
| without the adhesion arm | **16** |
| + both immune arms as specified | 16 — **recovers nothing** |
| + immune arms at maximal adherent retention (1.00) | 16 — **still nothing** |
| + immune arms made **antigen-independent**, retention left at 0.95 | **0 — all sixteen** |

So adhesion coverage is not what those states need. And probing the adhesion arm's own properties
one at a time (`why_the_adhesion_arm_is_load_bearing()`):

| ablation | open routes | matters? |
|---|---|---|
| `adherent_retention` 1.00 → 0.55 | 0 | **no** |
| kill rate halved (0.080 → 0.040) | 0 | **no** |
| made antigen-directed | **16** | **yes** |

**The arm named for adhesion blockade is load-bearing for a reason that has nothing to do with
adhesion.** Its eponymous property can be gutted and its rate halved without consequence; only its
antigen independence cannot be traded away, at any rate. It contributes a *binary structural
property*, not a quantitative one. A reader scanning the arm table by name would conclude the
opposite — which is why this probe exists, and why report 335's framing needed correcting.

## 4. The structural result, which generalises

**Antigen-directed immunotherapy cannot cover antigen-loss escape, however potent it is made.** A
vaccine and a CAR T cell are each aimed at a named antigen; a variant that has stopped presenting
it is invisible to both. Report 312 found the canine melanoma tyrosinase vaccine open at *every*
efficacy including 1.00; this is the same fact reached from the opposite direction. On that axis
potency is not the lever — **target multiplicity is**, which is exactly what the single-antigen
lattice still understates (report 315).

The immune arms are not useless: alone they close 40 of the 119 licensed-only open routes, second
only to checkpoint blockade. They simply cannot close *these*.

## 5. What this means for the top line

Unchanged: 119 routes open on licensed arms, 0 with the forward tier. What is now known is that
the closure rests on a single binary property supplied by one arm, that the arm's canine anchor is
a transfer from normal-progenitor mobilisation, and that no immune or vaccine arm can substitute
for it by construction. That is a weaker and more precise claim than "all 22 diseases close".

## 6. Limitations

- All per-day rates are MODELLED. No canine study reports a per-day log-kill.
- The CAR-T arm's clinical anchor is **n = 1** with a transient construct.
- The vaccine arm's own class failed its one large prospective test — it is priced low for that
  reason, and a low price is not the same as a measured one.
- Ablation runs over a modelled lattice; covering a state here is not working in a dog.
- The single-antigen lattice still understates dual-antigen designs (report 315). Since §4 shows
  target multiplicity is the only lever on this axis, that limitation is now the most important
  open item in the package rather than a side note.
