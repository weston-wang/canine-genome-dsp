"""Closing the dormant-progenitor escape (E5) with agents that exist today, by SUSTAINING them.

Background (docs/LYMPH_NODE_UNIVERSE.md section H). The model's `sustainable_days` for each agent is the longest exposure documented
in dogs or humans (oral cytarabine ocfosfate 84 d, verdinexor 56 d, ...). E5 is a dormant, pump-armoured progenitor that wakes slowly and
is killed only once awake, so it is cleared by a pump-independent agent that is simply PRESENT for long enough, not by a stronger one.
The earlier statement (section F) that "longer dosing does not close the brain" was tested only to 730 days; the clock needs about
1,470 days for B-cell brain at the worst swept switching rate (383 days if cells switch state at 0.1/day or faster). This module
re-runs the clock with chosen agents' windows extended, so the dependence on duration is explicit and tested instead of buried in a default.

Nothing here changes a default: `with_windows` overrides toxicity-profile windows inside a context manager and restores them.
Whether those durations are tolerable is a separate, evidenced question (docs/universe/SWEEP_sustain.md); a program using this module
must be reported with the durations it needs.
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import replace

from . import lymphoma_joint as J
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import CNS, SYSTEMIC
from .core.lymphoma_toxicity import PROFILES

OCFOSFATE = "cytarabine ocfosfate, oral continuous"
VERDINEXOR = "verdinexor"
THIOTEPA = "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]"


@contextmanager
def with_windows(days_by_profile: dict):
    """Temporarily set `sustainable_days` (and the hard cap, where one exists) for the named toxicity profiles."""
    saved = {n: PROFILES[n] for n in days_by_profile}
    try:
        for n, d in days_by_profile.items():
            p = PROFILES[n]
            PROFILES[n] = replace(p, sustainable_days=float(d), hard_cap_days=(float(d) if p.hard_cap_days else None))
        yield
    finally:
        PROFILES.update(saved)


def clock(ip: str, prefixes, comp: str, *, kill: float = J.CENTRAL["kill"], duty: float = J.CENTRAL["duty"]):
    """Strict clock verdict (cleared?, text) for a program in one compartment."""
    pools = J._pools(ip, kill, duty)
    esc = J._escapes(ip)
    reg = [pools[comp][J._resolve(p, pools)] for p in prefixes]
    ev = G.evaluate_best_schedule(reg, esc, compartment=comp)
    return ev.horizon_strict.cure_inside_window, ev.horizon_strict.verdict()


def minimal_window(ip: str, prefixes, comp: str, profile: str, *, lo: int = 100, hi: int = 9000, step: int = 30) -> int | None:
    """Smallest window (days, to `step`) for one agent's profile at which the program clears every escape in `comp`; None if even `hi` fails."""
    def ok(d):
        with with_windows({profile: d}):
            return clock(ip, prefixes, comp)[0]
    if not ok(hi):
        return None
    while hi - lo > step:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


#: Existing-agent programs (docs/LYMPH_NODE_UNIVERSE.md section F); the sustained variants only extend the named agent's window.
EXISTING = J.EXISTING_PROGRAMS


# --- radiation as a cycle-independent agent (docs/LYMPH_NODE_UNIVERSE.md section I) ----------------------------------------------------
#: The v1 catalogue tags every radiation entry "division-gated" by assertion ("TRANSFER (radiobiology)", no citation). The record's own
#: derivation says the opposite for lymphoid cells: SF2 in 27 canine lines does not correlate with S-phase fraction or doubling time
#: (PMID 27257868; SWEEP_hct_model s7.2: "Division gating: no ... DERIVED"); circulating CLL cells, which are non-cycling, die by
#: interphase apoptosis in ~85% of patients (PMIDs 15718417, 19188704); quiescent human haematopoietic stem cells are MORE prone to
#: radiation apoptosis (PMIDs 20619763, 29666389). The v1 entries are left as they are (the ledger claims were derived on them); this module
#: re-grades radiation as cycle-independent and applies the in-vivo dose-modifying factor 1.9 (PMID 3009370) to the in-vitro e-folds.
RT_NAME = "craniospinal radiotherapy"
RT_COURSE_DAYS = 18.0                     # 13 x 1.8 Gy = 23.4 Gy
RT_DMF_IN_VIVO = 1.9
#: e-folds of kill from the 23.4 Gy course by canine line (gi.rt_efolds), before the in-vivo factor; resistant / median / sensitive.
#: OSW is added as the LINEAGE-MATCHED value for T-cell disease: it was established from a dog with peripheral T-cell lymphoma with
#: oligoclonal TCR-gamma rearrangement (PMID 17532464), which Maeda's table (PMID 27257868) labels only "Lymphoid". It is therefore a
#: measured canine T-cell lymphoma radiosensitivity, and it is HIGHER than the unlabelled median line the earlier T-cell windows used,
#: so those windows were conservative. CLBL-1 is verified B-cell; the lineages of 17-71 and CLL-1390 are unverified.
RT_EFOLDS_IN_VITRO = {"CLL1390 (most resistant)": 1.71, "1771 (median)": 3.18, "CLBL1 (most sensitive)": 7.05}
RT_EFOLDS_T_LINEAGE = {"OSW (canine peripheral T-cell lymphoma)": 5.58}


def rt_efolds_in_vivo(line: str) -> float:
    table = dict(RT_EFOLDS_IN_VITRO, **RT_EFOLDS_T_LINEAGE)
    return table[line] / RT_DMF_IN_VIVO


def rt_agent(ip: str, comp: str, efolds: float):
    """The craniospinal / whole-brain course as a cycle-independent, not-pumped agent delivering `efolds` over its 18-day course."""
    a = next(x for x in G.grounded_agents(comp, ip) if x.name == RT_NAME)
    return replace(a, division_gated=False, potency=efolds / RT_COURSE_DAYS, duty=RT_COURSE_DAYS / 365.0,
                   potency_evidence=("DERIVED: cycle-independent (SF2 uncorrelated with S-phase fraction in 27 canine lines, PMID 27257868) "
                                     f"{efolds:.2f} e-folds in vivo from 13 x 1.8 Gy after the in-vivo dose-modifying factor {RT_DMF_IN_VIVO}"))


def clock_with_rt(ip: str, prefixes, comp: str, efolds: float, *, windows: dict | None = None,
                  kill: float = J.CENTRAL["kill"], duty: float = J.CENTRAL["duty"]):
    """Strict clock verdict for a program plus the radiation course, with optional sustained windows."""
    pools = J._pools(ip, kill, duty)
    esc = J._escapes(ip)
    with with_windows(windows or {}):
        reg = [pools[comp][J._resolve(p, pools)] for p in prefixes]
        if efolds > 0.0:
            reg.append(rt_agent(ip, comp, efolds))
        ev = G.evaluate_best_schedule(reg, esc, compartment=comp)
        return ev.horizon_strict.cure_inside_window, ev.horizon_strict.verdict()


def minimal_window_with_rt(ip: str, prefixes, comp: str, efolds: float, *, lo: int = 84, hi: int = 3650, step: int = 30):
    """Smallest common window (days) for oral cytarabine and verdinexor at which program + radiation clears `comp`; None if even `hi` fails."""
    def ok(d):
        return clock_with_rt(ip, prefixes, comp, efolds, windows={OCFOSFATE: d, VERDINEXOR: d})[0]
    if not ok(hi):
        return None
    while hi - lo > step:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


# --- intrathecal methotrexate (docs/LYMPH_NODE_UNIVERSE.md section J) -----------------------------------------------------------------------
from .core.lymphoma_toxicity import Organ as _O, ToxicityProfile as _P            # noqa: E402
from .core.regimen import Agent as _Agent, Axis as _Axis, Layer as _Layer          # noqa: E402

