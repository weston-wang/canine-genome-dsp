# 196 — The uncapped class has two members, and the second one is effluxed

**Status:** negative result, with a structural gain. Report 194's implicit claim that Piezo1
agonism is *the* uncapped marking node is withdrawn: it named no taxonomy, and against a named
one the class has at least a second member. That member passes the exposure gate that refuted
the first and fails at the barrier instead. L6 remains PARTIAL; no route moved.

## Report 194 made a completeness claim without a taxonomy

Report 194 wrote that "a Piezo1 agonist has no acoustic dose cap, no field geometry and no
illumination depth, which is exactly the shape of node the operator requires," and then priced
that one candidate. Invariant 7 permits a completeness claim only against a **named external
taxonomy**. Report 194 named none, so its implicit exhaustiveness carried no weight.

The taxonomy used here is **Galluzzi et al., "Consensus guidelines for the definition, detection
and interpretation of immunogenic cell death," *J Immunother Cancer* 2020 (PMID 32209603)** — the
consensus that defines ecto-calreticulin exposure as the first hallmark of the cell death this
programme's marking operator depends on.

Against it the claim is false. **PMID 22814852** (Menger et al., *Sci Transl Med* 2012) identifies
**cardiac glycosides** as "exceptionally efficient inducers of immunogenic cell death," acting
through plasma-membrane Na⁺/K⁺-ATPase inhibition, and reports that digoxin given during
chemotherapy improved overall survival in four human cancer cohorts. A cardiac glycoside has no
acoustic cap, no field geometry and no illumination depth either.

## Exposure first — and this one passes

Report 195's lesson was that exposure is priced before mechanism. Digoxin is `CHEMBL1751`.

| quantity | measured value |
| --- | --- |
| Ki, isolated human Na⁺/K⁺-ATPase | 42.8, 58.0, 58.7 nM (three records) |
| IC50, human K562 leukaemia, XTT | **28.2 nM** |
| Potency, human lymphoblastoid viability | 63.1 nM |
| IC50 range, human carcinoma lines | 10–100 nM |
| **canine serum, 14 dogs, no ECG toxicity** | **1.3–12.5 ng/mL** (PMID 7241379) |

The last row is the datum report 195 said did not exist for its candidate: **a measured canine
exposure, in dogs, with a toxicity endpoint attached.** At 780.95 g/mol, 12.5 ng/mL is
**16.01 nM** total. Against 28.2 nM that is **1.76-fold short before anything else is applied** —
against Yoda1's 41- to 410-fold, three orders of magnitude closer.

## Then the barrier, which report 195 never reached

Report 195's refusal landed in plasma, so the sanctuary barrier stayed unpriced. This one does
not stay unpriced.

**PMID 31119823** (Ouyang, Dong & Ubogu, *J Peripher Nerv Syst* 2019) characterised 25 junctional,
transporter, membrane and cytoskeletal proteins **in situ** across **four histologically normal
adult human sural nerves**, scoring a protein present only when it appeared in **at least 90% of
endoneurial microvessels**, and found that **P-glycoprotein (ABCB1) and SLC1A1 are expressed by
endoneurial endothelium and by nothing else in the nerve** — restricted expression, not incidental.

The blood–nerve barrier that reports 192 and 193 placed L6's residue behind is therefore
*partly defined by* the efflux transporter. And digoxin is that transporter's substrate by genetic
demonstration, not inference: **PMID 9108099** (Schinkel et al., *PNAS* 1997) reports that
mdr1a/1b-null mice show "increased brain penetration and reduced elimination of digoxin."

Report 175's `KPUU_SWEEP` is reused unchanged — its strong-substrate end is 0.02 — and the plasma
free fraction is swept over 0.1–1.0, a grid that deliberately includes the unphysical 1.0 **so the
bracket can admit**.

| corner | compartment free | shortfall vs 28.2 nM |
| --- | --- | --- |
| fu 1.0, Kp,uu 1.0 — *every axis favourable* | 16.01 nM | **1.76×** |
| fu 0.5, Kp,uu 1.0 | 8.00 nM | 3.52× |
| fu 1.0, Kp,uu 0.02 — *the measured barrier* | 0.32 nM | **88.09×** |
| fu 0.1, Kp,uu 0.02 | 0.032 nM | 880.91× |

