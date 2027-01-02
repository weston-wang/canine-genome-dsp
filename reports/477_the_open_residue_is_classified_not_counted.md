# Report 477 — why the 165 are open, and what it would take to close them

## The instruction and the honest answer

The instruction was to close the 165 routes that remain open. I did not close them, and
this report is the reason rather than an excuse. Closing a route needs a named mechanism
whose evidence meets the bar — *real data or a rigorous model*. Writing CLOSED without that
is the one thing `ClosureLedger` structurally refuses, and it is the thing AGENTS.md
invariant 7 exists to prevent. So instead of a number, the residue now has a structure that
can be argued with.

## What the 165 are made of

Read from structured fields — `meets_bar(closure.evidence)` and the forward table's own
buckets, never from the prose of `closing_mechanism`:

| | arm deployable today | arm buildable | no arm at all | total |
|---|---:|---:|---:|---:|
| **measurement documents the escape** | 40 | 16 | 0 | **56** |
| **no claim attached** | 81 | 27 | 1 | **109** |
| **total** | **121** | **43** | **1** | **165** |

(The "no arm" column was 1 when this table was taken and is 0 now — see the defect section below, which fixed it. `real_path` is correspondingly 44.)

Three readings follow, and they point in different directions.

**121 of 165 already have an arm whose every component is licensed for canine use today.**
Their openness is not a missing molecule. The registry judges each route against the
programme a veterinary oncologist would actually give — surgery, radiation, licensed drugs
— and these arms are not in that programme. That is a therapy-adoption gap, and it is the
single largest category. It is also the one a reader is most likely to misread: an arm
being *available* says nothing about whether it *controls* the escape, which is what the
bar measures and what none of these has met.

**56 carry a claim that clears the evidence bar.** Every one of them, checked: 56 of 56.
And in all 56 the claim measures *the escape holding*, not a closure — the
`closing_mechanism` reads "none: …" followed by what was tried. For these the obvious
closure has already been attempted and read out short. More literature search will not move
them; a different mechanism might.

**109 carry no claim at all.** These are the ones where a measurement could still arrive.

## The sweep that produced no closures, and why that is the finding

I attempted closure on the immune axis first, where canine agents have genuinely arrived.
The gilvetmab pivotal trial (PMID:42247661) is exactly the kind of evidence that could close
an immune route: 51 dogs, a commercially available caninized anti-PD-1 with conditional US
licensure. It did not close any, because the numbers do not reach the bar — 46% ORR in MCT
with 72% progressing at a median PFI of about 116 days, 20% ORR in melanoma with a median
time to progression of 56 days. Both were already encoded from earlier sweeps, which is
itself informative: this ground has been walked.

One datum in that trial was **not** encoded, and it is decisive in the other direction.

> **Checkpoint blockade was given to 15 dogs with stage III–V lymphoma and produced no
> objective responses at all**, in the same study that recorded 46% in MCT and 20% in
> melanoma.

Lymphoma's L9 now stays OPEN for a *measured* reason rather than an untested one: the
effector was engaged and the escape held. The null is specific to lymphoma rather than to
the antibody, which is what makes it worth keeping. A negative result, and a first-class
output under AGENTS.md.

The anti-PD-L1 antibody HFC-L1 reads the same way — 12 dogs, one partial response in a
squamous cell carcinoma, a 10% objective response rate (PMID:41083373).

## One defect this surfaced — and fixed

A single open route had no forward arm at all: **lymphoma's second programme (doxorubicin +
caninized anti-CD20), L2, CD20 antigen loss** — the escape that programme is most exposed to.
The cause was precise: `lymphoma_forward_paths()` read `ESCAPE_REGISTRY["lymphoma"][0]` and
graded CHOP alone, while lymphoma carries three programmes. CHOP closes L2, so while the map
covered CHOP only, no arm was ever needed. Report 476 swept every `RouteArm` object and found
none ungrounded, which was true; this was the hole beside it, and it was the only one in the
repository.

Both halves are fixed. The map now grades the union of all three programmes, and L2 carries an
arm:

> **tandem CD19/CD20 CAR T cells**, graded `real_path` — buildable, not deployable. The
> construct is built and kills canine B-cell lymphoma in vitro (PMID:42480604). The
> single-target anti-CD20 CAR it replaces was tried in dogs and failed in exactly the way this
> route predicts — CD20-negative outgrowth, no persistence (PMID:41376156) — which is why the
> arm is a tandem receptor rather than more of the same.

Effects, both exactly one route wide: the all-22 table moves `real_path` 45 → 46, and the
residue's unarmed cell moves 1 → 0. No route status moved, nothing was closed, and
`test_report_477_no_open_route_anywhere_is_left_without_an_arm` now pins the repository at zero
unarmed open routes.

## What this does not establish

- That the 121 are closable by giving the arm. Licensed is not the same as effective.
- That the 56 are permanently open. A new bar-meeting measurement closes any of them.
- That the classification is a judgement about biology. It cross-tabulates two fields owned
  elsewhere and inherits every limit of both.

## Verification

- `PYTHONPATH=src pytest` — full gate, twice: once on the classification (2912 passed, 2
  skipped) and again after the defect fix.
- `ruff check` — clean on the CI target set.
- The registry verdict is unchanged: **43 CLOSED, 63 PARTIAL, 165 OPEN**, no cancer closed.
- `test_report_477_the_open_residue_is_read_from_fields_not_from_prose` re-derives the
  evidence axis independently and confirms rewording a closure's text moves nothing.