IT_MTX = "intrathecal methotrexate (repeated)"
#: Not a pump substrate in the CSF (peak 423 uM after 6 mg, PMID 2809687, saturates efflux), dCK-independent, access 1.0 (given into the
#: compartment), acts on cycling cells only. Canine lymphoma-line IC50 2-3 nM (secondary citation of PMID 28992489; ID50 28-122 nM in older lines,
#: PMID 6109397). Human CSF kinetics after 6 mg: 423 uM peak, 4.6 uM at 24 h, 1.05 uM at 48 h, half-life 5.7 h (PMID 2809687); dog cisternal
#: terminal CSF half-life 5.2 h (PMID 581360). Derived time-averaged kill for weekly dosing 0.2-0.7 /day (0.25-0.58 after a 3.4x pulse penalty,
#: PMID 9920857); every second week about half of that. The default below is 0.12 /day (about every 2-3 weeks), under the weekly range.
IT_MTX_MEAN_KILL_DEFAULT = 0.12
PROFILES[IT_MTX] = _P(_O.CNS_LOCAL, 0.5, False,
                      "chemical arachnoiditis; leukoencephalopathy on imaging in 29.2% at 2 y (CI 20.6-38.2) with high-dose methotrexate, "
                      "intrathecal methotrexate the only independent risk factor (HR 4.50, p<0.001) -- but MOST CASES WERE ASYMPTOMATIC, median onset "
                      "3.0 months, and whole-brain radiotherapy was NOT a risk factor in that series (PMID 39269476, verified); two prospective cohorts "
                      "given exactly 23.4 Gy in 13 fractions had no severe white-matter change and stable-to-improved neuropsychology to 36 months "
                      "(PMIDs 24101038 n=52, 35772168 n=29); 1 seizure in 112 dogs and 8 cats on intrathecal methotrexate + cytarabine",
                      source="PMIDs 25041580 (dogs), 39269476, 24101038, 35772168, 2809687, 581360, 37732143; budget partly ASSUMED; repeated dosing "
                             "beyond 6 doses in a dog not found, and 20-30 doses plus 13 radiation anaesthetics carry an unpriced 1.3-6.3% cumulative "
                             "anaesthetic mortality (PMIDs 18658000, 9657167).",
                      sustainable_days=3650.0, hard_cap_days=None, reversible=True)
G.AVAILABILITY[IT_MTX] = G.OFF_LABEL


def it_mtx_agent(mean_kill: float = IT_MTX_MEAN_KILL_DEFAULT):
    return _Agent(IT_MTX, _Axis.CYTOTOXIC, _Layer.RECEPTOR, mean_kill, 1.0, 1.0, True, division_gated=True, efflux_substrate=False,
                  potency_evidence=("DERIVED: canine lymphoma-line IC50 2-3 nM (secondary citation) against the human and dog CSF methotrexate kinetics "
                                    f"after 6 mg / 2.5 mg intrathecal doses; time-averaged kill {mean_kill:.2f} /day. Cycling cells only."),
                  note="Division-gated; defeated by loss of folate transport (E9) at low CSF levels, but the CSF peak is 100,000 times the IC50.")


def clock_program(ip: str, prefixes, comp: str, *, rt_efolds: float = 0.0, it_mtx_kill: float = 0.0, windows: dict | None = None,
                  kill: float = J.CENTRAL["kill"], duty: float = J.CENTRAL["duty"]):
    """Strict clock verdict for a program plus optional radiation course and repeated intrathecal methotrexate."""
    pools = J._pools(ip, kill, duty)
    esc = J._escapes(ip)
    with with_windows(windows or {}):
        reg = [pools[comp][J._resolve(p, pools)] for p in prefixes]
        if rt_efolds > 0.0:
            reg.append(rt_agent(ip, comp, rt_efolds))
        if it_mtx_kill > 0.0:
            reg.append(it_mtx_agent(it_mtx_kill))
        ev = G.evaluate_best_schedule(reg, esc, compartment=comp)
        return ev.horizon_strict.cure_inside_window, ev.horizon_strict.verdict()


def minimal_it_mtx_window(ip: str, prefixes, comp: str, *, rt_efolds: float = 0.0, it_mtx_kill: float = IT_MTX_MEAN_KILL_DEFAULT,
                          lo: int = 84, hi: int = 5475, step: int = 30):
    """Smallest window (days) of repeated intrathecal methotrexate at which program (+ radiation) clears `comp`; None if even `hi` fails."""
    def ok(d):
        return clock_program(ip, prefixes, comp, rt_efolds=rt_efolds, it_mtx_kill=it_mtx_kill, windows={IT_MTX: d})[0]
    if not ok(hi):
        return None
    while hi - lo > step:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


# --- lawful availability for a pet dog (docs/LYMPH_NODE_UNIVERSE.md section K) ---------------------------------------------------------
# US framework (21 CFR Part 530, from AMDUCA 1994): extra-label use is permitted for FDA-APPROVED new animal drugs and FDA-APPROVED
# human drugs, by or on the lawful order of a licensed veterinarian within a valid veterinarian-client-patient relationship. It does NOT
# make an unapproved drug lawful, so a drug approved only in a foreign country has no extra-label route. That single rule removes two
# agents the earlier programs leaned on (oral cytarabine ocfosfate, Japan-only; the canine anti-CD20 antibody, investigational).
APPROVED_ANIMAL, APPROVED_HUMAN_ELU, PROCEDURE = "approved animal drug", "approved human drug, extra-label", "procedure"
NO_US_APPROVAL, INVESTIGATIONAL, NOT_A_PRODUCT = "no US approval", "investigational only", "not a product"
LAWFUL = (APPROVED_ANIMAL, APPROVED_HUMAN_ELU, PROCEDURE)