**Fifteen corners. None meets the requirement.** Three Kp,uu sweeps of 2002 samples each are all
**ROBUSTLY_OPEN at 0.0000**.

The requirement priced is a *cytotoxic* IC50, and the marking requirement is strictly above it: a
concentration that does not kill the cell certainly does not expose calreticulin on a given
fraction of cells. The refusal is conservative in the right direction.

## What the enumeration actually bought: a four-term conjunction

The two refutations fail at **different steps**. Yoda1 fails in plasma. Digoxin passes plasma
within single-digit fold and fails at the barrier. Seen together, the requirement on an uncapped
marking node is a conjunction of four terms, not one:

| # | requirement | established by | ultrasound | Piezo1 agonist | cardiac glycoside |
| --- | --- | --- | --- | --- | --- |
| 1 | uncapped mechanism — no radiation, acoustic or optical dose budget | report 194 | ✗ | ✓ | ✓ |
| 2 | plasma free concentration ≥ marking concentration | report 195 | ✓ | ✗ | ✓ |
| 3 | not a P-glycoprotein substrate at the blood–nerve barrier | **this report** | ✓ | unmeasured | ✗ |
| 4 | a measured marked fraction ≥ 0.3059 | report 194, measured by report 190 | ✗ | unmeasured | unmeasured |

**No candidate satisfies more than two.** Term 4 is unmeasured for every pharmacological candidate
in any species.

Eighty-six reports have tested these terms one at a time. That is why each produced a refutation at
a different step and none produced a closure.

## The exit that is already closed

Term 3 has an obvious exit — a biologic is not effluxed — and this platform already walked it.
Report 125 put the L6 question to **dCelyvir**: canine mesenchymal stem cells carrying the
oncolytic adenovirus ICOCAV17, simultaneously a trafficking effector and a replicating agent, and
the only arm anywhere here with **measured canine intraparenchymal delivery**. Report 125 found it
**OPEN on four independent grounds**, and term 4 binds it too.

So widening the class does not hand the sequence an unexplored route. It tells it which term to go
and measure.

## What would settle it

A cardiac glycoside congener that is not a P-glycoprotein substrate — the non-small-molecule route
being already priced and open — together with the one number no member of the class has in any
species: **a measured ecto-calreticulin-positive fraction at a concentration the compartment
actually sees.**

Congeners were not priced here. Digitoxin, ouabain, oleandrin and bufalin differ in potency and in
transporter handling; this report prices the one with the canine exposure datum, not the best one.

## An endpoint-class hazard, flagged rather than discovered later

The canine ceiling is an **acute** endpoint. PMID 7241379 observed electrocardiograms for ten
minutes after graded d.c. shocks, repeated at two and twenty-four hours. "No electrocardiographic
signs of digitalis toxicity" over that window is **not** a chronic tolerated exposure, and report
194's schedule asks for months. This is the same endpoint-class defect report 193 found after the
fact in the TBI budget; it is named here before it is relied on.

## What this does not establish

Eight limits in `what_the_taxonomy_check_does_not_establish()`. In summary: the taxonomy is named
but not exhausted, so "at least two members" is established and "exactly these members" is not; the
canine ceiling is acute; the free fraction and Kp,uu are both swept, neither measured for digoxin;
canine blood–nerve-barrier transporter expression is unmeasured and nothing is transferred to stand
in for it; the requirement is a human cytotoxic IC50, not a canine marked fraction; no congener was
priced; and nothing here measures ecto-calreticulin at all.

## Governance

- Claim grade **TRANSFERRED**, scope `stratum`, fraction 0.75 — report 193's disseminated stratum.
  Transfer direction stated: human and mouse potency, human barrier composition and mouse
  transporter genetics into a canine compartment whose own transporter expression is unmeasured.
- `route_moved: False`. `program_closure_summary()` returns 9 closed, `('L6',)` partial, `()` open,
  verdict **NOT DURABLE**.
- Report 194 is corrected in its completeness claim only. Its 0.3059 requirement stands.
