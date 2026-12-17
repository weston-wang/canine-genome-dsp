# 033 — The HSA divergence: program scope, and reach reported as closure

**Claim level:** completed (investigation + guard). **Verdict tally unchanged: 156 OPEN / 71 PARTIAL / 23 CLOSED.**
No cell moved. Unlike report 032, this investigation found **no error in this platform's HSA verdicts.**

Investigated the same way as the histiocytic-sarcoma divergence: by reading
`claude/codex-branch-audit-clfeiz` (4bab896) directly and **running its own code**, not by
re-reading report 007's summary of it.

## Finding 1 — the divergence is program scope

The branch's routes 1–3 are PI3K/AKT feedback reactivation, MAPK crosstalk bypass, and
target-site mutation. All three are closed by the **vaccine's T-cell / antibody arms**, on an
orthogonality argument:

> *"resistance to a drug does not change what the immune system was trained to see"*

**That argument is sound.** It is structurally the same one this platform uses in report 029
(an orthogonal effector acting downstream of MOMP is not gated by the anti-apoptotic buffer).

It is simply **unavailable to the program this platform encodes**. The HSA ledger here is
*splenectomy + doxorubicin-based chemotherapy (standard of care)*. The branch's program is a
designed multi-modal regimen: vaccine, eBAT, anti-PD-1, MEK + TORC1/2, losartan, lomustine,
temozolomide. A closing mechanism that is not administered closes nothing, so those cells are
**correctly OPEN here**. This mirrors lymphoma, which carries CHOP *and* a candidate program.

## Finding 2 — the branch decides closure on REACH, with potency held elsewhere

The decisive line of `hsa_deterministic_closure.route_status`:

```python
return CLOSED if any(reaches(m, site) for m in route.closed_by) else OPEN
```

Closure is decided by whether a mechanism **reaches** the anatomical site. There is no kill
rate, no margin, no bar. Compare the *other* reference branch, `canine-hs-analysis-graft`,
whose `ClosureKind.MARGIN` requires a *"computed kill margin exceeds the growth bar"*. The two
reference branches do not share a closure criterion.

Potency lives in a separate `CONDITIONS` tuple. Running the branch's own `conjunction()` —
the function its docstring labels **"THE HEADLINE"**:

```
verdict      : "no route-site cell is OPEN. 1 is PARTIALLY CLOSED: route 5 at
                central nervous system -- conditional, and the condition is listed"
routes 1,2,3 : CLOSED at all six sites
keys returned: matrix, sites, routes, open_cells, partially_closed_cells,
               all_closed, nothing_open, verdict
'conditions' in the returned dict: False
```

The docstring promises *"every route CLOSED or OPEN at each anatomical site, **plus the finite
list of conditions and each one's status**"*. **The returned dict does not contain them.** So
the headline reads as unconditional closure while the condition gating routes 1–3 is:

> *"vaccine height must reach ~1.40x measured (1.50x at the conservative bar)"* —
> status **TRANSFERRED**, settled by a *"five-arm growth-rate readout in ISOS-1"* not yet run.

This is the **report-032 defect in the opposite direction**: a *necessary* condition (reach)
stated in the vocabulary of a *sufficient* one (CLOSED). Report 032 found engagement graded as
partial closure in this platform's own cells; this is reach graded as full closure in the
branch's.

## Finding 3 — the vaccine that closes routes 1–3 has no canine HSA efficacy anchor

The branch's first condition reads:

> *"the vaccine platform must have a T-cell arm — SELECTABLE NOW: **ERstrePs qualifies, eVim
> does not**"*

eVim is the vaccine with actual canine HSA outcome data — the one in this platform's L9 cell
(1-year survival 44% vs 14% chemo-alone, **median OS gain not significant**, which report 032
downgraded to OPEN). It is explicitly **disqualified** for the mechanism routes 1–3 require.
ERstrePs, which qualifies, carries no canine HSA efficacy anchor. So the agent closing routes
1–3 is the one without canine outcome data, and the one with canine data cannot do the job.

## Finding 4 — my own summary of the branch was the thing that over-read it

Report 007 recorded the branch as *"routes 1–3 CLOSED by construction"*, and reports 031–032
repeated it. That is literally what the branch's matrix says and what its headline returns —
but it drops the conditions the branch itself lists honestly. **The branch states a conditional
closure; its headline omits the condition; my summary quoted the headline.** Corrected in
`docs/CANINE_ONC_ESCAPE_STATUS.md`.

## Self-check: does this platform close anything on reach alone?

**No — audited, zero of 23 CLOSED cells.** They rest on:

| Basis | Cells |
|---|---|
| Irrelevance scoping ("administers no P-gp substrate / no apoptosis-inducing agent") | 11 |
| CTVT's documented cures (complete remission, curative) | 7 |
| Physicochemical impermeability (rabacfosadine's charged PMEG-diphosphate moiety) | 1 |
| Curative-intent resection with no local recurrence | 2 |
| Named molecular mechanism (verdinexor XPO1 → IκB nuclear retention) | 1 |
| Antigen-targeting not engaged | 1 |

A guard test now asserts this stays zero.

## What this platform should take from the branch

The branch's **site dimension is a genuine methodological advantage this platform lacks**. Its
own docstring records that splitting by anatomical compartment is what exposed two routes it
had previously called closed:

> *"two routes previously reported as closed are open in the central nervous system, because
> their closing agents do not cross the blood-brain barrier... This analysis said 'every escape
> path has a closure' without the site qualifier. That was wrong."*

This platform's HSA universe is **not site-resolved**. Recorded as outstanding.

## Limits

- No kill margins were computed for HSA here. The verdicts are OPEN for want of a closing
  mechanism in the program, which is a scoping fact, not a demonstrated negative margin.
- The branch's candidate program is **not** encoded here as a second HSA ledger. Doing so
  honestly would make routes 1–3 contingent on the unmeasured 1.40–1.50× vaccine height, so it
  is logged as outstanding rather than asserted.
- Findings 2–4 concern the branch's reporting surface, not its underlying analysis, which
  separates reach from potency more carefully than its headline conveys.

## Artifacts

2 guard tests in `tests/test_onc_escape.py` (259 passed / 2 skipped; ruff clean);
corrections to `docs/CANINE_ONC_ESCAPE_STATUS.md`; no ledger cell changed.