#: name prefix -> (status, authority / note). Checked 2026-10-06; see docs/universe/SWEEP_legal.md.
LEGAL_STATUS = {
    "verdinexor": (APPROVED_ANIMAL, "Laverdia-CA1 (verdinexor tablets): FDA conditional approval Jan 2021, FULL approval Jan 2026; "
                                    "label is oral twice weekly at home, >=72 h apart, for canine lymphoma -- so sustained dosing is ON-LABEL"),
    "prednisolone": (APPROVED_ANIMAL, "veterinary prednisolone products are approved for dogs"),
    "rabacfosadine": (APPROVED_ANIMAL, "Tanovea (NADA 141-545), approved for canine lymphoma"),
    "intrathecal methotrexate": (APPROVED_HUMAN_ELU, "methotrexate injection, PRESERVATIVE-FREE: FDA-approved and INTRATHECAL is a labelled human "
                                                     "route (the preserved formulation contains benzyl alcohol and must never be given intrathecally). "
                                                     "Extra-label in the dog under 21 CFR 530; intrathecal methotrexate + cytarabine is reported in 112 dogs (PMID 25041580)"),
    "cytarabine CRI": (APPROVED_HUMAN_ELU, "cytarabine injection is FDA-approved; infusion and subcutaneous use in dogs is published (PMIDs 31769013, 22943060)"),
    "intrathecal cytarabine": (APPROVED_HUMAN_ELU, "as above, given intrathecally extra-label (PMID 25041580)"),
    "hydroxychloroquine": (APPROVED_HUMAN_ELU, "FDA-approved human generic"),
    "romidepsin": (APPROVED_HUMAN_ELU, "FDA-approved; the relapsed/refractory PTCL indication was withdrawn in 2021-22 after Ro-CHOP missed its endpoint, "
                                       "but the drug remains approved and marketed for cutaneous T-cell lymphoma, so it is still an approved human drug"),
    "belinostat": (APPROVED_HUMAN_ELU, "FDA-approved for PTCL"),
    "lomustine": (APPROVED_HUMAN_ELU, "FDA-approved (Gleostine); routine in veterinary oncology"),
    "doxorubicin": (APPROVED_HUMAN_ELU, "FDA-approved; standard in canine CHOP"),
    "vincristine": (APPROVED_HUMAN_ELU, "FDA-approved; standard in canine CHOP"),
    "cyclophosphamide": (APPROVED_HUMAN_ELU, "FDA-approved; standard in canine CHOP"),
    "high-dose methotrexate": (APPROVED_HUMAN_ELU, "FDA-approved"),
    "high-dose thiotepa": (APPROVED_HUMAN_ELU, "thiotepa is FDA-approved; the regimen is extra-label and needs a stem-cell graft"),
    "venetoclax": (APPROVED_HUMAN_ELU, "FDA-approved"),
    "panobinostat": (APPROVED_HUMAN_ELU, "FDA-approved"), "vorinostat": (APPROVED_HUMAN_ELU, "FDA-approved"),
    "bortezomib": (APPROVED_HUMAN_ELU, "FDA-approved"), "zanubrutinib": (APPROVED_HUMAN_ELU, "FDA-approved"),
    "acalabrutinib": (APPROVED_HUMAN_ELU, "FDA-approved"),
    "craniospinal radiotherapy": (PROCEDURE, "external-beam radiotherapy at a veterinary radiation-oncology centre"),
    "half-body irradiation": (PROCEDURE, "as above"),
    "total body irradiation": (PROCEDURE, "conditioning for transplant"),
    "allogeneic DLA": (PROCEDURE, "allogeneic haematopoietic cell transplant from a DLA-identical littermate; performed at referral centres, "
                                  "not a drug approval question; needs a matched donor (about 25% per littermate)"),
    # --- NOT lawfully available as a routine therapy -------------------------------------------------------------------------------
    "cytarabine ocfosfate": (NO_US_APPROVAL, "Starasid (Nippon Kayaku) is approved only in JAPAN, and 21 CFR 530 extra-label use covers only "
                                             "FDA-APPROVED animal or human drugs, so there is no extra-label route in the US. Checked across "
                                             "jurisdictions 2026-10-06 (docs/universe/SWEEP_import.md) and the position is now worse than a legal "
                                             "obstacle: (a) the manufacturer asked MHLW to STOP SUPPLY on the ground that medical demand had ceased, "
                                             "the 100 mg capsule left the Japanese pricing standard with the transitional period ending March 2026, "
                                             "and only the 50 mg pack remains on the June-2026 insert -- the product is being discontinued; (b) its "
                                             "Japanese indications are adult acute NON-lymphocytic leukaemia and MDS, not lymphoma; (c) its label is "
                                             "INTERMITTENT (2-3 weeks on, 2-3 weeks off, max 300 mg/day) and warns that long-term use makes adverse "
                                             "reactions stronger and protracted -- which contradicts the multi-year continuous dosing the old section-I "
                                             "plan assumed. A UK vet CAN lawfully import it (VMR 2013 Sch 4 para 7 + reg 25(5), Special Import "
                                             "Certificate), and a US university could use it in a dog only as a subject of a bona fide investigation "
                                             "under 21 CFR 511. REMOVED from the closing programs and it should stay removed."),
    "anti-CD20 monoclonal antibody": (INVESTIGATIONAL, "Blontress (AT-004) was conditionally licensed 2012, fully licensed 2015 and DISCONTINUED 2017; "
                                                       "the Elanco 1E4 antibody is investigational. No licensed canine anti-CD20 product exists. "
                                                       "REMOVED from the closing programs."),
    "CD3xCD20": (NOT_A_PRODUCT, "no canine engager has been built"),
    "CAR-T": (NOT_A_PRODUCT, "no licensed canine CAR-T; trials only"),
    "continuous intrathecal cytarabine": (NOT_A_PRODUCT, "the implanted pump regimen is a specification, not a product"),
    "autologous tumour vaccine": (INVESTIGATIONAL, "APAVAC-type autologous vaccines are not US-licensed"),
    "dTERT": (INVESTIGATIONAL, "trial vaccine"),
    "autologous T-cell add-back": (INVESTIGATIONAL, "cell product, not licensed"),
    "P-gp / TGF-beta": (INVESTIGATIONAL, "no licensed veterinary chemosensitiser"),
    "CD5/CD52": (NOT_A_PRODUCT, "no such canine product"),
}


def legal_status(name: str):
    for prefix, v in LEGAL_STATUS.items():
        if name.startswith(prefix):
            return v
    return (None, "not classified")


def lawful_pool(ip: str, comp: str) -> dict:
    """Agents a veterinarian could lawfully obtain and give to a pet dog, at sound evidence grades."""
    out = {}
    for a in G.sound_pool(G.available(G.grounded_agents(comp, ip), "any")):
        if legal_status(a.name)[0] in LAWFUL:
            out[a.name] = a
    return out


#: Closing programs rebuilt from lawful agents only (docs/LYMPH_NODE_UNIVERSE.md section K). Verdinexor is sustained (on-label continuous
#: twice-weekly dosing); the brain adds one 23.4 Gy course and repeated intrathecal methotrexate.
LAWFUL_PROGRAMS = {
    # SECTION M.44 (2026-12-31). Two members removed, for reasons measured rather than preferred.
    #   * "allogeneic DLA" (the DLA-identical graft) REMOVED. Its procedure mortality is 13.3% (2 of 15 dogs, both in active
    #     disease at transplant, PMID 35789057), so a programme containing it carries 15.0% (B) or 18.8% (T) probability of
    #     killing or maiming the dog, against the 10% cap in `lymphoma_survivability.DEATH_CAP_DEFAULT`. A programme that is
    #     not survivable cannot be the stored answer, and the corner search drops it unprompted for exactly this reason
    #     (section M.41). It was not load-bearing: relaxing the cap to 20%, which readmits it, buys +0.0082/day in the T-cell
    #     line and 0.0 in the B-cell line (section M.43, `lymphoma_optimization.price_of_the_mortality_cap`).
    #   * "cytarabine CRI (q7d)" REPLACED BY "(q14d)". The weekly arm was scored at a kill no canine outcome supports; the
    #     anchor is a 5-day infusion added to a VCAA protocol, median survival 243 d against 72.5 d (PMID 19178667), which gives
    #     0.063/day, and as a single agent cytarabine produced no objective response in 15 dogs (PMID 7983628). The q14d arm is
    #     the schedule the anchor was measured on (section M.41).
    "B": ("hydroxychloroquine", "verdinexor", "cytarabine CRI (q14d)"),
    # romidepsin REMOVED 2026-11-16 (section M.8): it was abandoned in dogs for serious cardiotoxicity and rescued for humans only by
    # redesigning the dose regimen (PMID 23668378); no dog has received it in vivo. That is a species-specific pharmacologic objection,
    # the only one among the eight treatments, so it is excluded under CLAUDE.md rule 13 ("kill is contradicted / toxicity cannot be
    # afforded"), not for want of canine data. It was not load-bearing: dropping it SHORTENS the T body window (147 d vs 168) because its
    # toxicity budget had been de-rating the rest, and leaves the T brain unchanged at 18 doses.
    # prednisolone REMOVED 2026-11-16 (section M.10). Zandvliet 2013 (PMID 23746872) randomised 81 dogs to the same multidrug
    # protocol WITH or WITHOUT prednisolone and found no difference in anything (CR 75%, disease-free period 176 d, survival 283 d).
    # That is a measured, in-dog value for exactly the quantity the model was crediting, and the value is zero; under CLAUDE.md rule 14
    # a measurement in the compartment at issue outranks a derived kill. Not load-bearing: T body goes 147 -> 168 d and the T brain is
    # unchanged at 18 doses. Its profile window is also corrected to the 68-day measured resistance onset above.
    # rabacfosadine and prednisolone ADDED 2026-11-16 (section M.25). Rabacfosadine is the FDA-APPROVED ANIMAL DRUG for canine
    # lymphoma; it had been filtered out of the lawful pool because its potency grade read ASSUMED on the stated basis "no canine
    # IC50 or PK found" -- despite a measured canine ORR of 87% and median progression-free interval of 122 d. CLAUDE.md rule 13
    # forbids excluding an agent because canine potency data are absent when an outcome-calibrated input exists, so it is regraded
    # OUTCOME and admitted. It covers the T-cell blocking pair (P-gp efflux + TP53 evasion), is not a pump substrate, and sits on the
    # PULMONARY axis, which the programme was not using -- so it adds without the marrow collision that capped everything else.
    # Prednisolone returns because the optimisation found it in the best lawful set; its 68-day resistance window still applies.
    "T": ("cyclophosphamide", "prednisolone", "hydroxychloroquine", "verdinexor", "cytarabine CRI (q14d)",
          "rabacfosadine"),
}

