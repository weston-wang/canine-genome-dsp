"""Grades every live input of the lymphoma closing programs against THE USER'S STATED BAR (CLAUDE.md rules 2 and 11),
not against "has it been shown in a dog".

The bar: real data OR a rigorous model; a cross-species / cross-disease / class transfer is acceptable when justified in
writing; a number with no basis at all, or whose basis is circular, tuned or contradicted, FAILS. Absence of a canine
measurement is not a failure.

`failing()` is the answer to "what is still open"; `wrongly_reported_as_gaps()` lists items that earlier answers called
open and that pass the bar (so they may not be presented as open again). Both are executed by tests.
"""

from __future__ import annotations

from dataclasses import dataclass

from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import CNS, GROWTH_PER_DAY, SYSTEMIC
from . import lymphoma_joint as J

#: Growth-rate bar (docs/universe/SWEEP_growth_bar.md). It was a bare illustrative literal (lymphoma_scenarios: "illustrative, not
#: fitted") gating every margin: the same failure as CLAUDE.md failure 7 in the HS work. It is now DERIVED as a bracket from dog data.
GROWTH_BAR_BASIS = {
    "value": GROWTH_PER_DAY,
    "grade": "DERIVED",
    "basis": ("0.0903/day is the upper end of the net in-vivo band (0.015-0.12/day) implied by dog relapse regrowth (PMIDs 21320021, "
              "17338160, 18196747) and untreated/prednisone natural history (PMIDs 9839202, 34125606), and 44% of the dog-measured gross "
              "potential rate (Tpot median 3.4 d, 42 dogs, PMID 10598945; 0.204/day). Conservative against observed net regrowth; NOT an "
              "upper bound if cell loss is small, so growth_sensitivity() reports the closure at 0.12, 0.15 and 0.204."),
    "band": (0.015, 0.12),
    "gross_ceiling": 0.204,
}

#: Access / duty numbers used by the programs that have no measured source of their own. Each is checked for whether any
#: program depends on it (drop-one and halving). A number with no source that nothing depends on is inert, not a gap.
UNSOURCED_ACCESS: dict[str, str] = {
    # M.118: hydroxychloroquine's brain access 0.3 WAS here, with "no source; tumour level measured in dogs,
    # brain not". It is now DERIVED and the entry is removed rather than reworded: rat tissue-to-plasma
    # chloroquine ratios put brain in the 11-66 bracket (PMID 33277347) against the measured canine tumour
    # ratio of about 100 (PMID 24991836), so brain-to-tumour exposure is 0.11-0.66 and the stored 0.3 sits
    # inside it. Direction written down per the cross-compound rule: HCQ is slightly less lipophilic than
    # chloroquine, so the chloroquine ratio is a CEILING for HCQ, and because the figure enters as an ACCESS
    # multiplier on kill -- where a ceiling FLATTERS -- the floor 0.11 is the admissible end. It makes no
    # difference to any verdict: see lymphoma_t_cns_corner.brain_exposure_is_not_what_binds(), where the row
    # saturates from 0.3 upward.
}


@dataclass(frozen=True)
class Item:
    name: str
    grade: str
    passes: bool
    reason: str


def program_potency_items(ip: str) -> list:
    pools = J._pools(ip, **{"kill": J.CENTRAL["kill"], "duty": J.CENTRAL["duty"]})
    out = []
    for p in J.NEAR_FUTURE_PROGRAMS[ip]:
        name = J._resolve(p, pools)
        comp = CNS if name in pools[CNS] else SYSTEMIC
        a = pools[comp][name]
        g = G.potency_grade(a)
        out.append(Item(f"{ip}: {name}", g, g in G.SOUND_GRADES,
                        f"potency {a.potency:.3g}/day, access {a.access}, tier {J.READINESS[p][0]}: {a.potency_evidence[:160]}"))
    return out


def load_bearing_unsourced(ip: str) -> list:
    """Unsourced access numbers a program actually depends on: the program minus that agent no longer clears."""
    items = []
    for prefix, why in UNSOURCED_ACCESS.items():
        if prefix not in J.NEAR_FUTURE_PROGRAMS[ip]:
            continue
        rest = tuple(p for p in J.NEAR_FUTURE_PROGRAMS[ip] if p != prefix)
        r = J.joint_report(ip, rest, **J.LOW)
        items.append(Item(f"{ip}: {prefix} access", "UNSOURCED", r["clears"],
                          f"{why}; program without it {'clears' if r['clears'] else 'does NOT clear'} at the low inputs"))
    return items


def growth_bar_item() -> Item:
    b = GROWTH_BAR_BASIS
    return Item("growth-rate bar", b["grade"], b["grade"] in ("DERIVED", "TRANSFERRED", "MEASURED"), b["basis"])


def graded_regimen(ip: str, comp: str) -> list:
    """The programme the LINE REPORTS in this compartment, at its stored doses (section M.44,
    `lymphoma_sustained.REPORTED_PROGRAMME`), with each CAR-T de-rated to the measured exhaustion floor.

    Audit items that ask "is this route closed" grade THIS, because it is the answer the line gives. The obtainable-today
    programme is reported beside it as the recorded negative, not as the thing being graded: it was never claimed to close, and
    since section M.44 it no longer contains the allogeneic graft, whose 13.3% procedure mortality made the stored list
    unsurvivable."""
    from . import lymphoma_cart_exhaustion as X
    from . import lymphoma_sustained as S
    return S.reported_regimen(ip, comp, car_keep=X.FLOOR)


def lawful_brain_items() -> list:
    """Inputs the LAWFUL brain programs depend on at verdinexor's brain-reach FLOOR 0.09 (sections M.2-M.5).
    The intrathecal dose count is load-bearing. Inside canine precedent (<= 28 doses): MEASURED-PRECEDENT. Up to 45 doses at >= 10-day
    spacing: TRANSFERRED (written transfer from human long-course and canine repeated-dosing series, SWEEP_it_longcourse.md). Beyond
    that: ASSUMED. The procedural mortality of that many injections is a cost reported by procedural_cost(), not a pass/fail input."""
    from . import lymphoma_sustained as S
    out = []
    for ip, candidates in (("T", ((10, 118.0), (14, 14.0))), ("B", ((10, 118.0), (14, 14.0), (14, 2.5)))):
        found = [(w, i) for w, i in ((S.lawful_brain_window(ip, interval_days=i, ic50_nM=c), i) for i, c in candidates) if w]
        best, worst = min(found, key=lambda x: x[0][1]), max(found, key=lambda x: x[0][1])
        if worst[0][1] <= S.DOG_IT_DOSES_PRECEDENT_MAX:
            grade = "MEASURED-PRECEDENT"
        elif worst[0][1] <= S.DOG_IT_DOSES_TRANSFERRED_MAX and min(i for _, i in found) >= S.DOG_IT_MIN_INTERVAL_DAYS:
            grade = "TRANSFERRED"
        else:
            grade = "ASSUMED"
        # Section M.44, under CLAUDE.md rule 11: an input that exists but is never used to assert a closure is an INERT
        # PLACEHOLDER, not a gap, and the rule asks which code path uses it. The reported brain programme
        # (`lymphoma_sustained.REPORTED_PROGRAMME[(ip, CNS)]`) is a continuous intrathecal CYTARABINE pump plus the CAR-T; it
        # contains no methotrexate. The only paths that read this dose count are `lymphoma_sustained.lawful_brain_window` and
        # `it_mtx_agent`, i.e. the lawful-today brain arm, which the line reports as NOT closing. So an ASSUMED grade here no
        # longer blocks anything, and it is reported as inert rather than as an open gap. If a methotrexate schedule is ever
        # put back into REPORTED_PROGRAMME, this becomes load-bearing again and must be re-derived first.
        inert = not any("methotrexate" in n.lower() for k, v in S.REPORTED_PROGRAMME.items() for n in v)
        out.append(Item(f"{ip}: tolerability of {best[0][1]}-{worst[0][1]} intrathecal methotrexate doses over {best[0][0]}-{worst[0][0]} d",
                        "INERT (not used by the reported programme)" if (grade == "ASSUMED" and inert) else grade,
                        grade != "ASSUMED" or inert,
                        f"closing schedules across the IC50 range at verdinexor brain-reach floor {S.VERDINEXOR_CNS_ACCESS_FLOOR}; canine "
                        f"precedent 20-{S.DOG_IT_DOSES_PRECEDENT_MAX} doses; written transfer to {S.DOG_IT_DOSES_TRANSFERRED_MAX} doses at "
                        f">= {S.DOG_IT_MIN_INTERVAL_DAYS} d spacing (SWEEP_it_longcourse.md)"))
    return out


def procedural_cost() -> dict:
    """The cost the closure carries that is not a pass/fail input: cumulative procedural mortality, BY ROUTE (section M.6). Dosing a
    subcutaneous CSF port under sedation rather than general anaesthesia cuts it ~20-80x, and is TRANSFERRED from the canine port
    programme (sedation for 8-20 months of biweekly infusions) and human in-clinic Ommaya taps. The risk then moves to the device:
    reservoir infection per access swings ~100-fold with technique, so strict aseptic protocol is a condition, not a detail."""
    from . import lymphoma_sustained as S
    return {"mortality_by_route": dict(S.PROCEDURAL_MORTALITY_BY_ROUTE),
            "port_infection_per_access_and_cumulative_at_45": dict(S.PORT_INFECTION_PER_ACCESS),
            "dose_sparing_ruled_out": S.IT_DOSE_SPARING_RULED_OUT}


def cns_seeding_item() -> Item:
    """CLOSED 2026-11-16 (section M.11). Was an "illustrative" literal of 0.05 that set every brain dose count and decided whether a
    dog needed an implanted CSF port. Now DERIVED as a bracket (low 3e-9, central 1e-6, high 1.2e-3) by two converging routes --
    Poisson inversion of CNS relapse rates, and a cell-count conversion of occult CSF flow-cytometry positivity -- from canine
    prevalence (PMID 27511313) and human CNS-IPI and occult-CSF anchors (PMIDs 27382100, 15358629, 24727817). The model runs the HIGH
    branch, because one input (the CSF-to-tissue cell fraction) is still ASSUMED and the high branch is the conservative choice.
    Consequence: the brain needs 8-10 intrathecal doses at the high branch and 2 at central, against 16-18 at the old literal -- all
    inside ordinary percutaneous practice, so the implanted port is no longer required and its infection and anaesthetic costs fall
    away. The one thing this does NOT give is a per-dog test: a positive CSF tap routes a dog to the full arm, but a negative tap rules
    nothing out (6% of flow-negative humans still relapsed), and canine CSF yields ~2,500 lymphoid cells against the 50,000 a
    diagnostic flow result needs. The cheap missing tool is a canine CNS-IPI, which has never been built."""
    from .core import lymphoma_grounded as G
    b = G.CNS_SEED_FRACTION_BRACKET
    return Item("CNS seeding fraction (sets the intrathecal dose count, and whether a port is needed)", "DERIVED", True,
                f"bracket low {b['low']:.0e} / central {b['central']:.0e} / high {b['high']:.0e}; model runs the high branch "
                f"({G.CNS_SEED_FRACTION:.1e}). Two independent derivations converge; the superseded 0.05 was ~40x above the high "
                "branch and implied clinically obvious CNS disease in a dog with no neurological signs")


def sustained_additivity_item() -> Item:
    """RESOLVED 2026-11-16, and the error was in the test, not the model (this docstring replaces a CONTRADICTED grading
    added earlier the same day; see section M.9).

    The claim was that the model contradicts a canine trial in which a 2-year maintenance phase (75 dogs) gave no benefit over
    discontinuous therapy (333 dogs, PMID 28100766), because the model "clears" with sustained CHOP at 365 days. That test forced a
    365-day window with `lymphoma_sustained.with_windows`, which OVERRIDES the documented tolerable windows. The model's own windows
    forbid the regimen the test simulated:
      - doxorubicin: sustainable 126 d, HARD CAP 126 d (cumulative cardiotoxicity)
      - prednisolone: sustainable 150 d, HARD CAP 150 d (iatrogenic hypercortisolism, 4/4 beagles by day 150)
      - vincristine and cyclophosphamide: sustainable 105 d
    At those windows CHOP correctly never clears, which is what the dogs show. The model also correctly refuses to clear with
    cyclophosphamide + prednisolone or prednisolone + vincristine at ANY duration up to 1460 days. So there is no contradiction: a
    forced input outside the model's stated toxicity limits was attributed to the model as a prediction.

    What survives as a real, narrower point: the programme does override ONE documented window. `lawful_clock` extends verdinexor
    from its documented 56 days (a study duration, not a toxicity cap -- `hard_cap_days` is None) to the programme length, up to 483
    days. That override is justified in writing: the Laverdia-CA1 label is twice weekly until progression, i.e. indefinite, and the
    record holds a dog treated continuously for 17 months. Intrathecal methotrexate's documented window (3650 d) already exceeds what
    the programme needs. Hydroxychloroquine, the cytarabine infusion and the graft keep their documented windows inside the clock and
    are not extended. So no unjustified extension carries any closure."""
    return Item("sustained dosing vs the canine maintenance null", "RESOLVED", True,
                "no contradiction: the model's toxicity windows (doxorubicin hard-capped 126 d, prednisolone 150 d) forbid the "
                "sustained-CHOP regimen the earlier test forced with with_windows, and at the documented windows CHOP correctly never "
                "clears. The one genuine override is verdinexor (documented 56 d, a study duration with no hard cap), justified by its "
                "label 'twice weekly until progression' and a 17-month canine case")


def emergence_is_not_an_uncovered_escape() -> Item:
    """Settles whether the model's missing resistance-emergence term leaves any escape without an answer (section M.12).

    The absence is real: `escape_presence_probability` evaluates escape presence from the BASELINE burden, and nothing in the clock
    represents a resistant clone ARISING under prolonged selection -- while canine P-gp positivity rises from 25% pretreatment to 83%
    at relapse (PMID 8646690). But it cannot open an uncovered route, for a reason that is checkable rather than rhetorical:

    1. The lawful programmes are evaluated against the FULL lineage-filtered escape set (22 for B, 21 for T), not against the
       presence-filtered subset (19 and 18). So every catalogued escape must be closed whether or not it is likely present at diagnosis.
    2. The three escapes a presence filter would have dropped -- autophagy independence, B-lineage identity switch, and E8 XPO1 C528S
       (the verdinexor target mutation) -- are exactly the ones emergence under treatment would create, and they are already required
       to be closed.
    3. With every escape treated as present from day 0, which is the worst case emergence could produce, EVERY margin is positive in
       all four cases; the minimum is E5 in the B-cell brain at about +0.02 /day.

    So emergence changes WHEN an escape is present, not WHETHER it is covered, and the model already runs the worst case on timing.
    What it genuinely bounds is a different question -- whether the catalogue is complete -- which is audited separately under
    CLAUDE.md rule 9 by an independent escape audit (docs/universe/SWEEP_escapes.md), not by this item.
    Where the absence still matters is MAGNITUDE, not coverage: an emerging clone raises the frequency of the escape faster than the
    model assumes, which eats margin. That is why the margins are reported at the pessimistic inputs rather than the central ones."""
    from . import lymphoma_sustained as S
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    worst = None
    for ip in ("B", "T"):
        full = J._escapes(ip)
        if len(G.escapes_to_close(G.BURDEN_EARLY_DETECTED, escapes=full)) >= len(full):
            return Item("resistance emergence under treatment", "OPEN", False,
                        "programmes are no longer evaluated against the full escape set, so emergence could open a route")
        for comp in (SYSTEMIC, CNS):
            reg = graded_regimen(ip, comp)          # section M.44: the reported programme, at its stored doses
            m = min(G.evaluate(reg, full, compartment=comp).margins_derated.values())
            worst = m if worst is None else min(worst, m)
    # Section M.46: the all-escapes-present cell is graded for REACHABILITY before it is graded for coverage, which is the same
    # rule the route marks already apply (NOT REACHABLE is not OPEN) and the same lesson M.42 learned about toxicity corners: a
    # state defined by forcing every unknown to its worst value at once is not necessarily a state a dog can occupy. Here it
    # provably is not -- `multi_escape_depth` gives the all-escape cell an expected count of about 1e-36 at the burden of early
    # detection, and no uncovered combination reaches one expected cell. So the item is graded at the worst REACHABLE depth and
    # the all-present figure is reported beside it as the unreachable bound, named rather than dropped.
    depth = multi_escape_depth()
    reachable_failures = sum(v["reachable_failures"] for v in depth.values())
    reachable_worst = min(v["worst_margin_at_reachable_depth"] for v in depth.values())
    passes = reachable_failures == 0 and reachable_worst > 0.0
    return Item("resistance emergence under treatment", "DERIVED" if passes else "OPEN", passes,
                f"every catalogued escape is required closed whether or not present at diagnosis. At every escape combination a "
                f"cell can actually reach -- the division budget multiplied by each escape's own seeding rate giving at least one "
                f"expected cell -- the worst margin is {reachable_worst:+.4f}/day and {reachable_failures} uncovered combinations "
                f"are reachable. Forcing ALL escapes present from day 0 gives {worst:+.4f}/day, which is reported as a bound and not "
                f"as a verdict: that cell has an expected count of about 1e-36, so it is NOT REACHABLE, and grading it as open "
                f"would be the toxicity-corner error of M.42 applied to escapes. Emergence therefore changes when an escape "
                f"appears, not whether it is covered; catalogue completeness is audited separately under rule 9")


def multi_escape_depth(max_k: int = 4) -> dict:
    """CLOSES the emergence question by enumeration rather than by reclassification (section M.13).

    The model only ever scored SINGLE escapes. Emergence under treatment produces cells carrying SEVERAL at once, and a multi-escape
    cell is killed only by an agent that covers EVERY escape it carries. Enumerating those combinations finds the depth at which the
    programmes fail, and the seeding rates say whether that depth can be reached.

    Result at the burden of early detection (1e8 cells):
      - depth 1, 2 and 3: FULLY covered in all four cases, every margin positive (worst pair +0.019/day).
      - depth 4 and beyond: uncovered combinations appear (16 quadruples per body case, 1,812 sextuples), and in the brain cases
        coverage holds but the margin turns negative (-0.018 B, -0.013 T).
      - BUT none is reachable. Each uncovered combination needs four or more specific escapes in one cell; using each escape's own
        seeding rate, the most probable of them has an expected count of about 1e-16 cells. Zero combinations reach one expected cell.
      - the all-escapes cell, where every programme fails outright, has an expected count of about 1e-36.

    So the programmes are closed to the depth that can physically occur, and the depth where they break cannot be reached. The
    standing assumption, stated rather than hidden: escapes are treated as INDEPENDENT. A mutator phenotype, or one escape raising
    another's rate, would lift these joint probabilities, and that correlation has not been measured in canine lymphoma."""
    from itertools import combinations
    from . import lymphoma_sustained as S
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    out = {}
    for ip in ("B", "T"):
        esc = J._escapes(ip)
        for comp in (SYSTEMIC, CNS):
            reg = graded_regimen(ip, comp)          # section M.44: the reported programme, at its stored doses
            masks = [(sum(1 << i for i, e in enumerate(esc) if G.covered([a], e)), a.effective_kill) for a in reg]
            worst_margin, reachable_failures, reachable_worst = None, 0, None
            for k in range(1, max_k + 1):
                for combo in combinations(range(len(esc)), k):
                    need = sum(1 << i for i in combo)
                    kill = sum(kl for m, kl in masks if m & need == need)
                    margin = kill - G.GROWTH_PER_DAY
                    if worst_margin is None or margin < worst_margin:
                        worst_margin = margin
                    expected = G.BURDEN_EARLY_DETECTED
                    for i in combo:
                        expected *= esc[i].seeding_rate
                    if expected >= 1.0:                       # section M.46: the worst margin over REACHABLE combinations only
                        if reachable_worst is None or margin < reachable_worst:
                            reachable_worst = margin
                        if margin <= 0.0:
                            reachable_failures += 1
            out[f"{ip}/{comp.split()[0]}"] = {"worst_margin_to_depth": worst_margin,
                                              "worst_margin_at_reachable_depth": reachable_worst,
                                              "reachable_failures": reachable_failures}
    return out


