# Report 130 — Report 129 is retracted; the conjunction rule refuses the convective arm outright

**Route:** L6 (sanctuary), canine lymphoma
**Status change:** none. L6 remains PARTIAL; lymphoma conjunction remains **NOT DURABLE**.
**Claim level:** computationally_predicted (retraction + negative result)
**Module:** `canine_onc.escape.l6_conjunction_rule_restored`
**Retracts:** report 129 / CP-104

---

## 1. What report 129 claimed, and why it is withdrawn

Report 129 claimed report 128 had double-counted penetration depth, and replaced report 128's
binary reach gate with a shell-averaged coverage term `k_eff = f_cov · k`, relaxing the binding
threshold from `ψ ≥ 0.9656` to `ψ ≥ 0.1086`.

**That claim was wrong.** The platform has an established composition rule, stated in
`l6_site_resolution` and derived in report 120:

> eradication is a conjunction over sub-populations, so **the least accessible sub-population
> sets the requirement**. One sealed fraction restores the sealed requirement however well the
> rest is served.

Report 125 applied exactly that rule to refuse an arm on exactly this ground — a measured
intratumoural reach of 0.3333 "leaves two thirds of the compartment unserved, and that alone
refuses closure **at any kill rate**."

Report 129 took a *spatial* reach fraction and averaged it into the rate. That is the one
operation the rule forbids. A cuff beyond the penetration front is not cleared slowly; it is not
cleared at all, and it grows at the bar.

## 2. Report 128 was not double-counting

Report 128's two conditions were two different quantities, not one entered twice:

| condition | what it is | averaging legitimate? |
|---|---|---|
| binary reach gate | **report 120's conjunction rule** — no unreached sub-population | n/a, it is a gate |
| coverage fraction `f_cov` | **temporal** — "each target cuff spends some fraction of its time perfused" (report 128's own words) | yes, for a cuff that *is* reachable |

Report 129 conflated the temporal reading with a spatial one and relaxed the spatial constraint.
Temporal decorrelation of the flow field does not move the penetration front: a cuff at 20 mm
when the agent reaches 2 mm is never perfused, however the field fluctuates.

## 3. The consequence is a stronger refusal

Restoring the rule reinstates full spatial reach, `ψ ≥ 0.9656`. Report 129's own contribution —
resolving ψ by continuity and Murray's law instead of blind sweep — then finishes the arm off:

| PVS area scaling | velocity per generation | affordable generations |
|---|---|---|
| ∝ d² (calibre-scaled annulus) | ×0.7937 | **0.152** |
| ∝ d¹ (constant gap) | ×0.6300 | **0.076** |

**The agent cannot pass even one arterial bifurcation.** The sweep over generation count returns
**ROBUSTLY_OPEN at 0/2002** under both exponents — the same verdict class as reports 125 and
126, not the parameter sensitivity of 128 or 129.

Report 129 over-credited the arm by **8.9× in ψ, i.e. 9.5 generations too many**.

## 4. Report 126's corollary was never broken

Report 126 held that L6 "cannot be closed by a delivery arm at all. It can only be closed by an
arm whose reach is not a geometry — one carried to every cell by a process without a boundary."

Report 128 believed convective periarterial influx was that boundaryless process. It is not.
Continuity gives convection a boundary: total cross-sectional area grows with every bifurcation,
so bulk velocity decays geometrically with branching and the agent stops at a **front**. A
process with a front is a geometry. Report 126's corollary stands unbroken, and the perivascular
arm is refused by it like the fifteen before it.

## 5. What survives, and what was deleted

**Survives — every measured input:** the murine pial PVS velocities (PMID 36989300), the canine
CSF residence time, the canine CD163⁺ perivascular effector (PMID 23651736), the Péclet
verification that advection dominates, the conduit-to-interstitium velocity ratio, and Murray's
law applied to the annulus — report 129's contribution, and the thing that refuses the arm.

**Does not survive:** report 129's averaging and the threshold it produced.

**Deleted: nothing.** Report 129's module, report and ledger entry stay in the tree; CP-104 is
marked `retracted` with a pointer to this report. A platform that deletes its errors cannot be
audited for them.

## 6. Three iterations on one arm

| report | what it did | verdict |
|---|---|---|
| 128 | priced the residue | PARAMETER_SENSITIVE (410/2002, 348/2002) |
| 129 | mis-corrected it | PARAMETER_SENSITIVE (1499/2002, 1196/2002) |
| 130 | restored the rule | **ROBUSTLY_OPEN (0/2002)** |

The verdict never moved off OPEN. Only the third reading refuses it for the right reason.

## 7. Limitations

- The conjunction rule is the platform's own and is applied as stated. It would **not** bind a
  sub-population shown to be non-viable — unable to re-seed — but nothing in the canine record
  suggests perivascular cuffs are non-viable.
- This retraction does **not** depend on report 129's shell geometry, tissue radius, or
  uniform cuff-density premise. All three become moot once full reach is the requirement.
- Murray's law is still extended from luminal blood flow to the perivascular annulus on an
  unmeasured area exponent. **Both** bounding cases refuse the arm, which is precisely why this
  refusal is robust where report 129's verdict was sensitive.
- No route status changes. L6 was PARTIAL before reports 128–130 and remains PARTIAL.

## 8. What would close L6, and what would not

**Would not:** a faster conduit velocity, a longer residence, a smaller agent, or a vasomotor
lever. Each moves the front outward by a bounded factor, and the conjunction rule requires the
front to encompass the whole compartment.

**Would:** report 126's corollary already names it — an arm carried to every cell by a process
with no front. That points away from transport entirely, toward either an effector already
resident at every cuff, or a systemic agent the blood–brain barrier does not exclude. Three
reports spent on transport have now established that the transport class is closed to this
compartment, which is a negative result worth having.

## 9. Attribution

No new measurement is introduced by this report. It is derived from report 120's conjunction
rule (`l6_site_resolution`), report 125's application of it, report 126's corollary
(`l6_spatial_coverage_ceiling`), report 128's measured inputs, and report 129's Murray's-law
resolution of the velocity discount.