#: THE PROGRAMME THIS LINE REPORTS (section M.44, from `lymphoma_optimization.chance_constrained` at level 0.90). Unlike
#: LAWFUL_PROGRAMS, which is the obtainable-today set and does NOT close, this is the answer: near-future agents included, each
#: at the DOSE the optimizer chose rather than at full dose, and survivable. The doses matter -- the equal-cut repair rule the
#: engine used before cannot find them, and at full dose across the board the marrow axis is oversubscribed.
#:
#: Provenance: maximise the worst reachable route's margin subject to every organ budget holding in 90% of the sampled space
#: (each agent's load entered at the 90th percentile of its own trial posterior) and a 10% cap on death or organ loss. Verified
#: over the sweep: closes in 100% of draws, budget holds in 98.5% (`lymphoma_optimization.verify_over_the_sweep`).
GRAFT = "allogeneic DLA-identical HCT (graft-versus-lymphoma)"

REPORTED_PROGRAMME = {
    ("B", SYSTEMIC): {"cyclophosphamide": 0.5474,
                      "rabacfosadine": 1.0,
                      "tandem CD19/CD20 CAR-T (canine binder) [buildable]": 0.9503,
                      "autologous tumour vaccine (APAVAC-type, HSPPC + hydroxyapatite)": 1.0,
                      "dTERT genetic vaccine (Tel-eVax-type)": 0.6975,
                      "cytarabine ocfosfate, oral continuous": 0.5488},
    ("T", SYSTEMIC): {"cyclophosphamide": 0.2363,
                      "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 0.7288,
                      "autologous T-cell add-back after chemotherapy": 1.0,
                      "dTERT genetic vaccine (Tel-eVax-type)": 1.0,
                      "cytarabine ocfosfate, oral continuous": 1.0},
    ("B", CNS): {"continuous intrathecal cytarabine (pump) [buildable]": 0.0958,
                 "tandem CD19/CD20 CAR-T (canine binder) [buildable]": 1.0,
                 "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": 0.5765},
    ("T", CNS): {"continuous intrathecal cytarabine (pump) [buildable]": 0.3090,
                 "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 1.0,
                 "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": 0.3459,
                 "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]": 0.0168},
}

#: Worst reachable-route margin per day, death-or-organ-loss probability, and the swept-space robustness of each, as stored.
#: Every dose vector is feasible under BOTH readings of the loads: the chance constraint at the 90th percentile of each agent's
#: own posterior AND the stored rule-of-three bound, whichever is higher per agent (section M.45). Solving against the
#: chance constraint alone had put the T-cell brain programme 1.66x over the CNS budget at the stored loads.
REPORTED_PROGRAMME_RESULT = {
    ("B", SYSTEMIC): {"worst_margin": 0.1093, "death": 0.0440, "share_closed": 1.00, "share_inside_budget": 0.975},
    ("T", SYSTEMIC): {"worst_margin": 0.0628, "death": 0.0000, "share_closed": 1.00, "share_inside_budget": 0.998},
    ("B", CNS): {"worst_margin": 0.0383, "death": 0.0550, "share_closed": 1.00, "share_inside_budget": 0.902},
    ("T", CNS): {"worst_margin": 0.0303, "death": 0.0550, "share_closed": 1.00, "share_inside_budget": 1.000},
}


#: ---------------------------------------------------------------------------------------------------------------------
#: THE CLEARING PROGRAMME (sections M.95, M.99, M.102, M.106; STORED in M.110 after M.109 found it had never been stored).
#: ---------------------------------------------------------------------------------------------------------------------
#:
#: M.109 found that every closure this line reported on 2027-01-01 existed only in docs/LYMPH_NODE_STATUS.md: the graft was
#: in no stored programme, `two_phase_budget` was called by nothing, and the audit imported none of it. A verdict computed
#: and never stored is not a verdict. This is the store.
#:
#: IT IS A SEPARATE OBJECT FROM `REPORTED_PROGRAMME` ON PURPOSE, AND THE REASON IS M.81. REPORTED_PROGRAMME is
#: MARGIN-optimal: `chance_constrained` maximising the worst route's margin. This is CLEARING-optimal: selected on reaching
#: zero soonest inside the same safety limits. M.81's whole finding was that those two differ and that the margin objective
#: cannot see an agent whose value is in time -- so overwriting the margin-optimal record with this one would delete the
#: evidence for the finding. Both are kept, and THIS is the one the report cites.
#:
#: Provenance per row, each verified lineage-by-lineage rather than from a requirement figure:
#:   (B, SYSTEMIC) M.95  -- reported programme MINUS rabacfosadine PLUS the graft, marrow charged in two phases.
#:   (T, SYSTEMIC) M.99  -- reported programme PLUS the graft, marrow charged in two phases.
#:   (B, CNS)      M.102/M.106 -- reported doses x0.99 PLUS the intraventricular anti-CD20 antibody. THE x0.99 IS NOT A
#:                 COSMETIC TRIM: at the stored doses this row breaches the 90%-reading budget by 0.3% (MARROW 1.003), and
#:                 M.105 records that the trim moves NO row's verdict -- it only removes that breach.
#:   (T, CNS)      M.102 -- reported doses x0.99. No affordable deepening agent exists for this row (ten improve the
#:                 requirement and every one is over budget), so it is stored as the best available and NOT as a closure.
CLEARING_PROGRAMME = {
    ("B", SYSTEMIC): {"cyclophosphamide": 0.5474,
                      "tandem CD19/CD20 CAR-T (canine binder) [buildable]": 0.9503,
                      "autologous tumour vaccine (APAVAC-type, HSPPC + hydroxyapatite)": 1.0,
                      "dTERT genetic vaccine (Tel-eVax-type)": 0.6975,
                      "cytarabine ocfosfate, oral continuous": 0.5488,
                      GRAFT: 1.0},
    ("T", SYSTEMIC): {"cyclophosphamide": 0.2363,
                      "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 0.7288,
                      "autologous T-cell add-back after chemotherapy": 1.0,
                      "dTERT genetic vaccine (Tel-eVax-type)": 1.0,
                      "cytarabine ocfosfate, oral continuous": 1.0,
                      GRAFT: 1.0},
    ("B", CNS): {"continuous intrathecal cytarabine (pump) [buildable]": 0.0958 * 0.99,
                 "tandem CD19/CD20 CAR-T (canine binder) [buildable]": 1.0 * 0.99,
                 "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": 0.5765 * 0.99,
                 "anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route]": 1.0},
    ("T", CNS): {"continuous intrathecal cytarabine (pump) [buildable]": 0.3090 * 0.99,
                 "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 1.0 * 0.99,
                 "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": 0.3459 * 0.99,
                 "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]": 0.0168 * 0.99},
}