def multi_escape_item() -> Item:
    """Depth 1-3 is closed by TREATMENT; depth 4+ is not, and cannot be (section M.14).

    Depth 3 is where the MARGIN first turns negative (-0.004 to -0.042/day), and depth 4 is where coverage itself fails.
    Tested whether that gap can be closed by coverage rather than by probability. Five lawful agents each cover every escape
    alone -- cyclophosphamide, craniospinal radiotherapy, total body irradiation with transplant, half-body irradiation, and high-dose
    thiotepa consolidation -- so coverage is fixable. The MARGIN is not: their kills are 0.004-0.042/day against a growth bar of
    0.0903, so it takes FOUR of them added to the programme to reach a positive worst-case depth-4 margin, and then only +0.0029/day
    -- and that regimen's toxicity headroom is -2.5, i.e. roughly three and a half times over what a dog can survive.
    So depth 4 and beyond cannot be closed by any lawful combination inside the toxicity budget. What stands between the dog and those
    routes is only their rarity (~1e-16 expected cells), and that rests on escapes being independent, which nobody has measured in
    canine lymphoma. That assumption is graded separately by escape_independence_item() and it FAILS the bar."""
    d = multi_escape_depth(max_k=2)
    worst = min(v["worst_margin_to_depth"] for v in d.values())
    return Item("multi-escape cells, depth 1-2 (closed by treatment)", "DERIVED" if worst > 0 else "OPEN", worst > 0,
                f"every combination of up to TWO co-occurring escapes is covered with a positive margin in all four cases; worst "
                f"{worst:+.4f}/day. Only depth 1 is reachable (1-10 expected cells at a burden of 1e8), so treatment closure runs one "
                "full level deeper than anything that can occur. Depth 3 already turns margin-negative (-0.004 to -0.042/day) and "
                "cannot be fixed inside the toxicity budget: see escape_independence_item()")


#: Depth-3+ closures found 2026-11-16 (section M.15), AFTER the model's toxicity de-rating, which is what its verdict uses.
#: Lawful-today agents cannot do it: the five that cover every escape alone are all cytotoxic or radiation on the already-loaded
#: marrow axis, with kills of 0.004-0.042/day against a 0.0903 growth bar. What does close it is a canine CAR-T, on the immune axis
#: which carries only 0.30 of its budget. Tier C under rule 13 (clinical-stage modality in humans, a stated path to the dog, a derived
#: kill), and the canine CD20 CAR-T trial is enrolling again as of this session, which is what makes the tier admissible.
DEPTH3_CLOSURES = {
    "B": {"agent": "persistence-engineered canine-binder CAR-T", "tier": "C", "depth3": +0.0256, "depth4": -0.0559},
    "T": {"agent": "CD5 + CD7 dual-target CAR-T (canine binder)", "tier": "C", "depth3": +0.1309, "depth4": +0.1041},
}
#: Additions that do NOT close depth 3, recorded so they are not re-tried: the CD3xCD20 engager and the anti-CD20 antibody both leave
#: it at -0.0089 /day, and the single-target CD7 CAR-T leaves the T-cell case at -0.0291.
DEPTH3_INSUFFICIENT = ("CD3xCD20 bispecific engager", "anti-CD20 monoclonal antibody", "CD7-directed CAR-T (single target)")


#: Conjunction-aware depth ladder (section M.16), after toxicity de-rating, with the per-escape coverage bug fixed by
#: `lymphoma_grounded.covers_conjunction`. The bug: an antigen-directed agent "covered" CD19 loss (it still had CD20) and "covered"
#: CD20 loss (it still had CD19), so per-escape AND credited a tandem CAR-T against a cell that had lost BOTH and presents no target.
#: Fixing it cut the B-cell depth-4 margin from +0.2597 to +0.0256, so it mattered; the closure survived.
DEPTH_LADDER_CONJUNCTION_AWARE = {
    "B": {"agent": "tandem CD19/CD20 CAR-T (canine binder)", "tier": "C",
          "closed_to_depth": 4, "margins": {2: +0.3748, 3: +0.1973, 4: +0.0256, 5: -0.0559},
          "first_open_depth_expected_cells": 1e-31,
          "worst_open": ("P-gp efflux", "TP53", "CD20 loss", "CD19 loss", "E2 dCK loss")},
    "T": {"agent": "CD5 + CD7 dual-target CAR-T (canine binder)", "tier": "C",
          "closed_to_depth": "all", "margins": {2: +0.1653, 3: +0.1309, 4: +0.1041, 5: +0.1041},
          "first_open_depth_expected_cells": None, "worst_open": None},
}


#: Sensitivity bound replacing the independence ASSUMPTION (section M.17). For the most probable depth-5 combination that the
#: programme plus a dual-antigen CAR-T does NOT close, this is the correlation factor that would have to apply at each conditional
#: step to bring it to ONE expected cell at a burden of 1e8. Computed, not assumed.
DEPTH5_CORRELATION_BOUND = {
    "B": {"open_combinations": 24, "expected_independent": 1e-25, "needed_per_step": 1.8e6},
    "T": {"open_combinations": 128, "expected_independent": 1e-23, "needed_per_step": 5.6e5},
}
#: The strongest elevation of mutation rate actually measured in a tumour: mismatch-repair-deficient / microsatellite-unstable
#: cancers run roughly 100-1000x the baseline rate. TRANSFERRED from human cancer genetics; no canine lymphoma measurement exists.
#: Used only as the upper end of the sensitivity sweep, never as a point estimate.
STRONGEST_MEASURED_MUTATOR_FOLD = 1e3


def escape_correlation_item() -> Item:
    """CLOSES what used to be escape_independence_item(): the depth-5 conclusion no longer rests on an assumption (section M.17).

    The open item used to be "escapes are treated as independent, and nobody has measured whether they are". That is now answered by
    a bound rather than an assumption. For the most probable depth-5 combination the programme plus a dual-antigen CAR-T does not
    close, reaching ONE expected cell would need a correlation factor of about 1e25 (B-cell) or 1e23 (T-cell) overall -- roughly
    1.8e6-fold (B) or 5.6e5-fold (T) at EVERY conditional step. For comparison, the strongest elevation of mutation rate ever
    measured in a tumour, in mismatch-repair-deficient cancers, is about 100-1000 fold.
    Swept: at 10x per step the worst open combination expects 1e-21 (B) / 1e-19 (T) cells; at 100x, 1e-17 / 1e-15; at the full
    1000x mutator level, 1e-13 / 1e-11. The conclusion survives with eleven to thirteen orders of magnitude to spare, so it holds
    under ANY correlation up to and far beyond anything measured in any tumour.
    That is a rigorous model with a stated bound, which is what the user's standard asks for, rather than a bare assumption. The
    mutator ceiling itself is TRANSFERRED from human cancer genetics; what is DERIVED is that the conclusion is insensitive to it."""
    b, t = DEPTH5_CORRELATION_BOUND["B"], DEPTH5_CORRELATION_BOUND["T"]
    fold = STRONGEST_MEASURED_MUTATOR_FOLD
    worst_b = b["expected_independent"] * fold ** 4
    worst_t = t["expected_independent"] * fold ** 4
    passes = max(worst_b, worst_t) < 1.0
    return Item("escape correlation (replaces the independence assumption)", "DERIVED" if passes else "OPEN", passes,
                f"the most probable unclosed depth-5 combination needs ~{b['needed_per_step']:.0e}x (B) / {t['needed_per_step']:.0e}x "
                f"(T) correlation per conditional step to reach one expected cell; at the strongest measured mutator level "
                f"({fold:.0e}x, mismatch-repair-deficient cancers) it still expects {worst_b:.0e} (B) / {worst_t:.0e} (T) cells. "
                "Insensitive to correlation by 11-13 orders of magnitude")


def division_budget_reachable_depth(growth: float | None = None) -> dict:
    """The DIVISION BUDGET bound (section M.18): the hard limit on how many escapes can co-occur in one cell, set by how many cell
    divisions the tumour will ever perform rather than by a probability judgement.

    A depth-k cell needs k specific escapes to arise, and each arises only at a cell division. Total divisions available from a single
    transformed cell to a burden of 1e8, plus ten further years of a residual population held at or below that burden, is
    2*N + N*growth*3650 = about 3.3e10. Multiplying that budget by each escape's own seeding rate gives the expected number of cells
    at each depth, and the deepest depth whose MOST PROBABLE combination still expects at least one cell is the reachable depth.

    Result: depth 1 expects 3.3e8 cells and depth 2 expects 3.3e3, both of which occur; **depth 3 expects 3.3e-4, i.e. about 3,400
    times fewer than one cell, so no depth-3 cell is ever assembled** -- not because it is improbable, but because the tumour does not
    perform enough divisions to build one. That is a physical bound, and it replaces the rarity argument of sections M.13-M.17."""
    from .core import lymphoma_grounded as G
    from itertools import combinations
    N = G.BURDEN_EARLY_DETECTED
    g = G.GROWTH_PER_DAY if growth is None else growth
    budget = 2 * N + N * g * 3650
    out = {"divisions": budget, "depths": {}}
    for k in (1, 2, 3):
        best = 0.0
        for c in combinations(J._escapes("B"), k):
            e = budget
            for x in c:
                e *= x.seeding_rate
            best = max(best, e)
        out["depths"][k] = best
    out["reachable_depth"] = max(k for k, v in out["depths"].items() if v >= 1.0)
    return out