#: What each row actually achieves, stored so the report cannot drift from it. `clears_from` is the lowest kill rate at
#: which every escape lineage reaches zero inside every agent's own documented window; `share` is the fraction of the
#: transfer prior supporting that rate, reported as ROBUSTNESS OF THE VERDICT and never as the verdict (M.79).
#:
#: THE (B, CNS) ROW IS STORED AS TWO ANSWERS, NOT ONE, AND THAT IS THE HONEST FORM. Its closure depends on the tandem
#: CAR-T's dosing window, which M.105 found is an in-vitro-only figure inherited from a mouse-binder construct and which
#: `lymphoma_windows` now carries as a floor plus a prior rather than a point. AT THE FLOOR the row does not close; ABOVE
#: the floor it does. Storing only the favourable end would be a reading at a bound chosen because it flatters.
CLEARING_PROGRAMME_RESULT = {
    ("B", SYSTEMIC): {"closes": True, "clears_from": 0.11, "share": 1.000, "last_lineage_to_zero_day": 174.0,
                      "lineages": "23 of 23", "whole_course_mortality": 0.0101, "section": "M.95"},
    ("T", SYSTEMIC): {"closes": True, "clears_from": 0.11, "share": 1.000, "last_lineage_to_zero_day": 186.1,
                      "lineages": "22 of 22", "whole_course_mortality": 0.0101, "section": "M.99"},
    ("B", CNS): {"closes": "only above the window floor", "section": "M.106",
                 "at_the_window_floor": {"closes": False, "clears_from": 0.19, "share": 0.513,
                                         "last_lineage_to_zero_day": 104.2},
                 "above_the_window_floor": {"closes": True, "clears_from": 0.08, "share": 1.000,
                                            "last_lineage_to_zero_day": 113.9},
                 "lineages": "23 of 23", "whole_course_mortality": 0.0641},
    ("T", CNS): {"closes": False, "clears_from": 0.23, "share": 0.213, "last_lineage_to_zero_day": 228.0,
                 "lineages": "22 of 22", "whole_course_mortality": 0.0641, "section": "M.102",
                 "why_open": "reachable but not deep enough: ten agents improve the requirement and every one is over "
                             "budget at full dose (cheapest breaches hydroxychloroquine MARROW 1.184 and the "
                             "intraventricular CD7 CAR-T CNS_LOCAL 1.513)"},
}


#: THE INPUTS THE STORED RESULT WAS COMPUTED AT, so that a reader can tell a drift from a different question.
#: This exists because the first version of the audit item FAILED inside the superseded-input decorators, which set the
#: cytarabine outcome ceiling to infinity: under those inputs the stored result is not wrong, it is an answer to another
#: question. An item that cannot tell those apart either raises a false alarm or excuses a real drift.
#: M.116: the clearing programme WITH the whole-compartment closer M.115 found. This is a SECOND store rather
#: than an edit of CLEARING_PROGRAMME, deliberately, for the reason M.81 gave: keeping both records is the only
#: evidence that the closer changes anything, and overwriting the first would delete the comparison. It is the
#: programme this line now REPORTS for the body rows, because it is the one that closes the marrow-infiltrated
#: stratum and the both-antigens-lost row, which the first does not. The closer's dose is 1.0 and every other
#: dose is inherited unchanged, so the difference between the two stores is exactly one agent.
CLEARING_PROGRAMME_WITH_CLOSER = {
    key: ({**doses, "hydroxychloroquine (autophagy)": 1.0} if key[1] == SYSTEMIC else dict(doses))
    for key, doses in CLEARING_PROGRAMME.items()
}
# M.140. THE T CNS ROW NOW HAS AN ENTRY, because it now closes and a computed closure that is not stored is a
# computation rather than a verdict. Identical to the stored T CNS doses but for the intraventricular construct,
# which goes from a token 0.0166 to a full 1.00; the closer is added as it already is on both body rows. What
# made the full dose affordable is the M.140 budget repair, NOT any change to an agent -- see
# lymphoma_t_cns_closure.THE_REPAIR_NOT_THE_MEDICINE.
# M.151. THE T SYSTEMIC ROW CLOSES ONCE THE ORAL CYTARABINE DOSE IS BACKED OFF TO PAY FOR THE CLOSER, and this
# override is where that is stored. At 1.0 the agent carried 0.600 of the phase-2 MARROW axis -- 55.6% of a total
# that FAILED at 1.079 -- while contributing 0.2 DAYS of clearing (127.9 -> 128.1 without it entirely) and
# defeating NO escape: it has `defeats = ()` and is vulnerable_to nucleoside_activation. So it was paying most of
# the binding harm for almost none of the kill. The row closes at EVERY dose from 0.00 to 0.75 and fails only at
# 1.00, so this is a range and not a knife-edge; 0.50 is stored because it is comfortable on both constraints
# rather than hugging either (phase-2 MARROW 0.779 at the 90th percentile, 0.554 centrally) and keeps part of the
# agent's kill. Requirement 0.05/day against the 0.119 transfer prior floor, so it clears for EVERY admissible
# value of the prior -- a verdict, not a share.
#
# ONLY IN THIS STORE, DELIBERATELY. In CLEARING_PROGRAMME, which has no closer, the row is already affordable at
# full dose (phase-2 MARROW 0.999) and closes from 0.11, and cutting the dose there makes it WORSE -- 0.14, outside
# the floor -- because nothing else carries the kill this agent was doing. The reduction belongs only where the
# closer pays for it. The two stores therefore differ in TWO respects, the closer added AND this dose backed off,
# which is the project instruction applied rather than a confounded comparison: once a second independent
# mechanism carries part of the kill, back the first drug's dose off, because budget buys more than potency.
#
# CONSEQUENCE, AND IT REVERSES A NARROWING RATHER THAN ADDING AN AGENT: M.119 recorded that the closer is not
# affordable on the T row and narrowed M.116 to the B lineage. That narrowing is SUPERSEDED. The closer was never
# what made the row unaffordable -- it costs 0.087 of marrow, against this agent's 0.600 -- and with the dose
# corrected it fits with room. No agent was added and no potency revised.
CLEARING_PROGRAMME_WITH_CLOSER[("T", SYSTEMIC)] = {
    **CLEARING_PROGRAMME_WITH_CLOSER[("T", SYSTEMIC)],
    OCFOSFATE: 0.50,
}

CLEARING_PROGRAMME_WITH_CLOSER[("T", CNS)] = {
    **CLEARING_PROGRAMME[("T", CNS)],
    "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]": 1.00,
    "hydroxychloroquine (autophagy)": 1.0,
}

#: What that programme is recorded as achieving, per (lineage, compartment). Recomputed, not typed.
CLEARING_PROGRAMME_WITH_CLOSER_RESULT = {
    ("B", SYSTEMIC): {"kill_per_day": 0.04, "share": 1.000, "clear_day": 148.1, "lineages": "23 of 23",
                      "also_closes": "the marrow-infiltrated stratum to 1e10 residual, and the "
                                     "both-antigens-lost row at 0.05/day day 188.4"},
    ("T", SYSTEMIC): {"kill_per_day": 0.05, "clear_day": 214.7, "lineages": "22 of 22", "share": 1.0,
                      # M.151: clear_day 242.8 -> 214.7 and the stratum claim RE-SCORED, both because the
                      # oral cytarabine dose came down to 0.50. The old "to 1e10" was recorded against a
                      # programme whose budget FAILED at MARROW 1.079, so it was not a valid closure at
                      # all; on the affordable programme the stratum closes FURTHER, to 1e11, at
                      # requirements 0.05/0.06/0.07/0.08 per day for residuals 1e8/1e9/1e10/1e11, every
                      # one inside the 0.119 transfer prior floor. Re-scored per the standing rule that
                      # an agent's every credited route, site and cell is re-scored when its dose moves.
                      "also_closes": "the marrow-infiltrated stratum to 1e11 residual, on a programme "
                                     "that fits the organ budget -- which the 1.0-dose version did not"},
}


def closer_changes_the_verdict() -> dict:
    """Why both stores are kept: the difference between them is one agent and three rows."""
    return {
        "difference": "exactly one agent, hydroxychloroquine, at dose 1.0 on the systemic rows",
        "rows_it_changes": ["the marrow-infiltrated stratum, B systemic: OPEN -> CLOSED",
                            "the marrow-infiltrated stratum, T systemic: OPEN -> CLOSED",
                            "CD19 and CD20 both lost: OPEN (unreachable) -> CLOSED"],
        "rows_it_does_not_change": ["both CNS rows, where it is not given"],
        "why_two_stores": "M.81's reason: overwriting the first store deletes the comparison that shows the "
                          "closer does anything, and this line has already lost one finding that way",
    }


CLEARING_PROGRAMME_INPUTS = {
    "central_kill": 0.35,
    "central_duty": 0.4,
    "cytarabine_outcome_kill": 0.063,     # the canine OUTCOME anchor, PMID 19178667 (M.41)
    "cns_seed_fraction": 0.0012,
}


def clearing_inputs_live() -> dict:
    """The same four inputs read from wherever the model keeps them now."""
    from canine_dsp import lymphoma_survivability as SV
    from canine_dsp.core import lymphoma_grounded as _G
    return {"central_kill": J.CENTRAL["kill"],
            "central_duty": J.CENTRAL["duty"],
            "cytarabine_outcome_kill": SV.CYTARABINE_OUTCOME_KILL,
            "cns_seed_fraction": _G.CNS_SEED_FRACTION}


def clearing_inputs_differ() -> dict:
    """Which of those inputs are not what the stored result was computed at, and what they are instead."""
    live = clearing_inputs_live()
    return {k: {"stored": v, "live": live[k]} for k, v in CLEARING_PROGRAMME_INPUTS.items()
            if live[k] != v}


def clearing_regimen(ip: str, comp: str = SYSTEMIC) -> list:
    """The stored CLEARING programme as Agent objects at their stored doses. The counterpart of `reported_regimen`."""
    from dataclasses import replace
    pool = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[comp]
    return [replace(pool[name], potency=pool[name].potency * dose)
            for name, dose in CLEARING_PROGRAMME[(ip, comp)].items()]


def reported_regimen(ip: str, comp: str = SYSTEMIC, *, car_keep: float | None = None) -> list:
    """The stored reported programme as Agent objects, each scaled to its stored dose. `car_keep` additionally de-rates the
    CAR-T agents by the share of kill that survives immune exhaustion (the measured floor is 0.60, section M.40)."""
    from dataclasses import replace
    pool = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[comp]
    out = []
    for name, dose in REPORTED_PROGRAMME[(ip, comp)].items():
        a = pool[name]
        factor = dose * (car_keep if (car_keep is not None and "CAR-T" in name) else 1.0)
        out.append(replace(a, potency=a.potency * factor))
    return out


def lawful_clock(ip: str, comp: str, *, rt_efolds: float = 0.0, it_mtx_kill: float = 0.0, window: int = 84,
                 prefixes=None, kill: float = J.CENTRAL["kill"], duty: float = J.CENTRAL["duty"]):
    """Strict clock verdict for the lawful-only program in one compartment. `window` sustains verdinexor and the methotrexate."""
    pool = lawful_pool(ip, comp)
    esc = J._escapes(ip)
    names = list(prefixes or LAWFUL_PROGRAMS[ip])
    with with_windows({VERDINEXOR: window, IT_MTX: window}):
        reg = []
        for n in names:
            hit = [v for k, v in pool.items() if k.startswith(n)]
            if not hit:
                raise KeyError(f"{n} is not in the lawful pool")
            reg.append(hit[0])
        if rt_efolds > 0.0:
            reg.append(rt_agent(ip, comp, rt_efolds))
        if it_mtx_kill > 0.0:
            reg.append(it_mtx_agent(it_mtx_kill))
        ev = G.evaluate_best_schedule(reg, esc, compartment=comp)
        return ev.horizon_strict.cure_inside_window, ev.horizon_strict.verdict()


def minimal_lawful_window(ip: str, comp: str, *, rt_efolds: float = 0.0, it_mtx_kill: float = 0.0, prefixes=None,
                          lo: int = 84, hi: int = 5475, step: int = 30):
    """Smallest sustained window (days) at which the lawful-only program clears `comp`; None if even `hi` fails."""
    def ok(d):
        return lawful_clock(ip, comp, rt_efolds=rt_efolds, it_mtx_kill=it_mtx_kill, window=d, prefixes=prefixes)[0]
    if not ok(hi):
        return None
    while hi - lo > step:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


# --- the intrathecal methotrexate kill, re-derived from MEASURED canine CSF numbers (section K.6) -------------------------------------
import math as _math                                                               # noqa: E402

#: Canine CSF volume, MEASURED by MRI in 12 dogs of 7.5-35 kg against a phantom accurate to 99.8%: total volume = 1.39 x bodyweight(kg)
#: + 17.5 mL (adjusted r-squared 0.836); intracranial 9.4-23.7 mL and spinal 20.2-44.1 mL (doi 10.1556/004.2017.001, 10.1111/vru.12283).
#: This replaces the earlier assumption that the dog's CSF volume equalled the human apparent volume.
def dog_csf_volume_ml(bodyweight_kg: float = 20.0) -> float:
    return 1.39 * bodyweight_kg + 17.5


#: CSF production 0.047 mL/min (0.033 under halothane) to 0.065 mL/min = 1.5-2.6 turnovers/day; terminal CSF half-life of methotrexate
#: after cisternal dosing in the dog 5.20 h (PMID 581360). Clinical canine intrathecal dose 2.5 mg flat (PMID 37732143).
DOG_CSF_MTX_HALF_LIFE_H = 5.20
DOG_IT_MTX_DOSE_MG = 2.5
_MTX_MW = 454.4


def it_mtx_derived_kill(interval_days: float, *, dose_mg: float = DOG_IT_MTX_DOSE_MG, bodyweight_kg: float = 20.0,
                        ic50_nM: float = 118.0, assay_days: float = 5.0, cap: float = 0.45) -> float:
    """Time-averaged kill per day from repeated intrathecal methotrexate, integrated over one dosing interval.

    Peak CSF concentration = dose / measured canine CSF volume (full instantaneous mixing, which is the conservative reading because
    real distribution is uneven and the lumbar peak is higher). Concentration then decays with the measured canine CSF half-life.
    Instantaneous kill uses the same log form as every other derived agent here, k(t) = ln(1 + C(t)/IC50) / assay_days, capped.

    The point of this function is the SENSITIVITY it exposes: the peak is 10^3-10^4 times any plausible IC50, so the kill is set by how
    long the concentration stays above threshold, not by the IC50 itself. Moving the IC50 across its whole range (2.5 nM to 118 nM)
    changes the answer by about 1.5x, so the secondary-citation IC50 is NOT load-bearing for the closure.
    """
    c0_nM = (dose_mg * 1e-3 / (dog_csf_volume_ml(bodyweight_kg) * 1e-3)) / _MTX_MW * 1e9 / 1e3  # mg/L -> nM, /1e3 for nmol->... see note
    c0_nM = (dose_mg / (dog_csf_volume_ml(bodyweight_kg) / 1000.0)) / _MTX_MW * 1e6             # mg/L / (g/mol) * 1e6 = nM
    lam = _math.log(2.0) / (DOG_CSF_MTX_HALF_LIFE_H / 24.0)                                     # per day
    steps, total = 2000, 0.0
    for i in range(steps):
        t = (i + 0.5) * interval_days / steps
        c = c0_nM * _math.exp(-lam * t)
        total += min(cap, _math.log1p(c / ic50_nM) / assay_days)
    return total / steps