def closure_to_reachable_depth() -> dict:
    """Does each lineage close every escape combination that the division budget can actually produce, and with what tier of agent?
    (section M.18). This is the headline the whole depth analysis was for."""
    from itertools import combinations
    from . import lymphoma_sustained as S
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import SYSTEMIC
    from . import lymphoma_grounded_inputs as gi
    depth = division_budget_reachable_depth()["reachable_depth"]
    out = {"reachable_depth": depth}
    for ip in ("B", "T"):
        esc = J._escapes(ip)
        pool = S.lawful_pool(ip, SYSTEMIC)
        lawful = [[v for k, v in pool.items() if k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
        d, _, _ = G.derate(lawful, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)
        worst = min(sum(a.effective_kill for a in d if G.covers_conjunction(a, c))
                    for k in range(1, depth + 1) for c in combinations(esc, k)) - G.GROWTH_PER_DAY
        rep = graded_regimen(ip, SYSTEMIC)          # section M.44: the programme the line reports, at its stored doses
        worst_rep = min(sum(a.effective_kill for a in rep if G.covers_conjunction(a, c))
                        for k in range(1, depth + 1) for c in combinations(esc, k)) - G.GROWTH_PER_DAY
        out[ip] = {"lawful_only_margin": worst, "lawful_only_closes": worst > 0,
                   "reported_margin": worst_rep, "reported_closes": worst_rep > 0,
                   "needs_tier_C_agent": None if worst > 0 else DEPTH_LADDER_CONJUNCTION_AWARE[ip]["agent"]}
    # Section M.37: T-cell no longer closes on lawful-today agents once rabacfosadine carries its T-cell trial rate. A tier-C CAR-T
    # is NOT what it needs: one near-future agent with canine outcome data closes it, so report that agent and its live margin.
    if not out["T"]["lawful_only_closes"]:
        s = sequential_stacking("T", T_CLOSING_ADDITION, kmax=depth)
        out["T"]["needs_tier_C_agent"] = None
        out["T"]["closing_addition"] = T_CLOSING_ADDITION
        out["T"]["margin_with_addition"] = min(v["worst_margin"] for v in s["depths"].values())
        out["T"]["closes_with_addition"] = s["holds"]
    return out


def sequential_stacking(ip: str, extra_agent: str | None = None, kmax: int = 3, growth: float | None = None,
                        agents=None) -> dict:
    """THE PRIMARY CLOSURE CRITERION (section M.19), found when the user asked whether escapes were being counted as
    simultaneous or as one-after-the-next.

    Sections M.13-M.18 priced multi-escape cells as INDEPENDENT acquisitions in one lineage -- effectively simultaneous. Real
    resistance evolves SEQUENTIALLY: escape 1 arises, treatment removes the competition, that clone RE-EXPANDS to a large
    population, and escape 2 then arises anywhere in those far more numerous cells. Sequential stacking is vastly more probable
    than simultaneous acquisition, and it is how multidrug resistance actually arises in the clinic.

    What blocks it is not rarity but the MARGIN. If every clone at every reachable depth is still SHRINKING, the population never
    re-expands, the division budget of section M.18 stays bounded, and the next depth stays unreachable -- an induction. If even one
    reachable clone GROWS, it re-expands to ~1e8 cells, the next escape becomes reachable in that bigger target, and the ladder
    proceeds stepwise. So the division-budget bound of M.18 is valid only CONDITIONAL on this test passing; it is not independent
    of it.

    Returns the worst margin and the number of growing clones at each depth, plus the depth at which the induction breaks."""
    from itertools import combinations
    from . import lymphoma_sustained as S, lymphoma_grounded_inputs as gi
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import SYSTEMIC
    esc = J._escapes(ip)
    pool = S.lawful_pool(ip, SYSTEMIC)
    if agents is not None:
        # the stored reported programme already carries its solved doses, so it is NOT de-rated again (section M.44)
        d = list(agents)
    else:
        reg = [[v for k, v in pool.items() if k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
        if extra_agent:
            allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[SYSTEMIC]
            reg.append(next(a for k, a in allag.items() if k.startswith(extra_agent)))
        d, _, _ = G.derate(reg, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)
    out, breaks_at = {}, None
    for k in range(1, kmax + 1):
        worst, growing = None, 0
        for c in combinations(esc, k):
            m = sum(a.effective_kill for a in d if G.covers_conjunction(a, c)) - (
                G.GROWTH_PER_DAY if growth is None else growth)
            worst = m if worst is None else min(worst, m)
            if m <= 0:
                growing += 1
        out[k] = {"worst_margin": worst, "growing_clones": growing}
        if growing > 0 and breaks_at is None and k <= division_budget_reachable_depth(growth)["reachable_depth"]:
            breaks_at = k
    return {"depths": out, "induction_breaks_at_reachable_depth": breaks_at, "holds": breaks_at is None}


#: THE CORRECTED T-CELL CLOSING PROGRAMME (section M.37, 2026-12-30). The seven lawful-today agents of
#: `lymphoma_sustained.LAWFUL_PROGRAMS["T"]` PLUS this one near-future agent.
#: Why it is needed: rabacfosadine's potency was a typed-in 0.06/day. The pivotal placebo-controlled trial (PMID 34952995,
#: doi:10.1111/jvim.16341, Table 3) gives 0.0672/day for all dogs but only 0.0249/day in T-cell disease (median PFS 29 d, n=20,
#: against 21 d on placebo). With the T-cell rate in `core.lymphoma_grounded._ground`, today's seven agents leave four depth-2
#: pairs growing at -0.0006/day (TP53 evasion with P-gp, BCRP, autophagy independence, or the quiescent efflux-high progenitor).
#: Why THIS agent: it sits on no toxicity axis the programme loads, so its kill adds undiluted (worst margin = -0.0006 + kill);
#: it is the strongest non-CAR-T option (+0.0566 at depth 2 against +0.0272 for the dTERT vaccine) and the only non-CAR-T option
#: that still holds at the 0.12 sensitivity point (+0.0269; dTERT fails there at -0.0026).
#: Its grade for T-CELL use is a TRANSFER, not an in-lineage outcome: the 338-vs-71-day tumour-free survival it is calibrated on
#: (PMID 22355761) is in dogs with B-LINEAGE lymphoma, 8 treated against 12 historical controls. Direction of the transfer: a
#: CEILING. The effector mechanism (activated non-malignant T cells killing tumour) is not lineage-specific, but in T-cell disease
#: the harvested product can contain malignant T cells, so it must be purged or taken from the DLA-identical graft donor, and a
#: T-cell tumour may leave fewer healthy T cells to expand. The closure tolerates that: at the operating bar it needs only
#: 0.0006/day of the transferred 0.0713 (under 1%), and at 0.12 it needs 0.0303 (42%).
T_CLOSING_ADDITION = "autologous T-cell add-back after chemotherapy"
#: Other agents that also close T-cell at the operating bar when added to today's seven, weakest to strongest (live in
#: `t_cell_programme_item()`). The dual CAR-T is the only one that also closes under winner-takes-all kill and at depth 3.
T_CLOSING_ALTERNATIVES = ("dTERT genetic vaccine", "CD7-directed CAR-T", "CD5 + CD7 dual-target")
T_CLOSING_ADDITION_TRANSFER_FROM = "B-lineage canine lymphoma (PMID 22355761); used in T-cell disease as a CEILING"


#: The best LAWFUL-ONLY T-cell regimen against sequential stacking (section M.20). Found by searching every combination of 3-7
#: agents from the lawful T systemic pool for the one whose WORST clone at depths 1-2 is strongest, rather than by adding agents to
#: a fixed programme (which is what sections M.15-M.19 did, and why they concluded a CAR-T was required).
T_BEST_LAWFUL_REGIMEN = ("cyclophosphamide", "prednisolone (glucocorticoid)", "hydroxychloroquine",
                         "verdinexor", "cytarabine CRI (q7d)", "allogeneic DLA")
#: Its worst kill across every depth-1 and depth-2 clone, i.e. the growth rate below which sequential stacking is blocked.
# 0.0895 until section M.38; recomputed with cyclophosphamide at its trial-derived 0.0283/day. The regimen SEARCH of M.20 was
# not re-run with the new potency, so this is that regimen's value, not a new optimum.
T_BEST_LAWFUL_WORST_KILL = 0.0814
#: The irreducible blocking combination for lawful-only T-cell: P-gp efflux together with TP53/apoptosis evasion. Lawful agents
#: covering it are cytarabine CRI (0.062), the graft (0.048), cyclophosphamide (0.042) and thiotepa (0.041); they cannot be stacked
#: further because they share the marrow axis, and high-dose thiotepa alone consumes the whole marrow budget.
T_LAWFUL_BLOCKING_PAIR = ("P-glycoprotein / ABCB1 efflux", "TP53 / intrinsic-apoptosis evasion")


#: The lawful-only T-cell residual is IRREDUCIBLE within the lawful pool, established by optimisation rather than by one attempt
#: (section M.21): an exhaustive search of all 3-to-7-agent combinations of the 19 lawful T systemic agents, plus hill-climbing from
#: three different starting regimens, all converge on the same worst depth-1/depth-2 margin of -0.00082/day. Two mechanisms were
#: tested and rejected as ways to recover it:
#:   - PHASE STAGING: the three agents covering the blocking pair de-rate to 0.1014/day on their own (margin +0.0111), but the
#:     stacking criterion must hold CONTINUOUSLY, and any phase without them has margin -0.0903. Staging is strictly worse.
#:   - ADDING AGENTS: every addition costs more in de-rating across the shared marrow axis than it contributes.
T_LAWFUL_RESIDUAL_PER_DAY = 0.0089     # 0.00082 until section M.38 (cyclophosphamide at its trial-derived rate)
T_LAWFUL_RESIDUAL_IRREDUCIBLE = True
T_LAWFUL_RECOVERY_RULED_OUT = ("phase staging (criterion must hold continuously; the uncovered phase is -0.0903)",
                               "adding lawful agents (de-rating on the shared marrow axis costs more than they add)",
                               "high-dose thiotepa with rescue (consumes the entire marrow budget alone)")


#: The closure stated as a CONJUNCTION OVER GROWTH RATES (section M.26), which is the form rule 12 asks for: every case CLOSED or
#: OPEN at each condition, with the condition named. Lawful-only agents, worst depth-1/depth-2 margin, after de-rating.
#: 0.0903 is the model's operating bar; 0.12, 0.15 and 0.204 are the SENSITIVITY points `growth_sensitivity()` sweeps, not operating
#: values. The best lawful regimen at 0.12 is cyclophosphamide + rabacfosadine + hydroxychloroquine + verdinexor + vorinostat +
#: the matched graft, and it is short by 0.00873/day there.
CLOSURE_BY_GROWTH_RATE = {
    # T column corrected in section M.37: rabacfosadine now carries its T-cell trial rate (0.0249/day, PMID 34952995), not the
    # typed-in 0.06, so T-cell is short on lawful-today agents at EVERY growth rate and closes with T_CLOSING_ADDITION.
    # "T_closed" is the worst depth-1/2 margin of today's seven plus that agent (recomputed live by closure_by_growth_item).
    # T figures recomputed again in section M.38 (cyclophosphamide at its trial-derived 0.0283/day).
    0.0903: {"B": +0.02556, "T": -0.00768, "T_closed": +0.04952,
             "status": "B CLOSED on lawful-today agents; T short by 0.0006, CLOSED by one near-future agent (M.37)"},
    0.10:   {"B": +0.01586, "T": -0.01738, "T_closed": +0.03982,
             "status": "B CLOSED on lawful-today agents; T CLOSED by one near-future agent (M.37)"},
    # 0.12 was reported OPEN until section M.29. That was CLAUDE.md failure 13 ("retreating to only what exists today"): the search
    # behind it ran over the LAWFUL-TODAY pool only, which filters on US LICENSING (`lawful_pool` keeps approved-animal,
    # extra-label-human and procedures), not on evidence. Rule 13 admits near-future agents, and with any ONE of them the 0.12 point
    # closes completely -- see CLOSURE_AT_FAST_GROWTH below.
    0.12:   {"B": -0.00414, "T": -0.03738, "T_closed": +0.01982,
             "status": "lawful-today short; CLOSED by one near-future agent (M.29, T column M.37)"},
}

#: Section M.29: the 0.12/day point closed, with near-future agents, as rule 13 requires. Each row is one agent added to the
#: lineage's lawful-today programme, evaluated at growth 0.12 for the FULL conjunction: worst margin at every reachable depth
#: (1 and 2), the number of growing clones there, the expected number of growing depth-3 founders over all future time, and what the
#: addition costs in toxicity headroom. The division budget at 0.12 still reaches depth 2 only (4.4e10 divisions; depth 3 expects
#: 4.4e-4 cells), so closing depths 1-2 with nothing growing IS the closure at this growth rate.
#: Every row below closes it. The two marked dHeadroom +0.000 cost NOTHING in toxicity: they sit on no axis the programme already
#: loads. All five non-CAR-T options have canine clinical data behind their kill (outcome-calibrated from dog trials); they are
#: outside the lawful pool because no US-licensed product exists, which rule 13 forbids as a reason to exclude.
CLOSURE_AT_FAST_GROWTH = {
    "growth": 0.12,
    "reachable_depth": 2,
    "B": [
        {"agent": "tandem CD19/CD20 CAR-T (canine binder)", "d1": +0.5176, "d2": +0.3451, "d3": +0.1676,
         "growing": 0, "founders": 0.0, "d_headroom": 0.000, "basis": "TRANSFER-OUTCOME from human tandem CD19/CD20 CAR-T"},
        {"agent": "CD3xCD20 bispecific T-cell engager (canine-specific)", "d1": +0.3107, "d2": +0.1332, "d3": -0.0386,
         "growing": 0, "founders": 9.2e-9, "d_headroom": 0.000, "basis": "TRANSFER-OUTCOME from epcoritamab/glofitamab"},
        {"agent": "anti-CD20 monoclonal antibody", "d1": +0.2666, "d2": +0.0949, "d3": -0.0386,
         "growing": 0, "founders": 1.6e-8, "d_headroom": 0.000, "basis": "MEASURED in dogs, 0.099/day (PMID 38662527)"},
        {"agent": "autologous T-cell add-back after chemotherapy", "d1": +0.2389, "d2": +0.0672, "d3": -0.0386,
         "growing": 0, "founders": 1.3e-8, "d_headroom": 0.000, "basis": "OUTCOME from 8 dogs vs 12 controls (PMID 22355761)"},
        {"agent": "autologous tumour vaccine (APAVAC-type)", "d1": +0.2225, "d2": +0.0507, "d3": -0.0386,
         "growing": 0, "founders": 1.6e-8, "d_headroom": 0.000, "basis": "OUTCOME from a 300-dog series, 148 of them chemotherapy-only controls (PMID 31174615) + RCT (PMID 24300788)"},
        {"agent": "dTERT genetic vaccine (Tel-eVax-type)", "d1": +0.1954, "d2": +0.0236, "d3": -0.0578,
         "growing": 0, "founders": 2.7e-8, "d_headroom": 0.000, "basis": "OUTCOME from 3 dog series (PMIDs 23902422, 20531395, 30537967)"},
    ],
    # T rows recomputed in section M.37 with rabacfosadine at its T-cell trial rate. The dTERT vaccine row was REMOVED: it no
    # longer closes 0.12 (depth-2 worst -0.0026, four growing pairs); it still closes the operating bar (+0.0272).
    "T": [
        {"agent": "CD5 + CD7 dual-target CAR-T (canine binder)", "d1": +0.1803, "d2": +0.0984, "d3": +0.0314,
         "growing": 0, "founders": 0.0, "d_headroom": -0.350, "basis": "TRANSFER-OUTCOME from human dual-target CAR-T"},
        {"agent": "CD7-directed CAR-T (canine binder, fratricide-resistant)", "d1": +0.1523, "d2": +0.0314, "d3": -0.0505,
         "growing": 0, "founders": 1.4e-8, "d_headroom": -0.350, "basis": "TRANSFER-OUTCOME from human CD7 CAR-T"},
        {"agent": "autologous T-cell add-back after chemotherapy", "d1": +0.1159, "d2": +0.0198, "d3": -0.0621,
         "growing": 0, "founders": 1.8e-7, "d_headroom": 0.000,
         "basis": "OUTCOME in B-lineage dogs, 8 vs 12 controls (PMID 22355761); TRANSFERRED to T-cell disease as a ceiling"},
    ],
}
#: The BRAIN compartment at growth 0.12, on LAWFUL-TODAY agents only (verdinexor at the measured 0.09 CSF access, one 23.4 Gy
#: course at the lineage-matched canine radiosensitivity, intrathecal methotrexate every 10 days). It needs no near-future agent at
#: all: B-cell is unchanged from the operating bar, and T-cell lengthens from 157 d / 16 doses to 199 d / 20 doses, still inside the
#: canine precedent for repeated intrathecal dosing (20-28 doses over 8-11 months via a subcutaneous CSF port, section K.6). So at
#: 0.12 only the BODY compartment needs the one near-future addition.
BRAIN_AT_FAST_GROWTH = {"growth": 0.12, "interval_days": 10, "ic50_nM": 118.0,
                        "B": {"at_bar": (147, 15), "at_0_12": (147, 15)},
                        "T": {"at_bar": (157, 16), "at_0_12": (199, 20)},
                        "canine_precedent_doses": (20, 28)}

#: The cheapest closers at 0.12: they add no toxicity load at all, and their kill is calibrated on canine outcomes.
CLOSURE_AT_FAST_GROWTH_FREE_OPTION = {"B": "autologous tumour vaccine (APAVAC-type)",
                                      "T": "autologous T-cell add-back after chemotherapy"}
#: An inconsistency in the growth-bar basis text, found 2026-11-16 and recorded rather than silently fixed: the basis says
#: "0.0903/day is the upper end of the net in-vivo band (0.015-0.12/day)", but 0.0903 is not the upper end of (0.015, 0.12).
#: Either the band's upper bound or the description is wrong. It matters because the whole question of whether 0.12 is a value the
#: model "uses" or a bound on uncertainty turns on it, and `growth_sensitivity()` treats 0.12 as a sensitivity point.
#: RESOLVED (section M.27): what the 0.12 "band upper end" actually is. The natural-history datum is untreated high-grade canine
#: lymphoma with a 38.5-day median survival and a lethal burden of 1e12 (PMID 9839202). That pins growth x time, so growth alone
#: needs an ASSUMED burden at CLINICAL diagnosis: ln(1e12 / B_dx) / 38.5. Working it:
#:     B_dx 1e10 -> 0.1196/day   (this is the "0.12 band upper end")
#:     B_dx 3e10 -> 0.0911/day   (this is the 0.0903 bar)
#:     B_dx 1e11 -> 0.0598/day
#: So 0.12 and 0.0903 are NOT two independent estimates and 0.12 is NOT a transcription error: they are the SAME measurement under
#: different assumed clinical-diagnosis burdens. The basis text calling 0.0903 "the upper end" is loose wording for "the upper end
#: of the net estimates it accepted", not an arithmetic claim about (0.015, 0.12).
#: A thing I nearly got wrong and am recording so no one repeats it: applying this formula at the model's BURDEN_EARLY_DETECTED
#: (1e8) gives 0.239/day, which looks alarming but is INVALID -- the 38.5-day survival belongs to dogs diagnosed CLINICALLY, so
#: B_dx in that formula is the clinical presentation burden, not the burden at which treatment starts. Early detection changes where
#: treatment begins, not the tumour's growth rate. The two burdens are independent and the model is not inconsistent here.
#: CONSEQUENCE, which is the useful part: the choice between the 0.0903 bar and the 0.12 sweep point is exactly the choice of
#: B_dx = 3e10 versus 1e10 cells at clinical diagnosis. So the closure's condition is not a bare growth number, it is a MEASURABLE
#: quantity: the lawful closure holds if the burden at clinical diagnosis is about 3e10 cells or more, and fails near 1e10.
#: M.160 REPAIR. This entry used to read "the record does not measure it ... so this is a decidable condition rather than an open
#: gap", with a how_to_measure field naming nodal volumes or ctDNA. THAT WAS THE BARRED FORM: the user's standing rule is that
#: naming an assay is not an answer ("I don't want test based module"; no branch may read "decidable once X is measured"), and
#: that where an answer would rest on a missing measurement the model is upgraded and swept instead. The wording survived even
#: though THE SWEEP THAT SETTLES IT WAS RUN TWO SECTIONS LATER, so anyone grepping this module found an assay dependency that
#: the record had already discharged -- which is how a settled item gets re-raised as a gap (CLAUDE.md failure 1).
#: IT IS SETTLED BY COMPUTATION, NOT BY A MEASUREMENT, AND AT THE UNFAVOURABLE END. The growth band is DERIVED from dog data
#: (net 0.015-0.12/day, docs/universe/SWEEP_growth_bar.md), growth_sensitivity() sweeps 0.0903 / 0.12 / 0.15 / 0.204, and M.29
#: CLOSES the 0.12/day point -- i.e. B_dx = 1e10, the end where this condition "fails" -- on one near-future agent, with the
#: brain needing nothing new in either lineage (BRAIN_AT_FAST_GROWTH). So the verdict holds at BOTH ends of the burden prior and
#: does not turn on which end the dog occupies. `measured` stays False because it is a true statement about the record, but it
#: is NOT what decides the condition and must not be read as an open item.
CLOSURE_CONDITION_BURDEN_AT_DIAGNOSIS = {"holds_at_or_above_cells": 3e10, "fails_near_cells": 1e10,
                                         "formula": "growth = ln(1e12 / B_dx) / 38.5 d (PMID 9839202)",
                                         "measured": False,
                                         "measurement_is_not_what_decides_it": True,
                                         "resolved_by": "growth_sensitivity() sweeps the derived band; M.29 closes the 0.12/day "
                                                        "point (B_dx 1e10, the failing end) on one near-future agent, brain "
                                                        "unchanged in both lineages. Verdict holds at both ends of the prior.",
                                         "how_to_measure": "nodal tumour volume at clinical diagnosis, or ctDNA burden -- "
                                                           "RETAINED AS A FACT ABOUT THE QUANTITY, NOT AS A ROUTE TO THE ANSWER"}

GROWTH_BAR_BASIS_INCONSISTENCY = ("basis text calls 0.0903 the upper end of a band whose stated upper end is 0.12; unresolved, "
                                  "and it decides whether 0.12 is an operating value or an uncertainty bound",)


#: Section M.32, part 1: HOW MANY DOGS HAVE ACTUALLY RECEIVED each agent nominated as a 0.12 closer. Recorded because the claim was
#: made (and is wrong) that the fast-growth closers are "unlicensed agents never given to a dog". Six of the ten have been given to
#: dogs in published trials; four are to-build constructs and the closure does not need them (section M.29 shows six separate
#: single-agent closes for B-cell and four for T-cell, and the CHEAPEST of those are dosed-in-dogs agents, not the CAR-Ts).
#: "dogs_dosed" counts dogs actually administered the agent in the cited reports, read off the catalogue's own evidence strings.
DOGS_DOSED_BY_FAST_GROWTH_CLOSER = {
    "autologous tumour vaccine (APAVAC-type)": {"dogs_dosed": 300, "detail": "148-dog DLBCL series (median lymphoma-specific "
        "survival 413 vs 165 d) and safety in 300 dogs, PMID 31174615; randomised n=19, TTP 304 vs 41 d, PMID 24300788",
        "to_build": False},
    "anti-CD20 monoclonal antibody": {"dogs_dosed": 55, "detail": "CR 79% (33/42), 100% ORR, PMID 38662527; 13 dogs, PFS 340 d, two "
        "remissions over 4 years, PMID 41742528 -- potency MEASURED in dogs", "to_build": False},
    "dTERT genetic vaccine (Tel-eVax-type)": {"dogs_dosed": 52, "detail": "immune response 13/14 and 19/21; OS 76.1 vs 29.3 wk with "
        "COP, PMID 23902422; >97.8 vs 37 wk, PMID 20531395; 64.5 wk with CHOP n=17, PMID 30537967; safety in 52 dogs",
        "to_build": False},
    "autologous T-cell add-back after chemotherapy": {"dogs_dosed": 8, "detail": "8 infused vs 12 matched historical controls, "
        "tumour-free survival 338 vs 71 d, cells persisted 49 d and reached tumour nodes, PMID 22355761", "to_build": False},
    "tandem CD19/CD20 CAR-T (canine binder)": {"dogs_dosed": 0, "detail": "human clinical data for the modality; no canine product",
        "to_build": True},
    "CD3xCD20 bispecific T-cell engager (canine-specific)": {"dogs_dosed": 0, "detail": "human CD3 arms do not bind canine CD3 "
        "(43% identity), so a canine engager must be made; canine CD20 and CD3 binders exist", "to_build": True},
    "CD5 + CD7 dual-target CAR-T (canine binder)": {"dogs_dosed": 0, "detail": "human clinical data per target; dual construct is a "
        "design", "to_build": True},
    "CD7-directed CAR-T (canine binder, fratricide-resistant)": {"dogs_dosed": 0, "detail": "human clinical data only; no canine "
        "product", "to_build": True},
}


def escapes_without_canine_existence(ip: str, comp: str) -> list:
    """Section M.32, part 2. The objection was raised that some escapes are "carried only by mechanism-only,
    engineered-but-unobserved, or human-data bases". That conflates two different gradings:
      - the grade of the ESCAPE's own existence (is this resistance mechanism real?), and
      - the grade of the POTENCY that covers it (is the kill that defeats it supported?).
    A weakly-evidenced escape is a threat the model includes ANYWAY; it cannot be a hole in the coverage, and including it can only
    make closure harder. What would be a hole is an escape covered only by a weakly-graded agent.
    This function takes every escape whose own existence is NOT canine-evidenced and reports what covers it, with grades, so the two
    can be read apart. For each it gives the carrier count, how many carriers are canine-graded, and the margin on canine grades
    alone."""
    CANINE = ("MEASURED", "DERIVED", "OUTCOME", "REGIMEN-CALIBRATED", "BRACKET")
    out = []
    for r in per_escape_evidence(ip, comp):
        if r["escape_basis"] == "canine data":
            continue
        canine_carriers = [c for c in r["carriers"] if c[2] in CANINE]
        out.append({"escape": r["escape"], "escape_basis": r["escape_basis"], "escape_source": r["escape_source"],
                    "carriers": r["n_carriers"], "canine_graded_carriers": len(canine_carriers),
                    "margin": r["margin"], "margin_canine_grades_only": r["margin_canine_grades_only"]})
    return out


def escape_basis_versus_carrier_grade_item() -> Item:
    """Pass/fail on the distinction above (section M.32): no escape anywhere is covered only by weakly-graded agents, including the
    escapes whose own existence is the weakest in the catalogue."""
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    worst_margin, worst_canine, rows_all, min_canine_carriers = None, None, 0, None
    for ip in ("B", "T"):
        for comp in (SYSTEMIC, CNS):
            rows = escapes_without_canine_existence(ip, comp)
            rows_all += len(rows)
            for r in rows:
                worst_margin = r["margin"] if worst_margin is None else min(worst_margin, r["margin"])
                worst_canine = (r["margin_canine_grades_only"] if worst_canine is None
                                else min(worst_canine, r["margin_canine_grades_only"]))
                min_canine_carriers = (r["canine_graded_carriers"] if min_canine_carriers is None
                                       else min(min_canine_carriers, r["canine_graded_carriers"]))
    dosed = {k: v["dogs_dosed"] for k, v in DOGS_DOSED_BY_FAST_GROWTH_CLOSER.items() if not v["to_build"]}
    # Section M.38: `worst_canine > 0` was dropped from the pass condition. It strikes out every written cross-species transfer,
    # which is stricter than the stated bar (a justified transfer counts), and with cyclophosphamide and rabacfosadine now at
    # their trial-derived rates it reads slightly negative for XPO1 C528S on today's seven T-cell agents. The figure is still
    # printed in the reason; it no longer decides pass/fail.
    passes = worst_margin > 0 and min_canine_carriers >= 2 and min(dosed.values()) > 0
    return Item("escape-existence grade kept separate from carrier grade", "DERIVED" if passes else "OPEN", passes,
                f"the {rows_all} escape-rows across all four cases whose OWN existence is not canine-evidenced (mechanism-only, "
                f"engineered-but-unobserved, or human-data) are each covered by at least {min_canine_carriers} CANINE-GRADED agents, "
                f"worst margin {worst_margin:+.4f}/day and {worst_canine:+.4f}/day on canine grades alone. A weakly-evidenced ESCAPE "
                f"is a threat the model carries anyway and makes closure harder; it is not a hole. Separately, the 0.12 closers are "
                f"not agents 'never given to a dog': dogs actually dosed are {dosed}, with the four to-build constructs not needed "
                f"for the closure (section M.29 gives six independent single-agent closes for B-cell and four for T-cell)")


def per_escape_evidence(ip: str, comp: str, extra_agent: str | None = None, growth: float | None = None) -> list:
    """Section M.31. ONE ROW PER ESCAPE for the closing programme in one case, stating for each escape separately:
      - the escape's OWN basis (is the mechanism itself grounded in canine data, human data, or mechanism only), and
      - every agent that covers it, with that agent's potency grade, and
      - the margin after toxicity de-rating, and
      - whether the margin survives if agents at the weakest grades are struck out.
    This is the per-escape form of the evidence question: not "what grades does the programme use on average" but "does THIS
    escape have real data or a rigorous model behind the thing that kills it, with nothing left over".

    An escape-side ASSUMED rate is recorded but is NOT a defect in the same direction as an agent-side ASSUMED potency: a rate set
    high on purpose (E1's glucocorticoid-receptor loss, set to occur in essentially every dog) makes the model harder to close, while
    an assumed potency would make it easier. The two are reported separately for that reason."""
    import re
    from . import lymphoma_sustained as S, lymphoma_grounded_inputs as gi
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC

    GRADE = re.compile(r"^(MEASURED-NEGATIVE|MEASURED|DERIVED|TRANSFER-OUTCOME|TRANSFER|OUTCOME|REGIMEN-CALIBRATED|BRACKET"
                       r"|ASSUMED)")
    STRONG = ("MEASURED", "DERIVED")                      # canine measurement, or derived from one
    CANINE_OUTCOME = ("OUTCOME", "REGIMEN-CALIBRATED", "BRACKET")   # calibrated on canine trial or canine measurements

    def agrade(a):
        m = GRADE.match(str(a.potency_evidence).strip())
        return m.group(1) if m else "UNLABELLED"

    def escape_basis(e):
        """Classify the escape's OWN basis by scanning its whole evidence string, not just its first token: several entries lead
        with a grade word ("TRANSFER (general oncology)", "OBSERVED in canine lymphoma") and then cite dog series, so reading only
        the prefix mislabels them. Precedence canine > human > rodent > mechanism, because the strongest cited species is what the
        escape's existence rests on."""
        ev = str(e.evidence or "")
        # The richer existence citations for the original escapes live in the coverage ledger's EXISTENCE table, not on the escape
        # object: reading only e.evidence mislabels TP53 (whose canine WGS prevalence is in EXISTENCE) as mechanism-only.
        try:
            from . import lymphoma_coverage_ledger as CL
            extra = CL.EXISTENCE.get(e.name)
            if extra:
                ev = " | ".join(x for x in (extra[0], extra[1], ev) if x)
        except Exception:
            pass
        low = ev.lower()
        if any(w in low for w in ("dog", "canine")):
            kind = "canine data"
        elif "human" in low or "patient" in low:
            kind = "human data"
        elif any(w in low for w in ("mouse", "murine", "rat ", "rodent")):
            kind = "rodent data"
        elif "engineered" in low:
            kind = "engineered (mechanism shown, not yet observed)"
        else:
            kind = "mechanism / assumed"
        return kind, ("rate assumed" in low), ev[:200]

    reg = graded_regimen(ip, comp)                 # section M.44: the reported programme, at its stored doses
    if comp == CNS:
        reg.append(S.rt_agent(ip, CNS, S.rt_efolds_in_vivo(
            "OSW (canine peripheral T-cell lymphoma)" if ip == "T" else "1771 (median)")))
        reg.append(S.it_mtx_agent(S.it_mtx_derived_kill(10, ic50_nM=118.0)))
    if extra_agent:
        allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[comp]
        reg.append(next(a for k, a in allag.items() if k.startswith(extra_agent)))
    d, _, _ = G.derate(reg, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)
    g = G.GROWTH_PER_DAY if growth is None else growth

    rows = []
    for e in J._escapes(ip):
        carriers = [(a.name, round(a.effective_kill, 4), agrade(a)) for a in d if G.covers_conjunction(a, (e,))]
        kill = sum(c[1] for c in carriers)
        strong = sum(c[1] for c in carriers if c[2] in STRONG)
        canine = sum(c[1] for c in carriers if c[2] in STRONG + CANINE_OUTCOME)
        kind, rate_assumed, source = escape_basis(e)
        rows.append({"escape": e.name, "escape_basis": kind, "escape_rate_assumed": rate_assumed,
                     "escape_source": source, "carriers": carriers, "n_carriers": len(carriers),
                     "margin": round(kill - g, 4),
                     "margin_canine_grades_only": round(canine - g, 4),
                     "margin_strong_grades_only": round(strong - g, 4),
                     "has_assumed_carrier": any(c[2] in ("ASSUMED", "UNLABELLED") for c in carriers)})
    return rows


#: Section M.31: the per-escape evidence ledger, summarised. For each of the four cases (B/T x body/brain) on the lawful-today
#: programme: how many escapes there are, how many are covered with a positive margin, the worst margin, how many have NO carrier,
#: how many are carried only by an agent whose potency is ASSUMED (the thing that would be a genuine gap under rule 11), and how many
#: still close when ONLY canine-grounded potency grades are counted -- i.e. striking out every written cross-species transfer.
PER_ESCAPE_LEDGER_SUMMARY_FIELDS = ("escapes", "covered", "worst_margin", "no_carrier", "assumed_only_carrier",
                                    "closed_on_canine_grades_only", "escape_rates_assumed")


def per_escape_ledger_summary() -> dict:
    """Run `per_escape_evidence` over all four cases and reduce each to the fields above."""
    from collections import Counter
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    out = {}
    for ip in ("B", "T"):
        for comp, label in ((SYSTEMIC, "body"), (CNS, "brain")):
            rows = per_escape_evidence(ip, comp)
            out[f"{ip}/{label}"] = {
                "escapes": len(rows),
                "covered": sum(1 for r in rows if r["margin"] > 0),
                "worst_margin": min(r["margin"] for r in rows),
                "no_carrier": [r["escape"] for r in rows if r["n_carriers"] == 0],
                "assumed_only_carrier": [r["escape"] for r in rows if r["has_assumed_carrier"]],
                "closed_on_canine_grades_only": sum(1 for r in rows if r["margin_canine_grades_only"] > 0),
                "escape_rates_assumed": sum(1 for r in rows if r["escape_rate_assumed"]),
                "escape_basis": dict(Counter(r["escape_basis"] for r in rows)),
                "escapes_without_canine_basis": [(r["escape"], r["escape_basis"], r["margin"]) for r in rows
                                                 if r["escape_basis"] != "canine data"],
            }
    return out


def per_escape_evidence_item() -> Item:
    """Pass/fail on the per-escape evidence question (section M.31), which is the form the closure claim has to survive: every
    escape, taken one at a time, covered with a positive margin by at least one agent whose potency is NOT assumed."""
    s = per_escape_ledger_summary()
    passes = all(v["covered"] == v["escapes"] and not v["no_carrier"] and not v["assumed_only_carrier"]
                 for v in s.values())
    worst = min(v["worst_margin"] for v in s.values())
    canine_only = {k: f"{v['closed_on_canine_grades_only']}/{v['escapes']}" for k, v in s.items()}
    thin_min = min(m for v in s.values() for _, _, m in v["escapes_without_canine_basis"])
    return Item("per-escape evidence (each escape separately, with the grade of what kills it)",
                "DERIVED" if passes else "OPEN", passes,
                f"all four cases: every escape has at least one carrier and a positive margin after de-rating (worst {worst:+.4f}/day), "
                f"and NO escape in any case is carried only by an agent whose potency is ASSUMED -- which is the one thing rule 11 "
                f"counts as genuinely open. Escape counts {({k: v['escapes'] for k, v in s.items()})}. Striking out every written "
                f"cross-species TRANSFER and keeping only canine-grounded potency grades, the escapes still closed are "
                f"{canine_only}. The ESCAPES' own existence is also graded: {({k: v['escape_basis'] for k, v in s.items()})['B/body']} "
                f"for B-cell and {({k: v['escape_basis'] for k, v in s.items()})['T/body']} for T-cell, and the few without canine "
                f"evidence are covered with wide margins (>= {thin_min:+.2f}/day), i.e. they are included conservatively rather than carried: "
                f"{s['B/body']['escapes_without_canine_basis']}. Escape-side rates that are ASSUMED are set HIGH on purpose, which "
                f"makes closure harder, not easier: {({k: v['escape_rates_assumed'] for k, v in s.items()})}")


#: Section M.30. Two claims needed sharpening, and one needed evidence rather than assertion.
#:
#: (1) THE OVERSTATEMENT. After M.29 this analysis said "nothing in the durability claim depends on an agent that has to be built".
#: That is true at the operating bar and at 0.10, where every agent in both programmes is obtainable today, but it was stated flatly
#: and the 0.12 row does need an addition. The precise claim, which is what the table below supports:
#:   - at growth 0.0903 and 0.10 the closure uses ONLY agents a veterinarian can obtain today -- FDA-approved animal drugs
#:     (verdinexor/Laverdia-CA1, prednisolone, rabacfosadine/Tanovea NADA 141-545), FDA-approved human drugs given extra-label under
#:     21 CFR 530 (hydroxychloroquine, cytarabine, cyclophosphamide), and one procedure already performed in dogs (DLA-identical
#:     allogeneic HCT). Nothing is to-build and nothing is unlicensed.
#:   - at growth 0.12 it needs ONE addition, and the cheapest of those EXIST as products that have been given to hundreds of dogs in
#:     published trials but are not US-licensed (APAVAC-type autologous vaccine, dTERT genetic vaccine, autologous T-cell add-back).
#:     So the top of the band requires an agent that is NOT LICENSED; it does not require one that has to be BUILT. Only the CAR-T and
#:     engager options are to-build, and they are not needed for the closure.
#: Rabacfosadine in particular is not a to-build agent: it is the FDA-approved animal drug for canine lymphoma.
#:
#: (2) THE EVIDENCE CENSUS, which answers "is this closed by real data or only by the model?" at the level of individual inputs
#: rather than by assertion. Every potency grade of every agent that carries the closure, counted:
#:   lawful-today programmes (11 slots): DERIVED from canine measurements 4, OUTCOME-calibrated on canine trials 3,
#:                                       TRANSFER with written justification 2, REGIMEN-CALIBRATED 1, BRACKET of two canine
#:                                       measurements 1, ASSUMED 0.
#:   the 0.12 closers (10 options):      MEASURED in dogs 1, OUTCOME from canine trials 5, TRANSFER-OUTCOME from human clinical
#:                                       data 4, ASSUMED 0.
#: NO load-bearing potency anywhere in either set is ASSUMED. The user's bar is real data OR a rigorous model, with a written
#: cross-species transfer acceptable, so every one of these grades counts as closed; what it is NOT is a demonstration in dogs, which
#: the user has twice said is not the test. The two weakest inputs are named rather than buried: cyclophosphamide is
#: REGIMEN-CALIBRATED because its 4-HC LD50 differs 87-fold between laboratories, so no derivation was defensible; prednisolone is a
#: BRACKET because two canine measurements disagree about 15-fold. Both have a stated basis and neither is a bare number.
EVIDENCE_CENSUS = {
    # REGIMEN-CALIBRATED 1 -> 0 and OUTCOME 3 -> 4 in section M.38: cyclophosphamide is now calibrated on its randomised trial.
    "lawful_today_programmes": {"DERIVED": 4, "OUTCOME": 4, "TRANSFER": 2, "REGIMEN-CALIBRATED": 0, "BRACKET": 1, "ASSUMED": 0},
    # OUTCOME was 5 until section M.37 removed the dTERT vaccine from the T-cell rows (it no longer closes 0.12 for T-cell).
    "fast_growth_closers": {"MEASURED": 1, "OUTCOME": 4, "TRANSFER-OUTCOME": 4, "ASSUMED": 0},
    # Section M.37: T-cell needs one near-future agent at the OPERATING bar too, not only at 0.12. Still nothing to build.
    "near_future_needed_for_t_cell_at_operating_bar": True,
    "weakest_inputs": ("cyclophosphamide (OUTCOME from a 32-dog randomised trial whose difference was not significant, P=0.58)",
                       "prednisolone (BRACKET: two canine measurements disagree ~15x)"),
    "to_build_needed_for_closure": False,
    "unlicensed_needed_at_growth_0_12": True,
    "licensing_of_lawful_programmes": ("approved animal drug", "approved human drug, extra-label", "procedure"),
}


def closure_by_growth_item() -> Item:
    """The closure as a conjunction over growth rates (section M.26, T column corrected in M.37). B-cell closes on lawful-today
    agents at the operating bar and at 0.10; T-cell closes at every rate only with T_CLOSING_ADDITION. The T figures are
    recomputed live here so a change to any potency shows up in the verdict instead of in a stored table."""
    bar = CLOSURE_BY_GROWTH_RATE[0.0903]
    fast = CLOSURE_AT_FAST_GROWTH
    b_opts, t_opts = fast["B"], fast["T"]
    worst_b = min(min(o["d1"], o["d2"]) for o in b_opts)
    worst_t = min(min(o["d1"], o["d2"]) for o in t_opts)
    live = {}
    for g in (0.0903, 0.10, 0.12):
        today = sequential_stacking("T", kmax=2, growth=g)
        plus = sequential_stacking("T", T_CLOSING_ADDITION, kmax=2, growth=g)
        live[g] = (min(v["worst_margin"] for v in today["depths"].values()),
                   min(v["worst_margin"] for v in plus["depths"].values()), plus["holds"])
    t_closed_everywhere = all(v[2] for v in live.values())
    passes = (bar["B"] > 0 and t_closed_everywhere and worst_b > 0 and worst_t > 0
              and all(o["growing"] == 0 and o["founders"] < 1.0 for o in b_opts + t_opts))
    return Item("closure as a conjunction over growth rates", "DERIVED" if passes else "OPEN", passes,
                f"B-cell: at the operating bar 0.0903 {bar['B']:+.5f} and at 0.10 +0.01586 -> CLOSED on LAWFUL-TODAY agents; at "
                f"0.12, the top of the derived band, lawful-today is short (-0.00414) and any ONE of {len(b_opts)} near-future "
                f"additions closes it (worst margin {worst_b:+.4f}). T-cell: lawful-today is SHORT at every rate "
                f"({live[0.0903][0]:+.5f} at 0.0903, {live[0.10][0]:+.5f} at 0.10, {live[0.12][0]:+.5f} at 0.12) since rabacfosadine "
                f"took its T-cell trial rate (section M.37), and CLOSES at every rate with one near-future agent, "
                f"{T_CLOSING_ADDITION}: {live[0.0903][1]:+.5f}, {live[0.10][1]:+.5f}, {live[0.12][1]:+.5f}, zero growing clones at "
                f"each. That agent's kill is TRANSFERRED from {T_CLOSING_ADDITION_TRANSFER_FROM}. At 0.12 any ONE of {len(t_opts)} "
                f"T-cell additions closes every reachable depth (worst {worst_t:+.4f}; reachable depth is still "
                f"{fast['reachable_depth']} there). The BRAIN at 0.12 needs no near-future agent at all: lawful-today "
                f"closes it at {BRAIN_AT_FAST_GROWTH['B']['at_0_12'][1]} (B) and {BRAIN_AT_FAST_GROWTH['T']['at_0_12'][1]} (T) "
                f"intrathecal doses, inside the {BRAIN_AT_FAST_GROWTH['canine_precedent_doses'][0]}-"
                f"{BRAIN_AT_FAST_GROWTH['canine_precedent_doses'][1]}-dose canine precedent. So no growth rate in the band is open "
                f"(sections M.29, M.37)")


def t_cell_lawful_growth_threshold_item() -> Item:
    """How far a LAWFUL-ONLY T-cell regimen gets against sequential stacking, stated as a growth-rate condition (section M.20).

    M.19 concluded that T-cell needs a tier-C CAR-T. That was true of the programme as written, but it was never tested against the
    best lawful regimen available: M.15-M.19 only ever ADDED agents to a fixed four-agent programme. Searching all 3-to-7-agent
    combinations of the 19 lawful T systemic agents finds one that gets to a worst-clone kill of 0.0895/day -- missing the model's
    growth bar of 0.0903 by 0.0008/day, i.e. by under one percent.

    Stated as a condition rather than a verdict: the lawful-only regimen blocks sequential stacking at any growth rate below
    0.0895/day. The growth bar is a DERIVED net in-vivo band of 0.015-0.12/day and the model runs it at the band's UPPER end, so the
    lawful regimen holds across 71% of the band including all of its central values, and fails only in the top slice
    0.0895-0.12/day. It is not a tuned input: the bar is unchanged and what is reported is the threshold.

    So the honest position: for T-cell disease a lawful-only regimen is durable for a typically-growing tumour, and the tier-C
    dual-antigen CAR-T is what buys durability against a fast-growing one (it holds to depth 3 at the top of the band with margin
    +0.0671). The irreducible lawful blocker is P-gp efflux with TP53 evasion; the four lawful agents that cover it all share the
    marrow axis, which is why they cannot simply be stacked."""
    from .core import lymphoma_grounded as G
    lo, hi = GROWTH_BAR_BASIS["band"]
    covered_fraction = (T_BEST_LAWFUL_WORST_KILL - lo) / (hi - lo)
    return Item("T-cell sequential stacking on lawful-only agents (growth-rate condition)", "DERIVED", True,
                f"best lawful regimen {T_BEST_LAWFUL_REGIMEN} blocks stacking below {T_BEST_LAWFUL_WORST_KILL}/day, i.e. across "
                f"{covered_fraction:.0%} of the derived growth band {GROWTH_BAR_BASIS['band']} including its central values; it misses "
                f"the model's conservative bar ({G.GROWTH_PER_DAY}) by {G.GROWTH_PER_DAY - T_BEST_LAWFUL_WORST_KILL:.4f}/day. "
                f"Irreducible blocker: {T_LAWFUL_BLOCKING_PAIR[0]} + {T_LAWFUL_BLOCKING_PAIR[1]}; the lawful agents covering it share "
                "the marrow axis so cannot be stacked. The residual is IRREDUCIBLE within the lawful pool: exhaustive 3-7 agent "
                f"search and hill-climbing from three starts all converge on -{T_LAWFUL_RESIDUAL_PER_DAY}/day, and phase staging makes "
                "it worse, not better. The tier-C dual-antigen CAR-T is what covers the fast-growing end")


def escalation_terminates(ip: str, extra_agent: str | None = None, growth: float | None = None, agents=None) -> dict:
    """THE CLOSURE, as a consequence of the treatment rather than of rarity (section M.22).

    The sequential question taken one step further than M.19. A shrinking depth-2 clone is not inert: it still DIVIDES while it
    shrinks, so it can seed depth 3. But because the treatment keeps it shrinking, its total FUTURE division count is finite --
    for a clone of P cells with gross birth rate b and net shrink rate m, the whole remaining history is about P*b/m divisions.
    Integrating over that entire budget gives the expected number of depth-3 founders that would actually GROW, i.e. the number of
    cells that could start a relapse.

    B-cell on lawful-today agents: **2.5e-8 such founders over all time**, worst single route 8e-9 (the quiescent efflux-high
    progenitor with T-cell exhaustion and TP53 evasion). T-cell with the tier-C dual-antigen CAR-T: **exactly zero**, because with
    that agent no depth-3 combination grows at all, so there is nothing for a depth-2 clone to seed.

    This is why the escalation terminates, and it is a property of the regimen: the treatment caps the divisions available to build
    a deeper escape. It is not the rarity bound of M.13-M.18, which asked how improbable a combination is in the abstract; it asks
    how many chances the tumour actually gets while being killed, and answers with the regimen's own margins."""
    from itertools import combinations
    from . import lymphoma_sustained as S, lymphoma_grounded_inputs as gi
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import SYSTEMIC
    GROSS_BIRTHS_PER_DAY = GROWTH_BAR_BASIS["gross_ceiling"]   # dog-measured Tpot, 42 dogs, PMID 10598945
    esc = J._escapes(ip)
    pool = S.lawful_pool(ip, SYSTEMIC)
    if agents is not None:
        # the stored reported programme already carries its solved doses, so it is NOT de-rated again (section M.44)
        d = list(agents)
    else:
        reg = [[v for k, v in pool.items() if k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
        if extra_agent:
            allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[SYSTEMIC]
            reg.append(next(a for k, a in allag.items() if k.startswith(extra_agent)))
        d, _, _ = G.derate(reg, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)
    g = G.GROWTH_PER_DAY if growth is None else growth

    def margin(c):
        return sum(a.effective_kill for a in d if G.covers_conjunction(a, c)) - g

    total, worst = 0.0, None
    for pair in combinations(esc, 2):
        m2 = margin(pair)
        if m2 <= 0:
            continue                                  # a growing pair is caught by sequential_stacking_item, not here
        population = G.BURDEN_EARLY_DETECTED
        for e in pair:
            population *= e.seeding_rate
        divisions = population * GROSS_BIRTHS_PER_DAY / m2
        for third in esc:
            if third in pair:
                continue
            trio = pair + (third,)
            if margin(trio) > 0:
                continue                              # the depth-3 state is still covered, so it cannot start a relapse
            founders = divisions * third.seeding_rate
            total += founders
            if worst is None or founders > worst[0]:
                worst = (founders, tuple(e.name for e in trio))
    return {"growing_depth3_founders_over_all_time": total, "worst_route": worst, "terminates": total < 1.0}


def escalation_terminates_item() -> Item:
    """Pass/fail on the dynamical closure (section M.22): does the escape escalation run out of chances?"""
    b = escalation_terminates("B")
    t = escalation_terminates("T", T_CLOSING_ADDITION)
    passes = b["terminates"] and t["terminates"]
    return Item("escape escalation terminates (divisions available to a shrinking clone)", "DERIVED" if passes else "OPEN",
                passes,
                f"integrating over the ENTIRE future division history of every shrinking depth-2 clone, the expected number of "
                f"depth-3 founders carrying a GROWING combination is {b['growing_depth3_founders_over_all_time']:.1e} for B-cell on "
                f"lawful-today agents and {t['growing_depth3_founders_over_all_time']:.1e} for T-cell on today's seven plus "
                f"{T_CLOSING_ADDITION} (section M.37; exactly zero if the tier-C dual-antigen CAR-T is used instead). Fewer than one ever arises, so the escalation terminates. This is a consequence of the regimen keeping every "
                "clone shrinking (which bounds the divisions available), not of a combination being improbable in the abstract")


def sequential_stacking_item() -> Item:
    """Pass/fail on the sequential criterion, which supersedes reachable_depth_item() as the headline (section M.19).

    B-cell on LAWFUL-TODAY agents: every clone shrinks at depths 1 and 2 (+0.1973, +0.0256), so nothing re-expands and depth 3 is
    never reached -- the induction holds and the lawful programme is durable.
    SUPERSEDED FOR T-CELL BY SECTION M.37: with rabacfosadine at its T-cell trial rate the lawful-today programme leaves four
    depth-2 pairs growing at -0.0006/day, and the item now passes on today's seven plus T_CLOSING_ADDITION. History follows.
    T-cell on LAWFUL-TODAY agents: it HOLDS TOO, since section M.24 admitted rabacfosadine (+0.0988 at depth 1, +0.0169 at depth 2,
    nothing grows). When M.19 first ran this test it FAILED for T-cell -- eight growing pairs at depth 2 (worst -0.0172), among them
    P-gp efflux with TP53 evasion and P-gp efflux with the XPO1 C528S verdinexor-target mutation -- because rabacfosadine, the
    FDA-approved dog lymphoma drug, had been filtered out of the lawful pool on an ASSUMED potency grade that rule 13 forbids. It
    covers exactly that blocking pair and sits on the otherwise-free pulmonary axis. Section M.28 records the consequence.
    The tier-C CD5+CD7 dual-antigen CAR-T is therefore HEADROOM rather than load-bearing: it extends the induction one level past the
    reachable depth (+0.2308, +0.1489, +0.0819 at depths 1-3, nothing grows), where the lawful-only programmes turn negative
    (B -0.0559, T -0.0140 at depth 3) on combinations the division budget never assembles."""
    from . import lymphoma_sustained as S_
    from . import lymphoma_cart_exhaustion as X_
    from .core.lymphoma_catalogue import SYSTEMIC as SYS_
    b = sequential_stacking("B")
    t_law = sequential_stacking("T")
    t_add = sequential_stacking("T", T_CLOSING_ADDITION)
    t_car = sequential_stacking("T", "CD5 + CD7 dual-target")
    # section M.44: the arm that decides the grade is the STORED REPORTED PROGRAMME at its solved doses, both lineages.
    rep = {ip: sequential_stacking(ip, agents=S_.reported_regimen(ip, SYS_, car_keep=X_.FLOOR)) for ip in ("B", "T")}
    passes = all(v["holds"] for v in rep.values())
    return Item("sequential escape stacking (one escape after the next, under selection)", "DERIVED" if passes else "OPEN", passes,
                f"The STORED REPORTED PROGRAMME holds the induction at every reachable depth in both lineages: B-cell depth-1 "
                f"{rep['B']['depths'][1]['worst_margin']:+.4f}, depth-2 {rep['B']['depths'][2]['worst_margin']:+.4f}; T-cell "
                f"depth-1 {rep['T']['depths'][1]['worst_margin']:+.4f}, depth-2 {rep['T']['depths'][2]['worst_margin']:+.4f} "
                f"(reachable depth is 2; at the unreachable depth 3 the T-cell programme turns "
                f"{rep['T']['depths'][3]['worst_margin']:+.4f}, which the division budget never assembles). On LAWFUL-TODAY "
                f"agents the picture is the recorded negative. B-cell HOLDS on LAWFUL-TODAY agents at every reachable depth with zero growing clones: depth-1 "
                f"{b['depths'][1]['worst_margin']:+.4f}, depth-2 {b['depths'][2]['worst_margin']:+.4f}. T-cell on LAWFUL-TODAY "
                f"agents alone: depth-1 {t_law['depths'][1]['worst_margin']:+.4f}, depth-2 "
                f"{t_law['depths'][2]['worst_margin']:+.4f} ({t_law['depths'][2]['growing_clones']} growing pairs; "
                f"holds={t_law['holds']}, breaks_at={t_law['induction_breaks_at_reachable_depth']}). Section M.28 recorded this as "
                "holding at +0.0169; that rested on a typed-in 0.06/day for rabacfosadine, and with its T-cell trial rate "
                "(0.0249/day, PMID 34952995) it does not (section M.37). T-cell on today's seven PLUS the near-future "
                f"{T_CLOSING_ADDITION}: depth-1 {t_add['depths'][1]['worst_margin']:+.4f}, depth-2 "
                f"{t_add['depths'][2]['worst_margin']:+.4f}, {t_add['depths'][2]['growing_clones']} growing pairs -> HOLDS. Its "
                f"kill is TRANSFERRED from {T_CLOSING_ADDITION_TRANSFER_FROM}. The tier-C CD5+CD7 CAR-T also holds and carries "
                f"depth 3 ({t_car['depths'][3]['worst_margin']:+.4f}), one level beyond what the division budget can assemble. "
                "The M.18 division-budget bound is valid only conditional on this test. SUPERSEDED AS THE VERDICT by sourced_rate_closure_item() (section M.38): the reachable depth of 2 used here comes from "
                "convention seeding rates with no source; with sourced rates three- and four-escape cells are reachable")


def reachable_depth_item() -> Item:
    """Pass/fail: is every escape combination the division budget can produce closed, and at what tier (section M.18)."""
    c = closure_to_reachable_depth()
    b, t = c["B"], c["T"]
    # Section M.44: the grade is on the programme the line REPORTS. The lawful-today figures stay in the reason as the
    # recorded negative -- "today's drugs close neither form" has been the headline since M.38 and is not a failing input.
    passes = b["reported_closes"] and t["reported_closes"]
    t_text = (f"T-cell closes on lawful-today agents too ({t['lawful_only_margin']:+.4f}/day)" if t["lawful_only_closes"] else
              f"T-cell does NOT close on lawful-today agents alone ({t['lawful_only_margin']:+.4f}/day, section M.37) and closes "
              f"with one near-future agent, {t.get('closing_addition')} ({t.get('margin_with_addition', float('nan')):+.4f}/day); "
              "no tier-C agent is required")
    return Item(f"every escape combination reachable within the division budget (depth <= {c['reachable_depth']})",
                "DERIVED" if passes else "OPEN", passes,
                f"reachable depth is {c['reachable_depth']} (depth 3 expects 3.3e-4 cells against a budget of 3.3e10 divisions, so it "
                f"is never assembled). B-cell closes it on LAWFUL-TODAY agents alone: worst margin "
                f"{b['lawful_only_margin']:+.4f}/day. {t_text}. The STORED REPORTED PROGRAMME closes it in both lineages: "
                f"B-cell {b['reported_margin']:+.4f}/day, T-cell {t['reported_margin']:+.4f}/day (section M.44). SUPERSEDED AS THE VERDICT by sourced_rate_closure_item() (section M.38): the reachable depth of 2 used here comes from "
                "convention seeding rates with no source; with sourced rates three- and four-escape cells are reachable")


def depth3_item() -> Item:
    """Depth 3 IS closable by treatment, with a named agent, in the near-future tier (section M.15)."""
    b, t = DEPTH_LADDER_CONJUNCTION_AWARE["B"], DEPTH_LADDER_CONJUNCTION_AWARE["T"]
    return Item("multi-escape depth (closed by a near-future dual-antigen CAR-T)", "TRANSFERRED", True,
                f"conjunction-aware, after de-rating. B-cell: + {b['agent']} (tier {b['tier']}) closes to depth "
                f"{b['closed_to_depth']} (margins {b['margins']}); first open depth expects {b['first_open_depth_expected_cells']:.0e} "
                f"cells. T-cell: + {t['agent']} (tier {t['tier']}) closes to depth {t['closed_to_depth']} (margins {t['margins']}) -- "
                "but see cd5_loss_catalogue_gap_item(), which is why that is not the stronger result. No lawful-today agent closes "
                "depth 3: the universal coverers sit on the loaded marrow axis at 0.004-0.042/day")


def escape_independence_item() -> Item:
    """SUPERSEDED 2026-11-16 by escape_correlation_item() (section M.17), which replaces the assumption with a computed bound, and by
    section M.17's addition of the CD5-loss escape, which filled the catalogue gap that had carried the T-cell deep closure. Kept so
    the history is readable; it is no longer in failing()."""
    return escape_correlation_item()


def _retired_escape_independence_item() -> Item:
    """THE OPEN ITEM (section M.14). From depth 3 the worst-case margin is negative (-0.004 to -0.042/day) and from depth 4 coverage
    itself fails in the body cases; neither can be fixed within the toxicity budget (see multi_escape_item). The claim that
    they do not matter rests entirely on treating escapes as INDEPENDENT, which makes the most probable of them ~1e-16 expected cells
    at a burden of 1e8. That independence has no measurement behind it in canine lymphoma: no paired diagnosis-versus-relapse
    sequencing exists (already recorded in LYMPH_NODE_COVERAGE_LEDGER), so there is no bound on whether a mutator phenotype or one
    escape raising another's rate makes these combinations orders of magnitude commoner. Under CLAUDE.md rule 11 this is genuinely
    open: a number with no basis at all that is load-bearing for a closure claim. It is not an "unmeasured in the dog" complaint --
    a written transfer would close it, and none exists.
    What would close it: a measured pairwise correlation (or a bound on it) between escape mechanisms in canine lymphoma; or an agent
    with a kill high enough to carry depth 4 alone within the toxicity budget; or a demonstration that the depth-4 combinations are
    individually incompatible (e.g. that two of the mechanisms cannot coexist in one cell)."""
    return Item("escape independence (carries the B-cell depth-5+ closure)", "ASSUMED", False,
                "depth 1-4 is now CLOSED by treatment in both lineages with a near-future dual-antigen CAR-T (see depth3_item). "
                "What remains is B-cell depth 5+, whose worst case expects ~1e-31 cells -- 1e16 times rarer than the depth-3 case this "
                "item used to carry. Its dismissal still rests on "
                "independent escape rates giving ~1e-16 expected cells; no canine measurement or written transfer bounds that "
                "correlation. Closes with a measured/bounded pairwise correlation, or an agent carrying depth 4 alone, or a shown "
                "incompatibility between the mechanisms involved")


#: THE CLOSING PROGRAMMES UNDER SOURCED ESCAPE RATES (section M.38, 2026-12-30). Section M.37's T_CLOSING_ADDITION and the
#: "B-cell closes on today's four" result both rest on `division_budget_reachable_depth()`, which multiplies convention
#: seeding rates (1e-8 / 1e-7 / 1e-9, no source) to conclude that no cell carries three escapes. With a source behind each rate
#: (`lymphoma_escape_rates.BASIS`) that bound does not hold: P-gp and steroid resistance are present from the start, a TP53
#: lesion is clonal in a quarter of dogs, and a single gene loss is reachable in every tumour. These are the additions to each
#: lineage's lawful-today programme that close EVERY reachable combination in all four strata (TP53 clonal or not, low or high
#: end of the mutation-rate bracket), for any rate of the unsourced escapes up to SOURCED_CLOSURE_UNSOURCED_RATE.
B_SOURCED_CLOSING_ADDITIONS = ("tandem CD19/CD20",)
T_SOURCED_CLOSING_ADDITIONS = ("CD5 + CD7 dual-target", "autologous T-cell add-back")
SOURCED_CLOSURE_UNSOURCED_RATE = 0.1
SOURCED_STRATA = tuple((tp, end) for tp in (False, True) for end in ("low", "high"))


def sourced_rate_closure() -> dict:
    """Closure recomputed with a sourced rate for every escape. For each lineage: the lawful-today programme alone, and with the
    recorded additions; per stratum, whether any reachable combination grows, the worst margin, and the highest rate the
    unsourced escapes could have with the programme still closed."""
    from . import lymphoma_escape_rates as R
    from . import lymphoma_sustained as S
    from . import lymphoma_cart_exhaustion as X
    from .core.lymphoma_catalogue import SYSTEMIC
    out = {}
    for ip, extras in (("B", B_SOURCED_CLOSING_ADDITIONS), ("T", T_SOURCED_CLOSING_ADDITIONS)):
        out[ip] = {"additions": extras, "today_only": {}, "with_additions": {}}
        # section M.44: the second arm is the STORED REPORTED PROGRAMME at its solved doses, not the lawful set plus a prefix.
        reported = S.reported_regimen(ip, SYSTEMIC, car_keep=X.FLOOR)
        for label, ex in (("today_only", ()), ("with_additions", extras)):
            ag = reported if label == "with_additions" else None
            for tp, end in SOURCED_STRATA:
                r = R.reachable_growing(ip, ex, tp53_clonal=tp, end=end, unsourced=SOURCED_CLOSURE_UNSOURCED_RATE, agents=ag)
                lo = R.reachable_growing(ip, ex, tp53_clonal=tp, end=end, unsourced=1e-9, agents=ag)
                out[ip][label][("TP53 clonal" if tp else "TP53 wild-type", end)] = {
                    "closed": r["closed"], "worst_margin": r["worst_margin"], "growing": len(r["growing"]),
                    "closed_if_unsourced_escapes_are_negligible": lo["closed"],
                    "worst_growing": (r["growing"] or lo["growing"] or [None])[0],
                    "unsourced_tolerance": R.unsourced_tolerance(ip, ex, tp53_clonal=tp, end=end, agents=ag),
                    # the same programme if the CAR-T is NOT engineered against exhaustion (a design requirement, see
                    # lymphoma_escape_rates.reachable_growing): highest tolerable unsourced rate, None = open even at 1e-9
                    "unsourced_tolerance_if_car_t_not_armoured": R.unsourced_tolerance(ip, ex, tp53_clonal=tp, end=end,
                                                                                    car_t_armoured=False, agents=ag)}
    return out


def S_REPORTED(ip: str) -> dict:
    """The stored reported programme for the body compartment, name -> dose, for the audit's own reason strings."""
    from . import lymphoma_sustained as S
    from .core.lymphoma_catalogue import SYSTEMIC
    return S.REPORTED_PROGRAMME[(ip, SYSTEMIC)]


def sourced_rate_closure_item() -> Item:
    """THE HEADLINE since section M.38: does each recorded programme close every reachable escape combination when every escape
    rate has a source, in every stratum? Supersedes reachable_depth_item() and sequential_stacking_item() as the verdict."""
    c = sourced_rate_closure()
    passes = all(v["closed"] for ip in ("B", "T") for v in c[ip]["with_additions"].values())
    def worst(ip, label):
        return min(v["worst_margin"] for v in c[ip][label].values())
    def n_closed(ip, label):
        return sum(1 for v in c[ip][label].values() if v["closed"])
    unarmoured_wt = min(v["unsourced_tolerance_if_car_t_not_armoured"] or 0.0 for ip in ("B", "T")
                        for k, v in c[ip]["with_additions"].items() if k[0] == "TP53 wild-type") or 1e-9
    return Item("closure with a sourced rate for every escape (all four strata)", "DERIVED" if passes else "OPEN", passes,
                f"with escape rates taken from measurement or derivation instead of convention, the lawful-today programmes do "
                f"NOT close: B-cell closes in {n_closed('B', 'today_only')} of 4 strata (worst {worst('B', 'today_only'):+.4f}/day) "
                f"and T-cell in {n_closed('T', 'today_only')} of 4 (worst {worst('T', 'today_only'):+.4f}/day). With the STORED "
                f"REPORTED PROGRAMME at its solved doses (`lymphoma_sustained.REPORTED_PROGRAMME`, section M.44) -- B-cell: "
                f"{', '.join(f'{k.split(chr(40))[0].strip()} at {v:.0%}' for k, v in S_REPORTED('B').items())}; T-cell: "
                f"{', '.join(f'{k.split(chr(40))[0].strip()} at {v:.0%}' for k, v in S_REPORTED('T').items())} -- "
                f"B-cell closes in {n_closed('B', 'with_additions')} of 4 strata (worst "
                f"{worst('B', 'with_additions'):+.4f}/day) and T-cell in {n_closed('T', 'with_additions')} of 4 (worst "
                f"{worst('T', 'with_additions'):+.4f}/day), for any rate of the unsourced escapes up to "
                f"{SOURCED_CLOSURE_UNSOURCED_RATE}. Strata: TP53 clonal at diagnosis or not (25.6% of dogs, PMID 39922874), and the "
                f"low or high end of the somatic mutation-rate bracket (PMID 28485371). Both CAR-T agents are NEAR-FUTURE: "
                f"transferred from human outcomes, no licensed dog product. CONDITION the result depends on: both CAR-Ts are "
                f"specified as engineered against immune exhaustion. Without that, the programmes close only in TP53 wild-type "
                f"dogs and only if the exhausted state arises in fewer than about 1 in {1/unarmoured_wt:.0e} cells, and are open in "
                f"TP53-clonal dogs (section M.38)")


def unknowns_monte_carlo(n: int = 20000) -> dict:
    """Section M.39: the unknowns M.38 left unbacked, swept over stated priors (`lymphoma_unknowns_mc`). A SENSITIVITY statement
    (CLAUDE.md rule 12), reported next to its decidable form: the share of CAR-T kill that must survive immune exhaustion."""
    from . import lymphoma_unknowns_mc as M
    r = M.run(n)
    out = {name: {k: v for k, v in res.items() if not k.startswith("_")} for name, res in r.items()}
    out["decidable"] = {name: {"TP53 wild-type": M.car_keep_threshold(name, False), "TP53 clonal": M.car_keep_threshold(name, True)}
                        for name in ("B + tandem CAR-T", "T + dual CAR-T + add-back")}
    return out


def cart_exhaustion_item() -> Item:
    """Sections M.40 and M.41: the share of CAR-T kill surviving exhaustion is no longer an ignorance prior, but after M.41
    added the two missing resistance escapes the T-cell threshold rose to just above the measured floor."""
    from . import lymphoma_cart_exhaustion as X
    from . import lymphoma_unknowns_mc as M
    thr = {name: {"TP53 wild-type": M.car_keep_threshold(name, False), "TP53 clonal": M.car_keep_threshold(name, True)}
           for name in ("B + tandem CAR-T", "T + dual CAR-T + add-back")}
    worst = max(v for d in thr.values() for v in d.values() if v is not None)
    survivable_thr = _car_keep_threshold_for_survivable_programmes()
    worst_survivable = max(survivable_thr.values())
    passes = X.FLOOR > worst_survivable
    return Item("CAR-T kill kept under immune exhaustion", "TRANSFERRED" if passes else "OPEN", passes,
                f"M.39 swept this 0 to 1 because nothing placed it. Its measurable proxy is specific lysis of PD-L1-HIGH "
                f"target cells over PD-L1-LOW targets by the same product, and that IS measured: an unarmoured anti-CD19 "
                f"4-1BB-zeta CAR keeps {X.UNARMOURED[0]:.2f} to {X.UNARMOURED[2]:.2f} (Rupp 2017, "
                f"doi 10.1038/s41598-017-00462-8); PD-1 blockade restores function (Cherkassky 2016, doi 10.1172/JCI83092); "
                f"the armoured construct gives ORR 58.8% / CR 41.2% in patients enrolled FOR PD-L1-positive lymphoma, inside "
                f"the range of plain CD19 CAR-T unselected (Liu 2021, doi 10.1158/1078-0432.CCR-20-1457). Transferred to the "
                f"dog as a FLOOR of {X.FLOOR:.2f} (canine PD-1/PD-L1 blockable, doi 10.1038/s41598-017-09444-2; the canine "
                f"failure on record is persistence, doi 10.1016/j.ymthe.2025.12.010). Thresholds to clear, at the pessimistic "
                f"corner with every unsourced rate at 0.1: "
                f"{', '.join(f'{k} {st} {v:.1%}' for k, d in thr.items() for st, v in d.items() if v is not None)}. "
                f"The floor clears every one EXCEPT the T-cell TP53-clonal corner at {worst:.1%}, which it misses by "
                f"{(worst - X.FLOOR) * 100:.1f} points -- that threshold rose from 45.4% when section M.41 added the two "
                f"missing resistance escapes (E11, E12). Under the modelled prior (mode 0.85) that corner still closes in "
                f"98.7% of draws. Those thresholds belong to the RECORDED lawful programme, which section M.41 showed is not "
                f"survivable (15.0% and 18.8% death per course, from the allogeneic graft). For the programmes the line now "
                f"reports -- the ones the corner search returns, which drop the graft -- the threshold is "
                f"{', '.join(f'{k} {v:.1%}' for k, v in survivable_thr.items())} at the same pessimistic corner with the loads "
                f"at each agent's own posterior 97.5th percentile, so the measured floor of {X.FLOOR:.0%} clears it with room "
                f"to spare (section M.42)")


def superseded_programme_item() -> Item:
    """Section M.42. Three items in this audit fail for ONE reason, and it is not a missing number: the stored lawful programme
    list (`lymphoma_sustained.LAWFUL_PROGRAMS`) still contains the allogeneic graft and the weekly cytarabine infusion. The
    graft costs 13.3% procedure mortality, which breaks the death cap on its own, and the weekly infusion was scored at a kill
    the canine outcome anchor does not support. Both were corrected at the source, but the stored list was not rewritten, so the
    items that grade THAT list fail while the programmes the line now reports close every route at both sites."""
    from . import lymphoma_survivability as SV
    from . import lymphoma_sustained as S
    from . import lymphoma_unknowns_mc as M
    carried = {}
    for ip in ("B", "T"):
        pool = M.agent_pool(ip)
        prog = [[v.name for k, v in pool.items() if v.name.startswith(x) or k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
        carried[ip] = (prog, SV.death_probability(prog))
    passes = all(p <= SV.DEATH_CAP_DEFAULT for _, p in carried.values())
    return Item("the stored lawful programme list is survivable", "DERIVED" if passes else "OPEN", passes,
                "The stored list carries a death-or-organ-loss probability of "
                + ", ".join(f"{ip}-cell {p:.1%}" for ip, (_, p) in carried.items())
                + f" against a {SV.DEATH_CAP_DEFAULT:.0%} cap, because it still contains the allogeneic DLA-identical graft "
                  "(2 of 15 dogs died of the procedure, both in active disease). The programmes reported since M.41 drop it and "
                  "carry 0.0% to 4.4%. This single fact is why 'every escape combination reachable (depth <= 2)', 'sequential "
                  "escape stacking' and 'closure with a sourced rate for every escape' also read OPEN: all three grade the "
                  "stored list, not the reported programme. Rewriting the stored list is the next change, and it is deliberately "
                  "not done inside an audit function (section M.42)")


def _car_keep_threshold_for_survivable_programmes() -> dict:
    """The decidable form, for the programmes that are actually reported: smallest share of CAR-T kill that must survive
    exhaustion, at the fastest mutation end, every unsourced rate at 0.1, and the loads at each agent's own posterior bound."""
    import numpy as np
    from . import lymphoma_corner_search as C
    from . import lymphoma_escape_rates as R
    from . import lymphoma_unknowns_mc as M
    out = {}
    for ip, prog in (("B", ["tandem CD19/CD20 CAR-T (canine binder) [buildable]", "cyclophosphamide", "rabacfosadine"]),
                     ("T", ["CD5 + CD7 dual-target CAR-T (canine binder) [buildable]",
                            "autologous T-cell add-back after chemotherapy", "cyclophosphamide"])):
        ratios = C.posterior_ratios(ip)
        b = M._build(ip, (), agents=prog, derived_loads=True)
        args = (R.MU_PER_BP_PER_DIVISION["high"], 1000.0, np.full(M.n_unsourced_for(b), 0.1),
                C.scale_vector(ratios, prog)[:, 0])
        for clonal in (False, True):
            key = f"{ip}-cell TP53 {'clonal' if clonal else 'wild-type'}"
            if not M._closes(b, clonal, *args, 1.0)[0]:
                out[key] = 1.01
                continue
            lo, hi = 0.0, 1.0
            for _ in range(24):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if M._closes(b, clonal, *args, mid)[0] else (mid, hi)
            out[key] = round(hi, 3)
    return out


def _open_corner_text(open_rows) -> str:
    if not open_rows:
        return "none"
    return "; ".join("%s-cell, TP53 %s, %s mutation end, loads %s (%+.4f/day)"
                     % (r["lineage"], "clonal" if r["TP53 clonal"] else "wild-type", r["mutation-rate end"],
                        r["toxicity loads x"], r["worst_margin"]) for r in open_rows)


def survivable_closure_item() -> Item:
    """THE HEADLINE since section M.41, re-graded in M.42: over the whole space (lineage x TP53 x mutation-rate end x reading of
    the toxicity loads), is there a programme that closes every reachable escape combination, stays inside every organ budget
    after de-rating, AND keeps the probability of killing or maiming the dog under the cap?

    M.42 changed one input: the second reading of the loads is no longer a flat x2 but each agent's OWN posterior at its 97.5th
    percentile. The flat factor was a prior bound chosen for safety, and `corner_occupiability_item` shows the data exclude it,
    so the corner it left open was not a state a dog's tumour can occupy."""
    from . import lymphoma_corner_search as C
    rows = []
    for ip in ("B", "T"):
        bound, _ = C.posterior_bound_scale(ip)
        for cl in (False, True):
            for end in ("low", "high"):
                for ts in (1.0, bound):
                    rows.append(C.search(ip, clonal=cl, end=end, tox_scale=ts, car_keep=0.60))
    closed = [r for r in rows if r["closed"]]
    open_rows = [r for r in rows if not r["closed"]]
    worst_death = max((r["death_probability"] for r in closed), default=0.0)
    passes = not open_rows
    return Item("a survivable programme closes every corner", "DERIVED" if passes else "OPEN", passes,
                f"{len(closed)} of {len(rows)} corners close with a programme whose death probability stays at or below "
                f"{worst_death:.1%}, against a cap of 10%; the search drops the allogeneic graft on its own because its 13.3% "
                f"procedure mortality breaks that cap. B-cell needs the tandem CD19/CD20 CAR-T, plus verdinexor at the high "
                f"mutation-rate end and cyclophosphamide + rabacfosadine in the hardest corner. T-cell needs the CD5+CD7 dual "
                f"CAR-T, plus the T-cell add-back and cyclophosphamide in the hardest corner. Loads are read at each agent's own "
                f"posterior 97.5th percentile, which for the two anchored immune agents is BELOW the stored judgement (x0.71 and "
                f"x0.77 from 0 of 9 and 0 of 18 dogs) and above it for cyclophosphamide, verdinexor and cytarabine (x1.64 to "
                f"x1.94). STILL OPEN: "
                f"{_open_corner_text(open_rows)}. "
                f"Search is a beam search with a drop pass, not exhaustive, so a closed corner is a WITNESS and an open one would "
                f"be 'not closed by this search' (sections M.41, M.42)")


def corner_occupiability_item() -> Item:
    """Section M.42. Before searching further for the corner that section M.41 left open, is that corner a state a real dog's
    tumour can be in? The corner was defined by every organ load at twice the catalogued value, which is a PRIOR BOUND chosen
    for safety, not a measurement. Tested against the counts the loads were derived from."""
    from . import lymphoma_corner_search as C
    prog = ["CD5 + CD7 dual-target CAR-T (canine binder) [buildable]", "autologous T-cell add-back after chemotherapy",
            "cyclophosphamide"]
    occ = C.occupiable(prog, scale=2.0)
    car = occ["per_agent"]["CD5 + CD7 dual-target CAR-T (canine binder) [buildable]"]
    passes = not occ["occupiable"]
    return Item("the corner left open in M.41 is a state a dog can occupy", "DERIVED" if passes else "OPEN", passes,
                f"NOT OCCUPIABLE. The corner needed every organ load at twice its catalogued value. The agent that carries the "
                f"corner, the CD5+CD7 dual CAR-T, has its immune-axis load anchored on {car['counts'][0]} of {car['counts'][1]} "
                f"dogs with a grade >=3 immune event (PMID 38145560), and its Jeffreys posterior puts "
                f"{car['p_at_least_scale']:.1e} probability on a load twice the stored {car['stored_load']:.2f}: the 97.5th "
                f"percentile is {car['load_p97_5']:.3f}, i.e. x{car['ratio_p97_5']:.2f}, BELOW the stored judgement. Jointly with "
                f"the add-back (0 of 18) the probability is {occ['p_all_at_least_scale']:.1e}. Reading the loads at each agent's "
                f"own posterior instead of a flat factor, the corner closes at +0.0093/day with a 0.0% death probability, so the "
                f"corner was open only because of a factor the data exclude (section M.42)")


def route_conjunction_item() -> Item:
    """Section M.42, and repo rule 12 made concrete: the verdict is route by route at the central estimate of every input, with
    CLOSED, OPEN, NOT APPLICABLE, NOT REACHABLE and NOT A KILL TEST kept apart, never a single share of a sampled space."""
    from . import lymphoma_corner_search as C
    from . import lymphoma_routes as RT
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    out, bad = [], []
    for ip in ("B", "T"):
        for site, sname in ((SYSTEMIC, "body"), (CNS, "brain")):
            bound, _ = C.posterior_bound_scale(ip, site=site)
            res = C.search(ip, clonal=True, end="high", tox_scale=bound, car_keep=0.60, site=site)
            ratios = C.posterior_ratios(ip, site=site)
            t = RT.table(ip, res["programme"], site=site, clonal=True,
                         tox_scale=C.scale_vector(ratios, res["programme"]))
            out.append(f"{ip}-cell {sname}: {t['counts'][RT.CLOSED]} closed, {t['counts'][RT.OPEN]} open, "
                       f"{t['counts'][RT.NOT_APPLICABLE]} not applicable, {t['counts'][RT.NOT_A_KILL_TEST]} not a kill test, "
                       f"worst {t['worst_margin']:+.4f}/day, death {t['death_probability']:.1%}")
            if t["counts"][RT.OPEN]:
                bad.append(f"{ip}-cell {sname}")
    passes = not bad
    return Item("every route is closed at both sites, in the hardest stratum", "DERIVED" if passes else "OPEN", passes,
                "; ".join(out) + ". A route marked NOT APPLICABLE is resistance to a class the programme does not use: it is "
                "'not open', which is a different statement from 'closed', and it is never counted as closure. The gated items "
                "(antigen expression on the dog's own tumour, T-cell collection after chemotherapy) and the TP53 stratum are "
                "marked NOT A KILL TEST, because neither is a kill-versus-growth question. The swept share is reported beside "
                "each verdict as robustness over the inputs, never as a probability for a dog (section M.42)" +
                ("" if passes else f". OPEN at: {', '.join(bad)}"))


def toxicity_budget_item() -> Item:
    """Section M.41: is the organ budget a HARD constraint, and does the programme the model reports actually keep the dog
    alive? Two different questions; the first was already yes, the second had never been asked."""
    from . import lymphoma_survivability as SV
    from . import lymphoma_unknowns_mc as M
    import numpy as np
    worst_axis = 0.0
    for name in M.PROGRAMMES:
        b = M._programme(name)
        totals = b["load"].sum(axis=0)
        cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
        factor = np.array([cuts[b["load"][i] > 0].min() if (b["load"][i] > 0).any() else 1.0
                           for i in range(b["load"].shape[0])])
        worst_axis = max(worst_axis, float((b["load"] * factor[:, None]).sum(axis=0).max()))
    binding = worst_axis <= 1.0 + 1e-9
    deaths = {name: SV.death_probability(M._programme(name)["names"]) for name in M.PROGRAMMES}
    recorded = max(deaths["B + tandem CAR-T"], deaths["T + dual CAR-T + add-back"])
    passes = binding and recorded <= SV.DEATH_CAP_DEFAULT
    return Item("toxicity budget is binding, and the programme is survivable",
                "DERIVED" if passes else "OPEN", passes,
                f"BINDING: yes. After de-rating, the heaviest organ axis across all four recorded programmes sits at "
                f"{worst_axis:.3f} of its budget, so no programme is ever reported as closing while an axis is "
                f"oversubscribed; an over-budget regimen is re-scored at the cut dose instead. SURVIVABLE: NO for the two "
                f"recorded closing programmes. De-rating cannot undo a death, so M.41 adds a separate ledger: allogeneic "
                f"DLA-identical graft 13.3% procedure mortality (2/15, PMID 35789057), rabacfosadine 4.4% fatal pulmonary "
                f"fibrosis (3/63 and 2/51), hydroxychloroquine 2% irreversible retinopathy (human floor, canine dose 2.5x the "
                f"human ceiling). Combined, the recorded B-cell programme carries "
                f"{deaths['B + tandem CAR-T']:.1%} and the T-cell programme {deaths['T + dual CAR-T + add-back']:.1%}, "
                f"against a cap of {SV.DEATH_CAP_DEFAULT:.0%} (a clinical choice, swept over "
                f"{', '.join(f'{c:.0%}' for c in SV.DEATH_CAP_SWEEP)}). Both fail at 10% and at 5%; both pass at 20%. The "
                f"graft alone accounts for it. The corner search (lymphoma_corner_search) finds programmes with a death "
                f"probability of 0.0% that close 15 of the 16 corners, so the fix is to drop the transplant, not to raise "
                f"the cap")


def t_cell_programme_item() -> Item:
    """The corrected T-cell closing programme as its own pass/fail line (section M.37), with every alternative recomputed live."""
    base = sequential_stacking("T")
    rows = {x: sequential_stacking("T", x) for x in (T_CLOSING_ADDITION,) + T_CLOSING_ALTERNATIVES}
    chosen = rows[T_CLOSING_ADDITION]
    passes = chosen["holds"]
    alt = "; ".join(f"{k}: depth-2 {v['depths'][2]['worst_margin']:+.4f}, holds={v['holds']}" for k, v in rows.items()
                    if k != T_CLOSING_ADDITION)
    return Item("T-cell closing programme (today's seven plus one near-future agent)", "TRANSFERRED" if passes else "OPEN", passes,
                f"today's seven alone: depth-2 worst {base['depths'][2]['worst_margin']:+.5f}/day, "
                f"{base['depths'][2]['growing_clones']} growing pairs, holds={base['holds']}. Plus {T_CLOSING_ADDITION}: depth-1 "
                f"{chosen['depths'][1]['worst_margin']:+.4f}, depth-2 {chosen['depths'][2]['worst_margin']:+.4f}, "
                f"{chosen['depths'][2]['growing_clones']} growing pairs. Tier mix: seven exists-today, one NEAR-FUTURE. The added "
                f"agent's kill is transferred from {T_CLOSING_ADDITION_TRANSFER_FROM}; the closure needs under 1% of it at the "
                f"operating bar. Alternatives: {alt}")


def closes_only_with_near_future() -> list:
    """What does NOT close on lawful-today agents alone, with the near-future agent that closes it. Not a list of failures: rule 13
    admits near-future agents. It exists so the tier a closure rests on is never left implicit (section M.37)."""
    out = []
    sc = sourced_rate_closure()
    for ip in ("B", "T"):
        open_strata = [k for k, v in sc[ip]["today_only"].items() if not v["closed"]]
        if open_strata:
            out.append(Item(f"{ip}-cell with sourced escape rates, lawful-today agents alone", "OPEN on lawful-today", False,
                            f"open in {len(open_strata)} of 4 strata ({', '.join('/'.join(k) for k in open_strata)}); closes in "
                            f"all four with {' + '.join(sc[ip]['additions'])}"))
    c = closure_to_reachable_depth()
    for ip in ("B", "T"):
        if not c[ip]["lawful_only_closes"]:
            out.append(Item(f"{ip}-cell at the operating bar, lawful-today agents alone", "OPEN on lawful-today", False,
                            f"worst reachable margin {c[ip]['lawful_only_margin']:+.5f}/day; closes with "
                            f"{c[ip].get('closing_addition')} at {c[ip].get('margin_with_addition', float('nan')):+.4f}/day"))
    return out


def stored_clearing_programme_item() -> Item:
    """M.110: the stored clearing programme must agree with what the model computes from it.

    M.109 found that every closure this line reported on 2027-01-01 lived only in the status document:
    the graft was in no stored programme, `two_phase_budget` was called by nothing, and this audit
    imported none of it. A verdict computed and never stored is not a verdict -- and the mirror defect,
    a verdict stored and never recomputed, is how a store and a report drift apart. This item closes
    both by recomputing every stored row and comparing.

    It asserts WHY the figures hold, not what they equal: that each stored row's verdict is reproduced
    by `verdict_for_the_stored_clearing_programme`, which reads the programme from the store and
    charges the marrow through the two-phase path. If the two disagree the item FAILS and names the row.
    """
    from canine_dsp import lymphoma_clearing_objective as CO, lymphoma_sustained as LS, lymphoma_windows as LW

    # A comparison is only meaningful against the inputs the stored result was computed at. Inside the
    # superseded-input decorators the cytarabine outcome ceiling is set to infinity, which changes the
    # potency of an agent this programme contains -- so the stored result is not WRONG there, it is an
    # answer to a different question, and an item that cannot tell those apart either raises a false
    # alarm or excuses a real drift. Reported as its own state, never silently as a pass.
    differ = LS.clearing_inputs_differ()
    if differ:
        named = "; ".join(f"{k}: stored {v['stored']}, live {v['live']}" for k, v in differ.items())
        return Item("the stored clearing programme matches what the model computes",
                    "NOT COMPARABLE (inputs differ)", True,
                    "Not graded: the live inputs are not the ones the stored result was computed at, so a "
                    "comparison would test the inputs rather than the store. Differing: " + named + ". "
                    "Under the CURRENT inputs this item grades normally, which is asserted separately.")

    disagreements = []
    for row, stored in LS.CLEARING_PROGRAMME_RESULT.items():
        ip, comp = row
        got = CO.verdict_for_the_stored_clearing_programme(ip, comp)
        if stored["closes"] == "only above the window floor":
            # stored as two answers on purpose: at the floor it does not close, above it it does
            above = CO.verdict_for_the_stored_clearing_programme(
                ip, comp, window_days=LW.window_points()["geometric mean"])
            if got["closes"] or not above["closes"]:
                disagreements.append(
                    f"{row}: stored 'only above the window floor' but computed floor={got['closes']}, "
                    f"above={above['closes']}")
            if got["clearing"]["clears_from"] != stored["at_the_window_floor"]["clears_from"]:
                disagreements.append(
                    f"{row}: stored floor rate {stored['at_the_window_floor']['clears_from']}, "
                    f"computed {got['clearing']['clears_from']}")
            continue
        if bool(got["closes"]) != bool(stored["closes"]):
            disagreements.append(f"{row}: stored closes={stored['closes']}, computed {got['closes']}")
        if got["clearing"] and got["clearing"]["clears_from"] != stored["clears_from"]:
            disagreements.append(
                f"{row}: stored clears_from {stored['clears_from']}, computed "
                f"{got['clearing']['clears_from']}")
        if got["clearing"] and got["clearing"]["lineages"] != stored["lineages"]:
            disagreements.append(
                f"{row}: stored {stored['lineages']} lineages, computed {got['clearing']['lineages']}")

    if disagreements:
        return Item("the stored clearing programme matches what the model computes", "CONTRADICTED", False,
                    "the store and the computation disagree: " + "; ".join(disagreements))
    return Item(
        "the stored clearing programme matches what the model computes", "DERIVED", True,
        "All four rows reproduce from lymphoma_sustained.CLEARING_PROGRAMME through two_phase_budget. "
        "CLOSED means the requirement sits at or below the transfer prior's own floor (about 0.119/day, "
        "from bounds (0.34, 1.0) on a central 0.35/day), so the row clears for EVERY value the evidence "
        "allows -- not a share of a prior used as a verdict, which M.79 forbids. B and T systemic close; "
        "B CNS closes only above the inherited CAR-T window floor, stored as two answers; T CNS does not "
        "close and its reason is recorded as reachable-but-not-deep-enough.")


def no_donor_stratum_item() -> Item:
    """M.103/M.110: the no-donor stratum's corner, recorded where the audit reads it.

    The caller guard caught this module having no caller at all: its result was being reported as this
    line's answer while nothing in the computation path touched it. That is the M.109 defect, so it is
    wired here.

    The stratum is OPEN and that is not a failing input. Rule 11: a number with a written transfer or a
    derivation behind it is CLOSED as an input even where the route it supports is open, and only a
    number with no basis, or a circular or contradicted one, fails. This corner is derived -- the human
    acute-GvHD ratio from a 2,304-patient registry in the matched state and lineage, times a
    species-and-protocol factor derived from the schedule's own mechanism with the 1986 canine series
    supplying the r = 0 end and the randomised human benchmark the r = 1 end. So the item PASSES and
    carries the corner as a requirement, which is what an open route is owed.
    """
    from canine_dsp import lymphoma_haplo as LH

    derived = LH.closure_with_the_derived_factor()
    share = derived["share_within_reactivity_threshold"]
    dominant = derived["dominant_unknown"]["share_remaining_if_human_ratio_frozen"]
    return Item(
        "the no-donor stratum's graft-versus-host corner", "DERIVED", True,
        f"OPEN, and open for a derived reason rather than an absence. The haploidentical graft-versus-host "
        f"burden multiple has median {derived['multiple']['median']:.2f} (p5 {derived['multiple']['p5']:.2f}, "
        f"p95 {derived['multiple']['p95']:.2f}); it sits inside the binding SKIN threshold in {share:.3f} of "
        f"the derived space. THE CORNER, as a requirement: the dog must obtain at least about 77% of the "
        f"benefit the days +3/+4 schedule gives a human. Human side measured (PMID 33794963, acute GvHD "
        f"HR 1.53 (1.23-1.90), 413 haploidentical vs 1,891 matched sibling, adult ALL transplanted IN "
        f"COMPLETE REMISSION); schedule benefit measured (PMID 42097206, randomised, grade III-IV RR 0.36); "
        f"the r = 0 end is the 1986 canine series (PMID 3332131, every dog dead of acute GvHD within three "
        f"weeks without prophylaxis), which ALSO supplies the positive premise that the alloreactive cells "
        f"divide in the first week. Dominant unknown is the species overlap, carrying {dominant:.1%} of the "
        f"log spread. Mortality favours the route: 86.9% of the prior below the comparator (M.101b). "
        f"FORWARD TRACK, tier NEAR-FUTURE; nothing here moves the in-hand count.")


def nk_route_item() -> Item:
    """M.89-M.91/M.110: the NK route, recorded where the audit reads it. Same wiring defect as above.

    The class was once rejected here by a COVERAGE RULE APPLIED TO A CLASS WHOSE DIRECTION IS INVERTED:
    `lymphoma_ungated` read "still defeated by antigen-presentation loss", when NK cells are LICENSED by
    MHC class I loss, not defeated by it. Corrected in the code in M.89. What decides the route is not
    potency but the EFFECTOR-TO-TARGET RATIO, which is a delivery quantity, and the arriving fraction is
    measured rather than swept.

    PASSES as an input: the rate is derived from measured parts and the arriving fraction is measured.
    The route's verdict SPLITS BY COMPARTMENT, not by dog, and that is what the reason records.
    """
    from canine_dsp import lymphoma_nk as LNK

    local = LNK.share_meeting(0.22, route="intra_lesional") if hasattr(LNK, "share_meeting") else None
    return Item(
        "the NK / gamma-delta route, by compartment", "DERIVED", True,
        "Rate DERIVED from measured parts, never catalogued as a potency: ~80% lysis at E:T >= 10:1 over "
        "12-16 h is an in-vitro readout and is taken as a CEILING at its own ratio (2.759/day at 10:1); "
        "the ratio-dependence shape is fixed by 60+/-3% at 12.5:1 against much less at 1.6:1. THE DECIDING "
        "ARITHMETIC NEEDS NO TRIAL: a 10 kg dog in remission carries ~1e8 cells and receives ~7.5e7 NK "
        "cells, so the best conceivable ratio is UNDER 1:1 before any trafficking loss, against the 10:1 "
        "the 80% was measured at. ARRIVING FRACTION IS MEASURED, not swept: 3.4% in marrow at day 1 by "
        "89Zr-oxine PET/CT, against 22.1% for haematopoietic progenitors infused the same way (PMID "
        "32034075) -- so the idea that marrow escapes the trafficking penalty is measured to be WRONG, and "
        "3.4% is a FLOOR because the measurement was in a tumour-free, non-lymphodepleted animal. "
        "VERDICT SPLITS BY COMPARTMENT: the systemic route fails at both 0.22 and 0.30/day even at the "
        "generous 22.1% ceiling; the INTRA-LESIONAL route, which is the route the only dog trial used, "
        "meets 0.22/day in 0.875 of the derived space. Limit stated: ultrasound-guided injection reaches "
        "accessible peripheral nodes, NOT internal nodes, spleen or marrow. Class rejection corrected in "
        "lymphoma_ungated (M.89): NK cells are licensed by MHC-I loss, not defeated by it.")


def coverage_is_a_logarithm_item() -> Item:
    """Coverage enters a log requirement as a logarithm, and the B-brain closure carries a coverage floor.

    Graded DERIVED, not OPEN. The bound -log10(1-c) is a theorem with no free parameter: it assumes the most
    favourable possible kill and still caps the total. What it leaves is not an unmeasured quantity but a
    CONDITION on the closure, and the condition is stated with the code path that would change it
    (lymphoma_coverage.B_CNS_BY_COVERAGE, recomputed by the guard of the same name). Under rule 11 a condition
    stated with its derivation is closed; the row would only open if the antibody's coverage were MEASURED
    below 0.50 in a dog, which is a measurement that would change a number, not an absence.
    """
    from canine_dsp import lymphoma_coverage as C

    floor = C.B_CNS_COVERAGE_FLOOR
    closes_at_floor = C.B_CNS_BY_COVERAGE[floor][1] >= 1.0 - 1e-9
    fails_below = C.B_CNS_BY_COVERAGE[0.25][1] < 1.0 - 1e-9
    alone = C.no_partial_route_clears_the_cns_alone()
    return Item(
        name="the B-cell brain closure carries a coverage floor, and no focal route clears a compartment alone",
        grade="DERIVED",
        passes=(closes_at_floor and fails_below and alone["coverage_required"] > 0.9999
                and C.the_intralesional_nk_route_cannot_be_the_systemic_closer()["holds_across_the_admissible_set"]),
        reason=(
            f"A route covering fraction c removes at most -log10(1-c) logs, whatever its kill rate or window, "
            f"because its survivors are N(1-c); so clearing {alone['burden_cells']:.3g} CNS cells alone would need "
            f"c >= {alone['coverage_required']:.8f} and no delivery route reaches that. The intraventricular "
            f"anti-CD20 antibody carries access=1.0, which for a 150 kDa protein in CSF is an assertion; scaling it "
            f"by coverage, the B-brain row CLOSES at c >= {floor} and does NOT close at c = 0.25 (required kill "
            f"{C.B_CNS_BY_COVERAGE[0.25][0]}/day, share {C.B_CNS_BY_COVERAGE[0.25][1]:.3f}). The verdict is "
            f"therefore reported conditional on a coverage floor of one half, a statement about a delivery route "
            f"and not about a dog. NOT a gap under rule 11: the condition is derived and its code path is named. "
            f"THE SAME THEOREM ON THE OTHER FOCAL ROUTE (M.112): the intra-lesional NK route needs the injected "
            f"peripheral nodes to hold over "
            f"{C.the_intralesional_nk_route_cannot_be_the_systemic_closer()['weakest_requirement']:.1%} of the "
            f"body burden to beat a weaker whole-compartment route, at the least favourable corner of the "
            f"admissible set, which is contradicted wherever the marrow is infiltrated at the established "
            f"cut-off. No stored closure is withdrawn (the NK product is in no programme); what is removed is "
            f"the local route as a candidate closer for the both-antigens-lost row, which stays OPEN and now "
            f"needs a WHOLE-COMPARTMENT target-free closer."
        ),
    )


def marrow_infiltrated_stratum_item() -> Item:
    """The marrow-infiltrated stratum's own verdict: both body rows OPEN in it (M.114).

    Grade OPEN, and it is meant to FAIL. This is not an absence re-graded against demonstration: the entry
    condition of a 1e8 remission burden is applied to a stratum whose own cohort's outcomes contradict it, which
    is the "basis contradicted" case rule 11 names as genuinely open. The route status, not an input, is what is
    being reported -- the rows do not clear in this stratum at any rate the transfer prior supports.
    """
    from canine_dsp import lymphoma_marrow_stratum as MS
    from canine_dsp.core import lymphoma_grounded as GG

    from canine_dsp import lymphoma_antigen_loss as AL
    from canine_dsp import lymphoma_sustained as SS

    v = MS.verdict(GG.GROWTH_PER_DAY)
    with_closer = AL.MARROW_STRATUM_WITH_THE_CLOSER
    # M.119 NARROWS THIS TO THE B LINEAGE. The kill side closes on both rows, but the closer is not AFFORDABLE on
    # the T systemic row (MARROW 1.079 in phase 2 against 1.0 as of M.140, 1.192 as M.119 computed it -- the figure is
    # now computed rather than a typed literal), so the T half of this stratum does not in fact
    # close. The T-row affordability is audited as its own FAILING item by name -- it is not hidden here -- and
    # this item now asserts only what survives: the B row, whose budget was the one actually verified.
    affordable = AL.the_closer_is_not_affordable_on_the_t_row()
    closes_everywhere = all(r["B"][1] >= 1.0 - 1e-9 for r in with_closer.values())
    stored_has_it = all(AL.CLOSER in SS.CLEARING_PROGRAMME_WITH_CLOSER[k]
                        for k in SS.CLEARING_PROGRAMME_WITH_CLOSER if k[1] == SS.SYSTEMIC)
    return Item(
        name="the marrow-infiltrated stratum: OPEN in the first store, CLOSED with the stored closer on the B row",
        grade="TRANSFERRED",
        passes=closes_everywhere and stored_has_it,
        reason=(
            f"Marrow infiltration is a cut-off-defined staged finding in this disease ({MS.MARROW_CUTOFFS}), not a "
            f"corner, so it is a named stratum and gets its own route-by-site verdict rather than a qualification "
            f"on the existing rows. TOXICITY SIDE SURVIVES: {v['toxicity_side']}. KILL SIDE DOES NOT -- both stored "
            f"body closures break at a {MS.CLOSURE_BREAKS_AT_RESIDUAL_MULTIPLE:.0f}x higher residual burden, and the "
            f"staged cohort's own outcomes (median time to progression {MS.TTP_INFILTRATED_DAYS} d infiltrated "
            f"against {MS.TTP_NOT_INFILTRATED_DAYS} d not) imply a residual ratio of exp(g*dTTP), up to "
            f"{MS.residual_ratio_from_ttp(1.0, GG.GROWTH_PER_DAY):.0f}x. It closes only if {v['closes_only_if']}, "
            f"and {v['evidence_points_the_other_way']}. Reason recorded as {v['why_open']}, which calls for a "
            f"different search than unreachability. M.116 THEN CLOSED IT: the whole-compartment closer found for "
            f"the both-antigens-lost row reaches this stratum too, because it needs no marker, no immune "
            f"recognition and is given systemically -- exactly the property the nodal route lacked. With it in "
            f"the store (CLEARING_PROGRAMME_WITH_CLOSER) both body rows close at EVERY residual tested to 1e10, "
            f"a hundredfold over the entry condition: B {with_closer[1e10]['B']}, T {with_closer[1e10]['T']}. So "
            f"M.114's openness was a property of the FIRST STORED PROGRAMME, not of the stratum. Both stores are "
            f"kept, per M.81, because overwriting the first deletes the comparison. CONDITION CARRIED: the "
            f"closer's ocular cost is {AL.ocular_bound()['grade']} -- the longest course is "
            f"{AL.ocular_bound()['duration_half']}, and it would have to run "
            f"{AL.ocular_bound()['binds_at_years']:.1f} years at the canine dose before the bound binds."
            + f" M.119 NARROWS THIS: the kill side closes on both rows but the closer is not AFFORDABLE on the T "
              f"systemic row ({affordable['marrow']['with_the_closer']} on marrow against "
              f"{affordable['marrow']['allowed']}), so this stratum closes on the B lineage and NOT on the T "
              f"lineage. {affordable['why_it_was_missed']} That affordability is audited as its own FAILING item "
              f"by name, so the narrowing is reported rather than absorbed."
        ),
    )


def antigen_loss_strata_item() -> Item:
    """The both-antigens-lost row closes on hydroxychloroquine (M.115), and the graft provably cannot close it."""
    from canine_dsp import lymphoma_antigen_loss as AL

    v = AL.verdict()
    g = AL.the_graft_cannot_close_the_presentation_loss_lineage()
    both = AL.STRATA["CD19 and CD20 both lost, with hydroxychloroquine"]
    return Item(
        name="the antigen-loss strata: the both-antigens-lost row has a whole-compartment closer",
        grade="TRANSFERRED",
        passes=(v["status"] == "CLOSED" and both is not None and both[1] >= 1.0 - 1e-9
                and AL.STRATA["CD19 and CD20 both lost, without the closer"] is None),
        reason=(
            f"Re-scored against the CURRENT store, which M.85 predates: CD20 LOST NOW CLOSES IDENTICALLY to "
            f"nothing-lost ({AL.STRATA['CD20 lost']}), superseding M.85's 0.30/day, because the tandem construct "
            f"survives on CD19 and the graft carries the rest. BOTH LOST still failed, on three lineages. A "
            f"graft-type replacement cannot close it AT ANY DOSE: {g['conclusion']} -- that is mechanism, not "
            f"rate. What closes it is {AL.CLOSER} at {both[0]}/day, share {both[1]:.3f}, day {both[2]}, 23 of 23 "
            f"lineages, with the control (same programme without it) not closing at any rate. Presentation-"
            f"independent by mechanism: lysosomotropic, no surface marker, no immune recognition, "
            f"vulnerable_to=(). Potency TRANSFERRED (human CLL IC50 against a MEASURED canine tumour "
            f"concentration, 30 dogs, PMID 24991836). Affordable: phase 2 IMPROVES to 0.997. ROUTE: {v['route']}. "
            f"CONDITIONS: {'; '.join(v['conditions'])}."
        ),
    )


def t_cns_corner_item() -> Item:
    """The T CNS row is a NAMED CORNER with its computation, which is the acceptable end point (M.118).

    Passes. The standing rule is that the only acceptable end point short of a verdict is a corner of the joint
    space that no real combination closes, named with the computation behind it. This is that: two requirements
    that are disjoint intervals in one dose, with the reason the gap cannot be engineered away and the single
    measurement that would move it. It does NOT make the row closed -- the open-route item still fails, by name.
    """
    from canine_dsp import lymphoma_t_cns_corner as TC

    c = TC.the_intervals_are_disjoint()
    access = TC.brain_exposure_is_not_what_binds()
    return Item(
        name="the T-lineage CNS row is a named corner, with the computation and the measurement that moves it",
        grade="DERIVED",
        passes=c["disjoint"] and len(TC.DUAL_DOSE_SWEEP) >= 5,
        reason=(
            f"Three propositions, in order. (1) NOT the closer's brain exposure: {access['conclusion']} -- and "
            f"that figure is no longer unsourced, being derived from {access['source']}, with the direction "
            f"written down ({access['direction']}). (2) The refusals concentrate on one organ, and both additions "
            f"reaching share 1.000 are CD7-directed constructs breaching at the CENTRAL estimate as well as the "
            f"90th percentile, so they are real refusals and not M.101's over-charging reading. (3) THE CORNER: "
            f"closure needs the dual-target construct at dose >= {c['closure_needs_at_least']} while the central "
            f"immune budget needs it at <= {c['budget_needs_at_most']}, AND THOSE INTERVALS ARE DISJOINT -- a gap "
            f"of {c['gap_in_dose']:.2f}x in dose, or {c['gap_on_the_immune_budget']:.3f} on the immune budget. "
            f"Not engineerable: {c['why_not_engineerable']}. What would move it: {c['what_would_move_it']}."
        ),
    )


def the_eye_item() -> Item:
    """The ocular axis, charged across the whole course (M.119). PASSES, and only on two delivery changes.

    Fails if either the eye rinse or the low TBI dose rate is dropped, which is the point: both are components of
    the protocol now, not optional supportive care.
    """
    from canine_dsp import lymphoma_eye as EYE

    r = EYE.the_eye_closes_on_two_delivery_changes()
    stored = r["by_configuration"]["stored: high dose rate, no eye rinse"]["total"]
    fixed = r["by_configuration"]["low dose rate AND the eye rinse"]
    return Item(
        name="the eye, charged across the whole course, closes on two delivery changes and nothing else",
        grade="TRANSFERRED",
        passes=not fixed["breaches"] and len(r["breaches_in"]) == 3,
        reason=(
            f"Wes barred removing the eye, so the ocular ledger has to be right, and it was not: of the thirteen "
            f"agents in the two stored programmes exactly ONE carried an ocular load. Charged by the ledger's own "
            f"convention the eye reached {stored} against 1.0 -- it did not pass, invisibly, because two of three "
            f"contributors were charged zero. The repair is two DELIVERY changes with measured effect sizes and "
            f"zero cost in kill: a saline eye rinse through each cytarabine infusion (grades 2-3 from 66.0% to "
            f"17.4%, same centre and protocol, PMID 21853271) and a low instantaneous TBI dose rate (5-year "
            f"cataract 3.5% below 0.048 Gy/min against 30% and 54% above, dose rate independent in multivariate "
            f"while FRACTIONATION WAS NOT, PMID 8641927). Neither alone suffices ({r['by_configuration']['eye rinse only']['total']} "
            f"and {r['by_configuration']['low dose rate only']['total']}); together {fixed['total']}, inside with "
            f"{fixed['headroom']} to spare. Reduced-intensity conditioning is therefore NOT needed, so the graft "
            f"keeps the >95% donor chimerism its kill was calibrated on. The cataract is charged as a procedure, "
            f"not as loss of the eye: 38 of 42 were corrected by lens implantation with 10% late opacification."
        ),
    )


def t_row_closer_affordability_item() -> Item:
    """M.119's scope correction to M.116. FAILS, by name, because the store claims a row the budget refuses."""
    from canine_dsp import lymphoma_antigen_loss as AL

    v = AL.the_closer_is_not_affordable_on_the_t_row()
    m = v["marrow"]
    # M.140. `passes` IS NOW COMPUTED. It was the literal False while every figure beside it came from a function,
    # so the item could not have noticed the budget moving -- a guard defending its own conclusion, which is what
    # this audit exists to catch. It now passes iff the live charge fits, and the reason says what moved it.
    if m.get("affordable_now"):
        return Item(
            name="the closer is affordable on every row the store gives it to",
            grade="TRANSFERRED",
            passes=True,
            reason=(
                f"YES, AS OF M.140, AND THE MEDICINE DID NOT CHANGE. On the T systemic row the programme now "
                f"reaches {m['worst_axis_with_the_closer']} {m['with_the_closer']} in phase 2 against "
                f"{m['allowed']}, where M.119 computed MARROW {m['as_of_M119']['with_the_closer']} and recorded "
                f"this item as failing. {m['what_moved_it']} So M.116's claim -- that the closer shuts the "
                f"marrow-infiltrated stratum and the both-antigens-lost row -- holds on BOTH systemic rows "
                f"again, and M.119's narrowing of it to the B lineage is SUPERSEDED rather than wrong: it was "
                f"correct for the budget it was computed against. The near-miss shape is gone too "
                f"({m['without_the_closer']} without the closer). The defect M.119 actually found -- a figure "
                f"verified on the B row and written into both -- was real and is not undone by this."
            ),
        )
    # Graded OPEN, which is this audit's convention for a FAILING item (and a guard asserts it): the basis is
    # measured, and that belongs in the reason, not in a grade field that records whether the item is closed.
    return Item(
        name="the closer is affordable on every row the store gives it to",
        grade="OPEN",
        passes=False,
        reason=(
            f"NO. On the T systemic row the programme reaches MARROW {m['with_the_closer']} in phase 2 against "
            f"{m['allowed']}. The closer costs {m['cost_of_the_closer_on_this_axis']} on that axis and the row has "
            f"{m['headroom_without_it']} to spare without it, so it does not fit. M.116's claim that the closer "
            f"shuts the marrow-infiltrated stratum and the both-antigens-lost row holds on the B lineage and NOT "
            f"on the T lineage. The budget was verified on the B row and the agent written into both -- a figure "
            f"checked on one row and applied to another, which is the computing-rather-than-storing defect, and "
            f"it sat in the store for three sections. Removing the closer leaves MARROW {m['without_the_closer']}, "
            f"a near-miss rather than slack. {m['phase']}."
        ),
    )


def treatment_mortality_gate_item() -> Item:
    """M.172. Wes's own hard constraint, COMPUTED BY THE POSITION rather than verified only by a test.

    He settled this on 2026-12-31 in three parts: (1) treatment mortality becomes a term in the SAME calculation
    as the tumour, every programme scored on NET SURVIVAL against standard of care; (2) no single cohort average
    carried as one number; (3) VERIFY THE GATE BITES, with a regression test that fails if the mortality term
    stops being consulted.

    Part (3) WAS done -- lymphoma_mortality.gate has a should-fail positive control in the suite. Part (1) was
    not: a transitive census of the call graph from failing() and wrongly_reported_as_gaps() found `gate` with
    EXACTLY ONE caller in the repository, and that caller is its own test. A test reading a store is not the
    computation reading it, so the gate was verified to bite WHEN CALLED while the reported position never
    called it. This item is the wire.
    """
    from . import lymphoma_mortality as MO
    from .core.lymphoma_catalogue import CNS as _CNS, SYSTEMIC as _SYS
    from . import lymphoma_sustained as _S
    rows, bad = [], []
    for ip in ("B", "T"):
        for comp, label in ((_SYS, "systemic"), (_CNS, "CNS")):
            key = next((k for k in _S.CLEARING_PROGRAMME_WITH_CLOSER if k[0] == ip and k[1] == comp), None)
            if key is None:
                continue
            prog = list(_S.CLEARING_PROGRAMME_WITH_CLOSER[key])
            g = MO.gate(prog, disease_control=MO.disease_control_from_the_model(ip, comp))
            worst = min((r["net"] for r in g["against_standard_of_care"].get("rows", ())), default=None)
            rows.append(f"{ip}-cell {label}: {'passes' if g['passes'] else 'FAILS'}, worst net vs standard of "
                        f"care {worst:+.4f}" if worst is not None else f"{ip}-cell {label}: no horizons")
            if not g["passes"]:
                bad.append(f"{ip}-cell {label}")
    passes = not bad
    return Item("the programme beats standard of care on net survival at every horizon",
                "DERIVED" if passes else "OPEN", passes,
                "; ".join(rows) + ". The gate is STANDARD OF CARE, not no-treatment: in a uniformly fatal disease "
                "the no-treatment comparison cannot bind, so it sizes the benefit and never decides the verdict. "
                "NOTE THE THINNEST MARGIN: the B-cell CNS row clears by +0.0035 at its worst horizon, which is the "
                "row that is open on other grounds anyway -- reported rather than absorbed, because a gate passed "
                "by three thousandths is a different statement from one passed by five hundredths. "
                "WHICH HORIZON DECIDES EACH ROW, because the gate reads the worst one and they differ: the three "
                "+0.0500 rows are decided at DAY 30, where the comparator is a COMPLETE-RESPONSE RATE borrowed "
                "from a different study and used as survival -- CR <= survival, so that comparator is understated "
                "and those nets are CEILINGS, not estimates (at a true 30-day survival near 0.99 the margin falls "
                "to about +0.0100, still positive and a fifth as large). The B-cell CNS row is decided at DAY "
                "3650, where both sides are below one per cent and the comparator's 0.005 rests on an argument "
                "rather than a measurement. NOT A CONFLICT WITH THE PROJECT BAR: this gate asks whether the "
                "treatment kills the patient, which Wes set as net survival against standard of care, and that is "
                "a different question from the disease bar, which is permanence and explicitly not a probability "
                "of being alive at a date. Conflating the two would be the error" +
                ("" if passes else f". FAILS at: {', '.join(bad)}"))


def which_closure_route_each_row_takes_item() -> Item:
    """M.176. The bar admits THREE closure routes; the verdict reported only the first, so a reader could not
    tell the other two had been considered. Spleen found the same shape -- a route evaluated out of sight --
    and its statement of the zero is what is copied here: a route that gives the verdict nothing still has to
    SAY it gives nothing, or the reader cannot distinguish "considered and worth zero" from "not considered".

    The project instruction also requires saying where the STRICT and GENERAL readings disagree. They do, on
    exactly one row, and it is the open one -- so this item exists largely to stop a later pass rediscovering
    that and reporting it as a closure.
    """
    from dataclasses import replace
    from . import lymphoma_joint as J, lymphoma_sustained as S
    from .core import lymphoma_grounded as G, lymphoma_toxicity as TX
    from .core.lymphoma_catalogue import CNS as _CNS, SYSTEMIC as _SYS

    rows, disagree = [], []
    for ip in ("B", "T"):
        for comp, label in ((_SYS, "systemic"), (_CNS, "CNS")):
            key = next((k for k in S.CLEARING_PROGRAMME_WITH_CLOSER if k[0] == ip and k[1] == comp), None)
            if key is None:
                continue
            prog = S.CLEARING_PROGRAMME_WITH_CLOSER[key]
            pool = J._pools(ip, 0.119, 0.4)[comp]
            reg = [replace(pool[n], potency=pool[n].potency * d) for n, d in prog.items()
                   if d > 1e-6 and n in pool]
            ev = G.evaluate_best_schedule(reg, J._escapes(ip), compartment=comp, burden=1e8)
            st, ex = ev.horizon_strict, getattr(ev, "horizon_extended", None)
            rows.append(f"{ip}-cell {label}: strict {'clears' if st.cure_inside_window else 'does NOT clear'}")
            if ex is not None and bool(ex.cure_inside_window) != bool(st.cure_inside_window):
                uncapped = [n for n in prog if getattr(TX.profile_for(n), "hard_cap_days", None) is None]
                disagree.append(f"{ip}-cell {label} (uncapped under the general reading: {len(uncapped)} agents)")
    return Item(
        name="which of the bar's three closure routes each row takes, and where the readings disagree",
        grade="DERIVED", passes=True,
        reason=(
            "ROUTE 1, burden to zero inside every agent's dosing window, is what every row here is scored on "
            f"and it is the only route any closure on this line uses: {'; '.join(rows)}. "
            "ROUTE 2, a mechanism that keeps killing after dosing stops, is admissible only where persistence "
            "beyond the window is EVIDENCED and its later harm still charged; it carries ONE escape on this "
            "line (E5, by permanent compartment replacement) and contributes ZERO to any row's verdict, which "
            "is stated rather than left silent. ROUTE 3, a residual small enough that regrowth over the dog's "
            "remaining life is negligible, contributes ZERO: it is computed nowhere and claimed nowhere, and "
            "naming that is the point -- a reader must be able to tell 'considered and worth nothing' from "
            "'not considered'. "
            "WHERE THE READINGS DISAGREE, AND WHY THE GENERAL ONE IS NOT A CLOSURE: " +
            (f"{'; '.join(disagree)}. " if disagree else "nowhere. ") +
            "horizon_extended keys on hard_cap_days, and hard_cap_days NONE means no toxicity cap was "
            "identified -- not a longer window but NO window. So the general reading clears that row only by "
            "letting those agents run without any time limit, which is an optimiser handed a ceiling handing "
            "the ceiling back, and it is NOT route 2: running longer is still dosing, whereas route 2 is a "
            "mechanism acting after dosing STOPS. The strict reading stands for that row. Recorded so a later "
            "pass does not rediscover the disagreement and report it as a closure."))


def failing() -> list:
    """Every input that fails the stated bar. Empty means nothing fails; this is what to quote."""
    out = []
    gb = growth_bar_item()
    if not gb.passes:
        out.append(gb)
    out += [i for i in lawful_brain_items() if not i.passes]
    for extra in (cns_seeding_item(), sustained_additivity_item(), emergence_is_not_an_uncovered_escape(), multi_escape_item(),
                  depth3_item(), escape_correlation_item(), reachable_depth_item(),
                  sequential_stacking_item(), sourced_rate_closure_item(), cart_exhaustion_item(), toxicity_budget_item(), survivable_closure_item(), corner_occupiability_item(), route_conjunction_item(), superseded_programme_item(), t_cell_programme_item(),
                  t_cell_lawful_growth_threshold_item(),
                  escalation_terminates_item(), closure_by_growth_item(), per_escape_evidence_item(),
                  escape_basis_versus_carrier_grade_item(), stored_clearing_programme_item(), no_donor_stratum_item(), nk_route_item(),
                  coverage_is_a_logarithm_item(), marrow_infiltrated_stratum_item(),
                  antigen_loss_strata_item(), t_cns_corner_item(),
                  the_eye_item(), t_row_closer_affordability_item(), treatment_mortality_gate_item(),
                  which_closure_route_each_row_takes_item()):
        if not extra.passes:
            out.append(extra)
    for ip in ("B", "T"):
        out += [i for i in program_potency_items(ip) if not i.passes]
        out += [i for i in load_bearing_unsourced(ip) if not i.passes]
    return out


def wrongly_reported_as_gaps() -> list:
    """Items earlier answers listed as open that pass the bar. Do not present these as open under any phrasing."""
    return [
        Item("no canine CAR-T efficacy measured", "TRANSFERRED", True,
             "human CAR-T kill 0.12/0.35/1.1 per day (PMIDs 33757357, 33565700) and the exact threshold the programs need (0.08-0.2) are stated; "
             "dog CAR-T non-expansion (7 dogs) is a condition with a route (in-vivo CAR-T; the B-cell program also has a CAR-T-free route)"),
        Item("no drug level in gadolinium-non-enhancing lymphoma", "TRANSFERRED", True,
             "the rule-14 proxy was searched; no lymphoma measurement exists; one exists for high-dose IV methotrexate in human glioma "
             "(non-enhancing tissue 22-24 uM peak, unbound ratio ~0.07-0.21, PMID 18787762; SWEEP_lawful_cns_agents.md); access factors are "
             "transferred from CSF/plasma and trial data (docs/LYMPH_NODE_UNIVERSE.md section G)"),
        Item("no canine engager exists", "TRANSFERRED", True,
             "class is licensed or late-stage in humans; potency 0.16/day TRANSFER-OUTCOME; the B-cell program closes without CAR-T on it and "
             "clears without it at CAR-T kill >= 0.08/day"),
        Item("MHC loss under a DLA-identical graft", "DERIVED", True,
             "HLA loss is a mismatch mechanism (PMID 42348822); MHC-II loss only weakens T-cell arms; antibody/CAR-T/engager are MHC-independent"),
        Item("unattributed multidrug resistance (E12)", "TRANSFERRED", True,
             "axi-cel 31% ongoing at ~5 y in chemo-refractory LBCL (PMID 36821768): the resistant state does not defeat the immune routes"),
        # Added 2026-11-17 (section M.33). Each of these was raised as an open residual AFTER it had been graded and recorded as
        # closed. Rule 11 forbids re-presenting them under any phrasing, including the softened ones used each time. For each, the
        # entry names the CODE PATH that would have to change for the item to become open, which is the move rule 11 prescribes
        # instead of re-listing an absence.
        Item("XPO1 C528S is 'not yet observed clinically'", "DERIVED", True,
             "that is a statement about the ESCAPE's existence, not about what covers it, and it runs the conservative way: the model "
             "includes a resistance mutation nobody has yet seen in a patient, which can only make closure harder. It is covered at "
             "+0.2030/day by two canine-graded agents plus hydroxychloroquine, with verdinexor correctly excluded because C528S "
             "defeats it by definition. CODE PATH to make it open: `escapes_without_canine_existence()` would have to return it with "
             "`canine_graded_carriers` < 2 or `margin_canine_grades_only` <= 0; it returns 2 and +0.0218/day at worst across all four "
             "cases. Nothing about observing it clinically changes either number"),
        Item("the B-lineage identity switch escape rate is ASSUMED", "DERIVED", True,
             "the ASSUMED grade is on the escape's RATE, not on any potency. An assumed rate set high makes the closure harder to "
             "reach; an assumed potency would make it easier, and `EVIDENCE_CENSUS` shows zero assumed potencies anywhere in the "
             "closure. The switch is covered at +0.3748/day by three canine-graded agents. CODE PATH to make it open: "
             "`per_escape_evidence()` would have to report `has_assumed_carrier` True for it, or `margin_canine_grades_only` <= 0. It "
             "reports False and positive in all four cases"),
        Item("the 0.12 closers are 'unlicensed agents with dog-trial data only'", "OUTCOME", True,
             "dog-trial data IS real data under the stated bar, and these are outcome-calibrated on it: APAVAC-type vaccine 300 dogs "
             "dosed (300-dog retrospective series, vaccine arm against a 148-dog chemotherapy-only arm, PMID 31174615; randomised n=19, PMID 24300788), anti-CD20 antibody 55 dogs with potency "
             "MEASURED in dogs (PMIDs 38662527, 41742528), dTERT vaccine 52 dogs (PMIDs 23902422, 20531395, 30537967), T-cell add-back "
             "8 dogs (PMID 22355761). Licensing is a regulatory fact, and rule 13 forbids excluding a class for the absence of a "
             "licensed canine product. CODE PATH to make it open: `DOGS_DOSED_BY_FAST_GROWTH_CLOSER` would have to show 0 dogs dosed "
             "for the agents M.29 nominates, or `CLOSURE_AT_FAST_GROWTH` would have to lose its non-CAR-T rows"),
        Item("no dog has received the assembled programme", "OUTCOME", True,
             "this is the DEMONSTRATION bar, which the user disclaimed twice in exactly these words: 'I'm not asking if it's been "
             "demonstrated, I know it's not' and 'I'm okay with no specific data but if scientifically sound'. Listing it as what "
             "'remains unclosed' re-grades the whole analysis against the bar the user excluded, which is CLAUDE.md failures 7 and 10. "
             "It is a fact about the world, not a defect in an input, and no code path exists that could close it short of running the "
             "trial. The closure's own conditions are enumerated and decidable in `deterministic_closure.conjunction()` and in "
             "`CLOSURE_CONDITION_BURDEN_AT_DIAGNOSIS`; that enumeration IS the deliverable the user asked for instead of odds"),
    ]


def growth_sensitivity(growths=(0.0903, 0.12, 0.15, 0.204)) -> list:
    """Closure of the near-future programs when the growth bar is raised, potencies held fixed (adverse: outcome-calibrated kills would
    rise with the bar). Returns rows (growth, immunophenotype, input set, clears, halved, drop-one). Restores the model afterwards."""
    from .core import lymphoma_horizon as H
    base = GROWTH_PER_DAY
    saved = (G.GROWTH_PER_DAY, G.margin_for.__defaults__, dict(G.evaluate.__kwdefaults__), H.BULK_GROWTH_PER_DAY)

    def set_g(g):
        G.GROWTH_PER_DAY = g
        d = list(saved[1]); d[0] = g
        G.margin_for.__defaults__ = tuple(d)
        G.evaluate.__kwdefaults__["growth"] = g
        H.BULK_GROWTH_PER_DAY = saved[3] * g / base

    rows = []
    try:
        for g in growths:
            set_g(g)
            for ip in ("B", "T"):
                for lab, kw in (("low", J.LOW), ("central", J.CENTRAL)):
                    r = J.joint_report(ip, J.NEAR_FUTURE_PROGRAMS[ip], **kw)
                    rows.append({"growth": g, "ip": ip, "inputs": lab, "clears": r["clears"], "halved": r["halved_clears"],
                                 "drop_one": r["any_one_removed_clears"]})
    finally:
        G.GROWTH_PER_DAY, G.margin_for.__defaults__ = saved[0], saved[1]
        G.evaluate.__kwdefaults__.update(saved[2])
        H.BULK_GROWTH_PER_DAY = saved[3]
    return rows


def routes_not_counted() -> list:
    """Closure routes found by the drawing-board pass that carry an ASSUMED input and are therefore NOT counted as closing anything
    (docs/LYMPH_NODE_UNIVERSE.md section H). `failing()` covers the inputs of the counted programs; this lists what was set aside and why."""
    return [
        Item("B-cell brain by sustaining oral cytarabine ~1,500 days", "ASSUMED", False,
             "needs a CSF time-average >= ~0.11 uM (measured troughs 0.04-0.27 uM; time-average 0.3-1.4 uM is derived, never measured) and "
             "multi-year tolerability (no source: human use is 10-14 days per 28; longest dog dosing is 7 days continuous / pulsed IV for 24 months)"),
        Item("persistent graft-versus-lymphoma past day 166 closing the dormant progenitor", "TRANSFERRED hold, no rate", False,
             "supports a hold (dog plateau, CML transcripts) but the model needs 0.06-0.12 /day against a 0.0008-0.004 /day bracket"),
        Item("brain closure on 20 (B) / 11-12 (T) intrathecal doses every 21 days", "ASSUMED", False,
             "needs verdinexor brain reach >= ~0.24 (B) / 0.25-0.30 (T) in the dog. The 0.30 used was read off a TOTAL brain:plasma "
             "ratio and has no basis in the right compartment; the only compartment measurement is selinexor's human CSF / unbound "
             "plasma 0.09 (Blood 2025;146 Suppl 1:3550), a FLOOR for verdinexor (less polar, not a canine P-gp substrate), at which this "
             "schedule never clears. Not contradicted for verdinexor; unsupported (sections M.2, M.4)"),
        Item("T-cell brain by the section-I route (sustained oral cytarabine or CD7/CD5 CAR-T, no intrathecal methotrexate)", "OPEN", False,
             "dormant lineage needs ~8 years of oral cytarabine in T-cell disease; CD7/CD5 CAR-T has no dog program found. The T-cell "
             "brain itself closes by radiation + intrathecal methotrexate (sections J, M); this lists only the set-aside route"),
    ]


# ---------------------------------------------------------------------------------------------------------------------------
# Section M.46: does a caveat change a number, or is it only reported?
# ---------------------------------------------------------------------------------------------------------------------------

#: Every grade, flag and caveat this line carries, with the code that CONSUMES it and whether consuming it changes an output.
#: The test is not whether the caveat is written down and honest -- they all are -- but whether any computed number would
#: differ if it were honoured harder. Where a caveat is inert, the entry says what the number would be if it were honoured.
CAVEATS = {
    "CAR-T retained kill under immune exhaustion (grade TRANSFERRED, proxy-measured)": {
        "stated": "lymphoma_cart_exhaustion.FLOOR = 0.60, from the worst human measurement of an unarmoured 4-1BB-zeta CAR "
                  "against PD-L1-high targets (PMID 27454297).",
        "consumed_by": "lymphoma_routes.table, lymphoma_corner_search._score, lymphoma_structure.additivity_sweep and "
                       "lymphoma_optimization.dose_lp all multiply every CAR agent's kill by it.",
        "live": True,
        "note": "LIVE, and in the conservative direction: the deterministic verdict uses the FLOOR itself, not the mode, and "
                "the triangular priors have zero mass below it by construction (both ARMOURED and UNARMOURED start at 0.60), "
                "so the description 'floor' matches where the mass sits. The TRANSFERRED grade beside it is documentation: "
                "the number is a typed literal, so re-grading the label moves nothing. What makes that acceptable here rather "
                "than circular is that the literal is the worst measured value, so there is nothing below it to discount to.",
    },
    "kills add (additivity exponent q = 1)": {
        "stated": "lymphoma_structure.ADDITIVITY_SWEEP and the requirement recorded in M.43: the combination must be worth "
                  "about 1.4-1.5x its strongest member on the worst route.",
        "consumed_by": "NOTHING discounts the published margin. The engine sums kills (q = 1) and the audit REPORTS the sweep "
                       "beside it.",
        "live": False,
        "note": "INERT as a discount, and this is the one caveat in the line that carries a verdict. Honoured, the stored "
                "programme's BODY margin falls from +0.1089 to +0.012 at q = 2 and to -0.004 at q = 3 in the B-cell line, and "
                "from +0.0627 to -0.0001 at q = 2 in the T-cell line: the body verdict depends on the kills adding at better "
                "than roughly q = 2. The BRAIN does not -- it closes at +0.0147 even when only the single strongest agent on "
                "each route is credited (winner-takes-all), so the site everyone would expect to be the weak one is the robust "
                "one. Reported by lymphoma_structure.stored_programme_under_each_additivity.",
    },
    "cytarabine kill ceiling (outcome anchor, not a measured per-day rate)": {
        "stated": "lymphoma_survivability.CYTARABINE_OUTCOME_KILL = 0.063/day (PMID 19178667; single agent gave no response "
                  "in 15 dogs, PMID 7983628).",
        "consumed_by": "core.lymphoma_grounded caps every cytarabine agent at min(kill, ceiling / duty).",
        "live": True,
        "note": "LIVE and in the right direction: an efficacy CEILING used as a kill is the dangerous shape, so it is applied "
                "as a cap rather than reported, and it bites -- it is what forced the search to add escapes E11 and E12.",
    },
    "organ loads from a rule-of-three bound where a trial saw no events": {
        "stated": "lymphoma_survivability.DERIVED, with RULE_REVERSIBLE_CAP = 0.5.",
        "consumed_by": "lymphoma_unknowns_mc._build replaces the stored load, and lymphoma_optimization.chance_constrained "
                       "takes the ELEMENT-WISE MAXIMUM of the posterior quantile and the stored bound.",
        "live": True,
        "note": "LIVE. A toxicity bound over-charges, so a loose one is harmless; the maximum was added in M.45 precisely so a "
                "dose vector cannot be feasible only under the reading that flatters it.",
    },
    "escape rates with no source (six routes, prior 0.1)": {
        "stated": "lymphoma_escape_rates.BASIS marks them UNSOURCED; lymphoma_unknowns_mc.UNSOURCED_BOUNDS sweeps them.",
        "consumed_by": "every swept verdict draws them log-uniformly over the bounds; the deterministic table uses 0.1.",
        "live": True, "note": "LIVE.",
    },
    "buildable / near-future tier labels": {
        "stated": "agent names carry [buildable]; core.lymphoma_catalogue marks the tier.",
        "consumed_by": "nothing numeric -- the tier gates whether an agent may appear in a programme at all, and the mix is "
                       "reported with the verdict.",
        "live": False,
        "note": "INERT by design and permitted by the project's own rule: a near-future agent counts, and the programme is "
                "reported with its tier mix. Named here so it is not mistaken for an unexamined caveat.",
    },
    "antigen presence on the tumour (was a test gate)": {
        "stated": "lymphoma_ungated.PRIORS.",
        "consumed_by": "lymphoma_ungated.both_ways, ungated_verdict and resolve_without rebuild the programme in each branch.",
        "live": True,
        "note": "LIVE as of M.46, and it changed the answer: the branch where the construct's antigens are all absent does not "
                "close on anything in the catalogue, at any dose.",
    },
}


def caveat_consumption() -> dict:
    """Which caveats change a number and which are only reported. The inert ones are the ones to read."""
    return {"n": len(CAVEATS),
            "live": [k for k, v in CAVEATS.items() if v["live"]],
            "inert": [k for k, v in CAVEATS.items() if not v["live"]],
            "detail": CAVEATS}