# --- verdinexor brain reach: what the human selinexor CSF measurement does and does not tell us (sections M.2, M.4) ------------------
#: Selinexor in human CSF, MSZ trial, Blood 2025;146(Suppl 1):3550 (doi 10.1182/blood-2025-3550): 0.919 ng/mL in CSF at plasma
#: 204.67 ng/mL 4 h after 40 mg, "stable CSF-to-plasma ratio (~0.6%)" 4-25 h. With selinexor's 95% plasma binding (Xpovio label),
#: CSF / unbound plasma = 0.09 -- an unbound brain-entry ratio (Kp,uu) for SELINEXOR IN HUMANS.
#:
#: Transferring it to verdinexor in dogs (written comparison, docs/universe/SWEEP_xpo1_cns.md and section M.4):
#:  - structure: identical scaffold (3,5-bis(CF3)phenyl-triazole acrylhydrazide, covalent XPO1 Cys528); ONE ring atom differs --
#:    selinexor's hydrazide carries a pyrazin-2-yl, verdinexor's a pyridin-2-yl (C17H11F6N7O vs C18H12F6N6O).
#:  - that atom makes verdinexor LESS polar and MORE lipophilic (ChEMBL: PSA 84.7 vs 97.6 A^2, ALogP 3.99 vs 3.39, HBA 6 vs 7), which
#:    favours passive barrier crossing; verdinexor is not a substrate of canine P-gp (PMID 36924353); selinexor is not a P-gp/BCRP
#:    substrate (label). So verdinexor's Kp,uu is expected to be AT LEAST selinexor's: 0.09 is a FLOOR for verdinexor, not a point.
#:  - NOT transferable at face value: plasma protein binding (verdinexor's never measured, any species; higher lipophilicity usually
#:    means higher binding), the CSF-to-total-plasma ratio (depends on that binding), and human-to-dog barrier differences.
#:  - the rodent/monkey TOTAL brain:plasma 0.60-0.72 (PMID 27323910) cannot be converted to Kp,uu without brain-tissue binding, which
#:    was never measured; with plausible values it spans ~0.1 to ~0.7, so it neither supports nor contradicts 0.30.
#: Net: verdinexor Kp,uu is bracketed below by 0.09 (TRANSFERRED floor) and is otherwise unmeasured. 0.30 has no basis in the right
#: compartment (ASSUMED), but is not contradicted for verdinexor either. Decisive measurement: CSF + plasma + plasma binding in one dog
#: on Laverdia.
VERDINEXOR_CNS_ACCESS_MEASURED = 0.09        # floor; name kept for the tests and audit that use it
VERDINEXOR_CNS_ACCESS_FLOOR = VERDINEXOR_CNS_ACCESS_MEASURED
VERDINEXOR_CNS_ACCESS_SUPERSEDED = 0.30       # the earlier point value; ASSUMED (no basis in the compartment), not contradicted
#: Verdinexor brain reach at which the B-cell brain closes inside canine intrathecal precedent (<= 28 doses): 0.18 at the central IC50
#: dosing every 14 days, 0.24 at the pessimistic IC50 every 21 days (sweep, section M.4). Unmeasured; the floor is 0.09.
VERDINEXOR_CNS_ACCESS_FOR_PRECEDENT = (0.18, 0.24)

#: Repeated intrathecal dosing in dogs: subcutaneous CSF ports dosed every other week for 8-11 months, i.e. 20-28 doses (section K.6).
DOG_IT_DOSES_PRECEDENT_MAX = 28

#: Written transfer for MORE intrathecal methotrexate doses (docs/universe/SWEEP_it_longcourse.md, section M.5), grade TRANSFERRED:
#: up to 45 doses, >= 10 days apart, 2.5 mg preservative-free methotrexate alone (dogs >= 10 kg), ventricular port with cisternal
#: fallback, radiation finished first, no high-dose IV methotrexate. Basis: 45 is at or below human long-course medians (HIT 2000:
#: 36 intraventricular doses in 6 months, PMIDs 21636711, 26346136); per-dose canine CSF concentration at or below the human
#: standard (0.080 mg/mL at 10 kg); same CSF half-life (dog 5.2 h, human 5.7 h) so nothing accumulates at >= 10-day spacing;
#: neurotoxicity tracks peak/cumulative concentration and IV methotrexate, not the intrathecal count (PMIDs 638249, 24550419,
#: 37171700); dogs dosed intrathecally every other week for up to 20 months (~43 doses, an enzyme not methotrexate; PMID 35717448).
#: What it does NOT cover: the procedure. If every dose needs a general anaesthetic and a puncture, cumulative mortality compounded
#: from the record's per-event figures is ~7-18% at 30 doses and ~11-25% at 45 (PROCEDURAL_MORTALITY_AT_DOSES).
DOG_IT_DOSES_TRANSFERRED_MAX = 45
DOG_IT_MIN_INTERVAL_DAYS = 10
PROCEDURAL_MORTALITY_AT_DOSES = {30: (0.07, 0.18), 45: (0.11, 0.25)}   # SUPERSEDED by PROCEDURAL_MORTALITY_BY_ROUTE (section M.6)

#: Cumulative procedural mortality by HOW each dose is given (docs/universe/SWEEP_awake_dosing.md, section M.6), grade TRANSFERRED.
#: Per-event anchors, both MEASURED: canine anaesthetic/sedation death 0.05% in ASA 1-2 dogs and 1.33% in ASA 3-5 (CEPSAF, 98,036 dogs,
#: PMID 18466167); percutaneous CSF puncture major complication 0.146% (PMID 40526210). Compounded as 1-(1-p)^n.
#: The key finding: a subcutaneous CSF port is dosed under SEDATION in the canine programme that ran 8-20 months of biweekly
#: intraventricular and intrathecal-lumbar infusions ("Dogs were sedated during ITL or ICV infusions", PMID 24938720), and human Ommaya
#: reservoirs are tapped by a nurse practitioner in clinic with no anaesthetic at all (UCSD SP006; 5,472 accesses in 98 children, 1
#: infection, PMID 25017328). A 1-2 minute methotrexate bolus is two orders of magnitude shorter than those infusions, so sedation
#: suffices and awake is plausible. General anaesthesia is then needed only for implantation and an expected revision.
#: (ASA 1-2, ASA 3-5) cumulative mortality:
PROCEDURAL_MORTALITY_BY_ROUTE = {
    "general anaesthesia for every dose, 30 doses": (0.057, 0.360),
    "general anaesthesia for every dose, 45 doses": (0.084, 0.487),
    "port dosed awake/sedated, 25% fall back to anaesthesia, 45 doses": (0.022, 0.173),
    "port dosed awake/sedated throughout, anaesthesia only to implant + 1 revision": (0.0010, 0.0264),
}

#: Where the risk moves once anaesthesia is removed: the device. Reservoir infection per access swings ~100-fold with technique, so strict
#: aseptic protocol is a CONDITION of the awake route, not a detail. Cumulative over 45 accesses in brackets.
PORT_INFECTION_PER_ACCESS = {
    "strict aseptic protocol, trained staff only": (0.000183, 0.0082),      # PMID 25017328
    "ordinary practice": (0.0171, 0.540),                                   # PMID 40719464 (per treatment)
    "with intraventricular vancomycin each dose": (0.0, 0.007),             # 0/501 treatments, PMID 40719464; upper 95% bound
}

#: Ruled out as ways to cut the dose count (section M.6): fewer larger boluses (neurotoxicity 7/10 vs 1/8 at equal efficacy, PMID 638249,
#: against a 5.2 h canine CSF half-life -- tripling the dose buys 8.2 h at triple the peak), and the model's own schedule sweep (q21 and
#: q28 never clear at the brain-reach floor). Depot intrathecal cytarabine (DepoCyt) was 4x event-sparing but US production ended June 2017
#: and the EU authorisation was withdrawn 10 July 2018; no intrathecal depot methotrexate exists (THEORETICAL). An implanted pump exists and
#: has been placed in dogs, but the one canine head-to-head found continuous infusion WORSE than bolus (PMID 27832416).
IT_DOSE_SPARING_RULED_OUT = ("fewer larger boluses", "longer intervals (q21, q28)", "depot cytarabine (withdrawn)",
                             "intrathecal depot methotrexate (does not exist)", "continuous pump infusion (worse in dogs)")

#: Full CRANIOSPINAL 36 Gy becomes affordable if the transplant uses REDUCED-INTENSITY conditioning (~2 Gy TBI instead of 2 x 4 or
#: 2 x 5 Gy): cord burden 2 Gy + 36 Gy spine = 55.6 Gy3.9 = 66% of the canine 5%-myelopathy level (83.9 Gy3.9, PMID 26366252), BELOW the
#: 68% the program already accepts, against 90% with 2 x 5 Gy. The canine cord limit is now directly measured, not only transferred:
#: clinical-signs ED50 54.0 Gy at 4 Gy/fraction over a 20 cm field in 125 beagles (PMID 9572623), within 1.5% of the transferred BED50.
#: Marrow does not bind with a graft (27 Gy mean to marrow on top of 2 Gy TBI, no graft failure, PMID 24858425); craniospinal radiation
#: goes BEFORE the graft (PMID 38244173). Engraftment at 2 Gy is MEASURED in dogs, 8/10 pooled (PMID 23994246) -- but only with
#: mycophenolate or sirolimus added to cyclosporine; at 2 Gy with cyclosporine alone engraftment is transient (PMID 9108426). Graft-versus-
#: lymphoma at 2 Gy is TRANSFERRED from 279 human NHL allografts: no survival difference against higher-intensity conditioning, with lower
#: non-relapse mortality and graft-versus-host disease (PMID 37788792); no canine tumour outcome at 2 Gy exists.
#: THE OPEN CONDITION: 2 Gy gives stable MIXED chimerism, while the model's graft kill was calibrated on >95%-donor dogs, and canine
#: benefit tracked donor percentage (PMID 11215693). So this trade buys ~17-18 doses instead of 34 and ~10 fewer anaesthetics, at the price
#: of an unquantified reduction in the graft's own contribution. Conservative fallback: 30.6 Gy spine (57% of cord tolerance), which still
#: exceeds the e-fold threshold that cuts the dose count.
CRANIOSPINAL_36GY_NEEDS_RIC = True
RIC_TBI_GY = 2.0
RIC_OPEN_CONDITION = ("2 Gy conditioning gives mixed chimerism; the graft kill input was calibrated on >95% donor chimerism "
                      "(PMID 11215693), so the graft's contribution at 2 Gy is not quantified")

#: The T-cell closure on LAWFUL, FDA-APPROVED, AVAILABLE agents (section M.25). Adding rabacfosadine takes the worst depth-1/depth-2
#: margin from -0.00082/day to +0.01691/day at the model's growth bar, so sequential stacking is blocked with nothing near-future.
#: It closes at growth 0.0903 (+0.01691) and 0.10 (+0.00721); it is short at 0.12 (-0.01279), which is above the model's bar.
#: SUPERSEDED by section M.37 (2026-12-30): +0.01691 used a typed-in 0.06/day for rabacfosadine. With its T-cell trial rate
#: (0.0249/day, PMID 34952995) the seven-agent margin is -0.00063, so T-cell closes only with
#: `lymphoma_standard_audit.T_CLOSING_ADDITION`. The constant now holds the corrected value.
T_LAWFUL_CLOSURE_MARGIN = -0.00063
#: THE COST, measured in dogs and not to be omitted when this closure is quoted: delayed FATAL pulmonary fibrosis, grade 5 in
#: 3/63 dogs (4.8%) at 119/133/144 days and 2/51 in a second series (PMID 32346934). That is why its window is hard-capped at 105 d.
RABACFOSADINE_FATAL_PULMONARY_FIBROSIS = (0.048, "3/63 at 119-144 d; 2/51 second series; PMID 32346934")
#: The 105-day cap leaves a 63-day gap in a 168-day programme, during which the margin reverts to -0.00082/day. That dip CANNOT
#: amplify anything: the most common depth-2 clone goes 10 -> 1.69 cells over the 105 covered days, then 1.69 -> 1.78 over the 63
#: uncovered ones, ending 5.6x smaller than it started. Undoing the covered phase at -0.00082/day would take 2,157 days.
T_LAWFUL_CLOSURE_GAP_DAYS = 63.0
T_LAWFUL_CLOSURE_NET_CLONE_FACTOR = 0.178

#: Brain radiation escalation (docs/universe/SWEEP_rt3_escalation.md, section M.5), grade TRANSFERRED: 36 Gy / 20 x 1.8 Gy whole
#: brain is the strongest defensible canine course (EQD2 34.2 Gy against a canine whole-brain anchor of ~37.5-39.6 Gy, PMIDs
#: 41420297, 12065111), 1.54x the e-folds of 23.4 Gy / 13 fx. The SPINE stays at 23.4 Gy: with the transplant's 2 x 5 Gy TBI a 36 Gy
#: spinal field puts the cord at ~90% of tolerance. Costs 7 more anaesthetics.
RT_BRAIN_ESCALATION_FACTOR = 1.54


def lawful_brain_window(ip: str, *, interval_days: float, ic50_nM: float = 118.0,
                        verdinexor_access: float = VERDINEXOR_CNS_ACCESS_MEASURED, rt_line: str | None = None,
                        rt_scale: float = 1.0, lo: int = 84, hi: int = 5475, step: int = 15,
                        growth: float | None = None, extra_agent: str | None = None):
    """Smallest window (days) at which the lawful brain program clears CNS: the lawful agents (verdinexor at `verdinexor_access`), one
    23.4 Gy course at the lineage-matched canine radiosensitivity, and intrathecal methotrexate every `interval_days` with the kill
    derived from measured canine CSF numbers. Returns (days, doses) or None if it does not clear inside `hi`."""
    line = rt_line or ("OSW (canine peripheral T-cell lymphoma)" if ip == "T" else "1771 (median)")
    efolds = rt_efolds_in_vivo(line) * rt_scale          # rt_scale = RT_BRAIN_ESCALATION_FACTOR for 36 Gy whole brain
    k = it_mtx_derived_kill(interval_days, ic50_nM=ic50_nM)
    pool = lawful_pool(ip, CNS)
    esc = J._escapes(ip)

    def ok(w):
        with with_windows({VERDINEXOR: w, IT_MTX: w}):
            reg = []
            for n in LAWFUL_PROGRAMS[ip]:
                a = [v for kk, v in pool.items() if kk.startswith(n)][0]
                if a.name.startswith(VERDINEXOR):
                    a = replace(a, access=verdinexor_access)
                reg.append(a)
            reg.append(rt_agent(ip, CNS, efolds))
            reg.append(it_mtx_agent(k))
            if extra_agent:
                allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[CNS]
                reg.append(next(a for kk, a in allag.items() if kk.startswith(extra_agent)))
            kw = {} if growth is None else {"growth": growth}
            return G.evaluate_best_schedule(reg, esc, compartment=CNS, **kw).horizon_strict.cure_inside_window

    if not ok(hi):
        return None
    while hi - lo > step:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi, round(hi / interval_days)
