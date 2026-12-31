"""Does a programme clear each site, and by how much? The computed margin, per site, per route.

THE CONDITION. At a site holding N0 cells, under a programme running for T days, with the tumour
growing at g per day and each agent killing at k_a per day with access a_a at that site:

    ln N(T) = ln N0 + g*T - sum_a k_a * access_a * T_a  - sum_oneoff L

Dividing by g*T and writing kappa_a = k_a / g, the site CLEARS when

    sum_a kappa_a * access_a * (T_a / T)  +  sum_oneoff L / (g*T)   >=   1 + ln(N0) / (g*T)

Everything on the left is a kill, everything on the right is what has to be overcome. The margin is
left minus right. It is dimensionless, and the growth rate cancels out of every rate-based term,
which is why this line carries kills as kappa: the one quantity nobody has measured in this tumour
does not drive the rate-based part of the answer. It does still drive the one-off terms and the
burden term, so it is swept.

A RESPONSE IS NOT A CLEARED SITE. The condition above is about reaching fewer than one cell, not
about shrinking. A sibling line has the randomised proof: 76% complete response against 21%, and
one-year disease-free survival of 23.8% against 7.7% with 70% local failure in the better arm. So
this module reports three states and never conflates the first two:
    CLOSED   the margin is positive: the burden reaches below one cell inside the course
    PARTIAL  the burden falls (the kill exceeds growth) but not to zero inside the course
    OPEN     the kill does not even hold the tumour still
A response-derived input can at most produce PARTIAL on its own, and the catalogue's one
shrinkage-derived figure is a one-off log-kill with a cap, for that reason.

CAPACITY, not rate, for the immune agents. A vaccine or a checkpoint antibody does not kill at a
fixed rate per cell: it clears a burden up to the capacity of the response it raises and is
overwhelmed above it. So an immune agent contributes only where the burden is below a threshold
drawn from a prior, which is why cytoreduction has to come first and why an immune agent cannot
carry a bulky site on its own.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from canine_dsp import mammary_catalogue as cat
from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_sites as st
from canine_dsp import mammary_toxicity as tox
from canine_dsp.mammary_evidence import LEDGER, UnknownName

CLOSED, PARTIAL, OPEN = "CLOSED", "PARTIAL", "OPEN"
#: A fourth state, kept separate on purpose. The rate arithmetic does not clear the site, and the
#: trial's own outcome says the site stayed clear in most treated dogs. That is a real finding and
#: a weaker claim than CLOSED, so it gets its own word rather than being folded into either.
CLOSED_ON_THE_OUTCOME = "CLOSED ON THE OUTCOME, NOT ON THE ARITHMETIC"
STATES = (CLOSED, CLOSED_ON_THE_OUTCOME, PARTIAL, OPEN)

#: Agents whose effect on a site is read as a share of dogs in whom the site never declared
#: itself, rather than as a kill rate. See mammary_inputs, the CLEARANCE section: a kill read off
#: a survival ratio can never exceed the growth rate, so a model built only on survival ratios can
#: never close anything, however large the ratio. The outcome reading is the other path, and the
#: two are reported side by side and never multiplied together.
OUTCOME_CALIBRATED = ("cytokine_vaccine", "bed_gene_transfer")

#: Burden an immune response can clear, as log10 cells. A prior, swept, and the reason it is a
#: prior rather than a measurement is that no canine study reports the burden at which a tumour
#: vaccine stops working; what is measured is that the vaccine worked in the adjuvant setting
#: (microscopic disease) and did not rescue dogs with the inflammatory form (bulky disease).
IMMUNE_CAPACITY_LOG10 = (5.0, 8.0)


@dataclass(frozen=True)
class Draw:
    """One draw of the quantities every site shares."""
    growth: np.ndarray            # per day
    burden_log10: np.ndarray      # log10 cells at a site
    lethal_log10: np.ndarray
    immune_capacity_log10: np.ndarray
    n: int


#: Each stratum's own growth rate. One rate for all five was derived from the FASTEST stratum and
#: gave every stratum the easiest kill requirement it has, because growth sits in the denominator
#: of that requirement. See the inputs for the derivation.
GROWTH_BY_STAGE = {
    "stage 0": "nh.growth_rate_stage_0", "stage I": "nh.growth_rate_stage_i",
    "stage II": "nh.growth_rate_stage_ii", "stage IIIA": "nh.growth_rate_stage_iiia",
    "stage IIIB": "nh.growth_rate_stage_iiib",
}


def draw_shared(rng: np.random.Generator, n: int = 20000,
                stage: str = "stage IIIB") -> Draw:
    return Draw(
        growth=LEDGER.get(GROWTH_BY_STAGE[stage], "model").draw(rng, n),
        burden_log10=LEDGER.get("nh.residual_burden_log10", "model").draw(rng, n),
        lethal_log10=LEDGER.get("nh.lethal_burden_log10", "model").draw(rng, n),
        immune_capacity_log10=rng.uniform(*IMMUNE_CAPACITY_LOG10, n),
        n=n,
    )


def _not_cured_by_the_operation(rng: np.random.Generator, n: int, stage: str) -> np.ndarray:
    """Which drawn dogs still carry disease after a complete excision, at this stratum's own rate.

    The cure fraction is the one the net-survival half already fits from this disease's published
    cancer-specific survival, so the two halves now read the same number instead of disagreeing.
    """
    from canine_dsp import mammary_net_survival as _ns
    pi = float(_ns.SURGERY_ALONE[stage].cure_fraction)
    return rng.random(n) >= pi


def access_at(agent: cat.Agent, site_key: str, rng: np.random.Generator, n: int) -> np.ndarray:
    """How much of the agent reaches that site, relative to a freely perfused one."""
    s = st.site(site_key)
    if agent.only_at_sites and site_key not in agent.only_at_sites:
        return np.zeros(n)
    b = s.barrier
    if b in (st.CONTINUOUS, st.FENESTRATED, st.NODE, st.MARROW, st.IN_BLOOD, st.LYMPH_VESSEL):
        if agent.modality == "antibody" and b not in (st.NODE, st.IN_BLOOD, st.LYMPH_VESSEL):
            return LEDGER.get("access.antibody_into_perfused_tissue", "model").draw(rng, n)
        return np.ones(n)
    if b == st.FIELD:
        return np.full(n, 0.6) if agent.modality != "procedure" else np.ones(n)
    if b == st.CAVITY:
        return LEDGER.get("access.into_a_body_cavity", "model").draw(rng, n)
    if b == st.BONE_MINERAL:
        key = ("access.bisphosphonate_into_bone" if agent.cls == es.BONE_AGENT
               else "access.small_molecule_into_bone_lesion")
        return np.clip(LEDGER.get(key, "model").draw(rng, n), 0.0, 1.0)
    if b in (st.BLOOD_BRAIN, st.BLOOD_CSF):
        if agent.key == "lapatinib":
            # The one agent whose concentration inside a deposit of this tumour type behind an
            # intact barrier has been measured, read against the concentration that halves
            # proliferation of this disease's own cells. Access is the ratio, capped at 1: the
            # model never credits an agent with more kill at a site than in the blood.
            conc = LEDGER.get("access.lapatinib_in_resected_brain_tumour", "model").draw(rng, n)
            ic50 = LEDGER.get("access.lapatinib_ic50_canine_mammary_cells", "model").draw(rng, n)
            return np.clip(conc / np.maximum(ic50, 1e-6) / 10.0, 0.0, 1.0)
        if agent.cls == es.CYTOTOXIC:
            return LEDGER.get("access.platinum_into_csf", "model").draw(rng, n)
        if agent.modality in ("antibody", "biological", "procedure"):
            return np.zeros(n)
        return LEDGER.get("access.platinum_into_csf", "model").draw(rng, n)
    raise UnknownName(f"no access rule for barrier {b!r}")


def _kappa(agent: cat.Agent, rng: np.random.Generator, n: int, d: Draw) -> np.ndarray:
    """The agent's kill as a multiple of the growth rate."""
    if agent.kill_kind == cat.NO_KILL_TERM:
        return np.zeros(n)
    if agent.kill_kind == cat.KAPPA:
        return LEDGER.get(agent.kill_key, f"model:{agent.key}").draw(rng, n)
    if agent.kill_kind == cat.CONCENTRATION_VS_POTENCY:
        # Carried entirely through access: being above the killing concentration is what the
        # measurement supports, and nothing more. The kill it then delivers is BORROWED from
        # another class -- the cytotoxic adjuvant kappa -- because no survival-controlled kill
        # exists for this agent in this disease. Direction of that cross-class transfer, which
        # rule 15 requires in writing: a kinase inhibitor given continuously is expected to arrest
        # growth rather than to kill outright, so a cytotoxic kappa measured from adjuvant
        # chemotherapy is if anything GENEROUS for it, and the figure itself (0 to 0.17) is the
        # smallest kill term on the line. The agent therefore cannot be credited with an effect
        # its own sources never measured: its own sources set only whether it ARRIVES.
        return LEDGER.get("kill.cytotoxic_adjuvant", f"model:{agent.key}").draw(rng, n)
    if agent.kill_kind == cat.HAZARD_RATIO:
        hr = LEDGER.get(agent.kill_key, f"model:{agent.key}").draw(rng, n)
        # A hazard ratio on recurrence is not a kill rate. Converted on the only basis that does
        # not invent anything: a proportional reduction in the recurrence hazard is read as the
        # same proportional reduction in the net growth the recurrence comes from.
        return np.clip(1.0 - hr, 0.0, 1.0)
    if agent.kill_kind == cat.ONE_OFF:
        return np.zeros(n)                      # handled separately, in logs
    raise UnknownName(agent.kill_kind)


#: An agent whose one-off depth is credited to EVERY dog must say why. Only the operation
#: qualifies, and only because its figure is a margin status rather than a response: a complete
#: excision is not a tumour that happened to shrink.
ONE_OFF_CREDITED_TO_EVERY_DOG = ("mastectomy",)


def _one_off_logs(agent: cat.Agent, rng: np.random.Generator, n: int) -> np.ndarray:
    """The one-off depth, charged ONLY to the dogs in the responding state.

    THE FAULT THIS CLOSES. A one-off log-kill is read off the dogs whose tumours actually fell.
    Charging it to every dog credits the responder's depth to the dogs the same paper records as
    stable or progressing -- the per-dog-state-as-a-rate fault, in its generous direction. The
    repair is NOT to multiply the depth by the response rate, which would charge every dog a
    fraction of a response nobody had; it is to draw the STATE per dog and charge a non-responder
    zero, because the measurement says that dog's tumour did not fall.
    """
    if agent.kill_kind != cat.ONE_OFF:
        return np.zeros(n)
    logs = LEDGER.get(agent.kill_key, f"model:{agent.key}").draw(rng, n)
    if not agent.responds_in:
        if agent.key not in ONE_OFF_CREDITED_TO_EVERY_DOG:
            raise UnknownName(
                f"{agent.key} carries a one-off depth with no response rate and is not on the list "
                f"of agents credited to every dog. Either register its cohort's response rate as "
                f"`responds_in`, or add it to ONE_OFF_CREDITED_TO_EVERY_DOG with the reason.")
        return logs
    p = LEDGER.get(agent.responds_in, f"model:{agent.key}").draw(rng, n)
    return logs * (rng.random(n) < p)


#: Sites that are NOT where this disease's treatment trials measured their effect. Every kill rate
#: on this line comes from a trial whose endpoint was the dog's survival or its local relapse after
#: removal of a PRIMARY tumour; none measured what a drug does to an established deposit in bone,
#: brain or marrow. Access to those sites is measured, separately and per barrier class -- but
#: access and response are two different halves of distant credit, and until now they were treated
#: alike: access was scaled per site and the RESPONSE was carried over whole.
#: Agents whose one-off log-kill is ALREADY inside `nh.residual_burden_log10`, and must therefore
#: not be applied to it a second time. See the note where this is enforced.
ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN = ("mastectomy",)

#: The site each agent's kill or access figure WAS MEASURED AT. `WHOLE_DOG_CALIBRATION` means the
#: figure is a whole-dog outcome in an adjuvant arm after a complete operation -- the endpoint
#: counts the dog, and the way a dog in that arm fails IS distant disease, so a distant shortfall
#: is already inside the number and must not be charged again.
#:
#: WHY THIS REPLACED A BLANKET DISCOUNT. The first version of this check halved the credit at
#: every distant site for every agent. That is wrong in both directions at once: it charges the
#: whole-dog calibrations a discount their own trials already contain, and it lets a genuinely
#: site-specific figure travel to a different compartment at only half price. The question is not
#: whether a site is distant. It is whether THE SITE THE NUMBER WAS MEASURED AT IS THE SITE IT IS
#: BEING CREDITED AT.
WHOLE_DOG_CALIBRATION = "the whole dog, in an adjuvant arm after a complete operation"

KILL_MEASURED_AT = {
    "mastectomy": "operated field",
    "bed_gene_transfer": "operated field",
    "chest_wall_radiation": "operated field",
    "zoledronate": "bone",
    # Resected human brain metastases. Already a CEILING (a deposit big enough to resect enhances
    # with gadolinium, and enhancement is the barrier already broken); on top of that it is a
    # measurement in brain SUBSTANCE and says nothing about the coverings, the fluid, bone or any
    # perfused organ, which is where this agent was being credited at full strength.
    "lapatinib": "brain substance",
}


def measurement_site_of(agent_key: str) -> str:
    """Where this agent's figure was measured. Unlisted agents are whole-dog calibrations."""
    return KILL_MEASURED_AT.get(agent_key, WHOLE_DOG_CALIBRATION)


def crosses_compartments(agent_key: str, site_key: str) -> tuple[bool, str]:
    """Is this agent's figure being credited somewhere other than where it was measured?"""
    at = measurement_site_of(agent_key)
    if at == WHOLE_DOG_CALIBRATION:
        return False, ("calibrated on whole-dog survival in an arm whose failure mode IS distant "
                       "disease, so the distant shortfall is already inside the calibration and "
                       "charging it again would charge it twice")
    if at == site_key:
        return False, f"credited at {site_key!r}, the site it was measured at"
    return True, f"measured at {at!r} and credited at {site_key!r}"


def _kill_profile(programme: tox.Programme, site_key: str, rng: np.random.Generator,
                  d: Draw, defeated: tuple[str, ...], stage: str,
                  cross_compartment_credit: float = 1.0,
                  ) -> tuple[np.ndarray, np.ndarray, dict, int]:
    """Per-agent effective kappa at this site, the one-off logs, and the course length.

    `cross_compartment_credit` scales the RESPONSE half of the credit at a site where no trial on this
    disease measured a response, leaving the access half as measured. 1.0 is the reading this line
    has used throughout; 0.5 is the reading a sibling line adopted after finding the same fault,
    and it can only make a verdict worse here, never better.
    """
    T = max((cat.agent(k).days for k in programme.doses), default=1)
    n = d.n
    kappas: dict[str, tuple[np.ndarray, int]] = {}
    oneoff = np.zeros(n)
    contributions: dict[str, float] = {}
    for key, fraction in programme.doses.items():
        a = cat.agent(key)
        if a.cls in defeated or (a.only_in_stages and stage not in a.only_in_stages):
            contributions[key] = 0.0
            kappas[key] = (np.zeros(n), a.days)
            continue
        acc = access_at(a, site_key, rng, n)
        if a.cls in es.IMMUNE_CLASSES:
            acc = acc * (d.burden_log10 <= d.immune_capacity_log10)
        # The RESPONSE half of distant credit. Access is already in `acc`, measured per barrier
        # class; this is the separate question of whether the agent's measured EFFECT was ever
        # measured against a deposit at this site, and for every distant site it was not.
        crosses, _ = crosses_compartments(a.key, site_key)
        response = cross_compartment_credit if crosses else 1.0
        k = _kappa(a, rng, n, d) * acc * fraction * response
        kappas[key] = (k, a.days)
        logs = _one_off_logs(a, rng, n) * acc * response
        if a.key in ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN:
            # THE OPERATION WAS BEING CREDITED TWICE. The starting burden is, in its own words,
            # "the number of tumour cells left in the dog AFTER an operation that the pathologist
            # calls complete" -- it is a post-operative quantity, derived from post-operative
            # cohorts. Subtracting the operation's own log-kill from it again removes 3 to 6
            # further natural logs that the burden has already accounted for. The input is kept
            # and still readable, because it is what distinguishes a complete margin from an
            # incomplete one and that matters for the comparator; it simply may not be spent
            # twice on the same burden.
            logs = np.zeros(n)
        oneoff += logs
        contributions[key] = float(np.median(k)) if float(np.median(k)) else float(
            np.median(logs))
    return kappas, oneoff, contributions, T


def burden_path(programme: tox.Programme, site_key: str, rng: np.random.Generator, d: Draw,
                defeated: tuple[str, ...] = (), stage: str = "stage IIIB", step: int = 7,
                horizon: int = 0, cross_compartment_credit: float = 1.0) -> dict:
    """Follow ln(burden) through the course, day block by day block.

    WHY NOT JUST EVALUATE AT THE END. Agents stop at different times, so the burden reaches its
    lowest point when the last agent that was holding it stops, not at the end of the longest
    one. Reading the condition only at the end would miss a programme that cleared the site and
    would also miss one that cleared it and let it grow back.
    """
    kappas, oneoff, contributions, T = _kill_profile(
        programme, site_key, rng, d, defeated, stage, cross_compartment_credit)
    horizon = horizon or T
    # WHO IS BEING ASKED ABOUT. The two halves of this model used to contradict each other: the
    # net-survival half fits a cure fraction of 78% in stage 0, while this half charged EVERY dog
    # a residual burden of at least a thousand cells, with no mass at zero. A dog cannot be both
    # cured by the operation and carrying a million cells. Charging every dog the residual is the
    # worst-possible value of a quantity nobody measured, and it predicts universal recurrence in
    # a disease whose measured local recurrence under surgery alone is 76 of 350.
    #
    # The clearing question therefore applies TO THE DOGS THE OPERATION DID NOT CURE. The verdict
    # for them is unchanged -- their arithmetic is the same arithmetic -- but it is now scoped to
    # them, which is both honest and more useful than a verdict about a dog most of them are not.
    needs_clearing = _not_cured_by_the_operation(rng, d.n, stage)
    ln_n = d.burden_log10 * np.log(10.0) - oneoff          # one-off kills land at the start
    lowest = ln_n.copy()
    start = ln_n.copy()
    ever_fell = np.zeros(d.n, dtype=bool)
    for t in range(0, horizon, step):
        rate = np.zeros(d.n)
        for key, (k, days) in kappas.items():
            if t < days:
                rate += k
        ln_n = ln_n + d.growth * step * (1.0 - rate)
        lowest = np.minimum(lowest, ln_n)
        ever_fell |= ln_n < start - 1e-9
    return {"needs clearing at all": needs_clearing,
            "share the operation already cured": float(1.0 - needs_clearing.mean()),
            "lowest ln burden": lowest, "final ln burden": ln_n, "ever fell": ever_fell,
            "contributions": contributions, "course days": T, "start ln burden": start}


def margin(programme: tox.Programme, site_key: str, rng: np.random.Generator,
           d: Draw | None = None, defeated: tuple[str, ...] = (),
           stage: str = "stage IIIB", horizon: int = 0,
           cross_compartment_credit: float = 1.0) -> dict:
    """The computed margin at one site, with the named agent classes defeated.

    The margin is the number of natural logs by which the burden passes below one cell at its
    lowest point, divided by the logs it started at, so that it is comparable across sites with
    different burdens: positive means cleared.
    """
    d = d or draw_shared(rng)
    path = burden_path(programme, site_key, rng, d, defeated, stage, horizon=horizon,
                       cross_compartment_credit=cross_compartment_credit)
    lowest, start = path["lowest ln burden"], path["start ln burden"]
    cleared = lowest <= 0.0
    m = -lowest / np.maximum(start, 1e-9)
    central = float(np.median(m))
    outcome = outcome_calibrated_clearance(programme, site_key, rng, d.n, defeated)
    if float(np.mean(cleared)) > 0.5:
        state = CLOSED
    elif outcome["applies"] and outcome["share of dogs in whom the site stays clear"] > 0.5:
        # The site clears in most dogs on the trial's own outcome, while the rate arithmetic says
        # the burden is only held or slowed. BOTH are reported: the state is CLOSED ON THE
        # OUTCOME, which is a weaker claim than CLOSED and a stronger one than PARTIAL, and the
        # record must never print it as CLOSED without the qualifier.
        state = CLOSED_ON_THE_OUTCOME
    elif float(np.mean(path["ever fell"])) > 0.5:
        state = PARTIAL
    else:
        state = OPEN
    return {
        "site": site_key, "stage": stage, "state": state, "margin": central,
        "share of the space closed": float(np.mean(cleared)),
        "shrinks but does not clear": float(np.mean(path["ever fell"] & ~cleared)),
        "contributions": path["contributions"], "course days": path["course days"],
        "regrows after the course": float(np.mean(
            (path["final ln burden"] > 0) & cleared)),
        "outcome reading": outcome,
    }


def outcome_calibrated_clearance(programme: tox.Programme, site_key: str,
                                 rng: np.random.Generator, n: int = 20000,
                                 defeated: tuple[str, ...] = ()) -> dict:
    """The second path to a verdict: does the trial's own outcome say this site stays clear?

    This is not a kill rate and is not converted into one. It is the share of treated dogs in whom
    the site never declared itself, measured against the untreated series. It applies ONLY where
    the agents that produced it are in the programme and are not defeated by the route in
    question, and only at sites their own trial actually observed: the operated field, which it
    reports directly, and the distant organs, which it reports as freedom from distant metastasis.
    It says nothing about the brain, which no dog in that trial was imaged for, or about a site
    its dogs could not have declared within the follow-up.
    """
    carriers = [k for k in programme.doses if k in OUTCOME_CALIBRATED
                and cat.agent(k).cls not in defeated]
    s = st.site(site_key)
    observed = s.barrier not in (st.BLOOD_BRAIN, st.BLOOD_CSF, st.BONE_MINERAL)
    if not carriers or not observed:
        return {"applies": False, "share of dogs in whom the site stays clear": 0.0,
                "why not": ("no agent in the programme carries an outcome measurement"
                            if not carriers else
                            "that trial's dogs were never examined at this site, so its outcome "
                            "says nothing about it")}
    share = LEDGER.get("clear.share_of_sites_cleared_by_the_programme",
                       f"model:{site_key}").draw(rng, n)
    return {"applies": True, "carriers": tuple(carriers),
            "share of dogs in whom the site stays clear": float(np.median(share)),
            "share of the space above a half": float(np.mean(share > 0.5))}


def dominant_unknown(programme: tox.Programme, site_key: str, n: int = 20000,
                     stage: str = "stage IIIB", defeated: tuple[str, ...] = ()) -> dict:
    """Which swept quantity moves the outcome most, by the variance it explains."""
    rng = np.random.default_rng(99)
    d = draw_shared(rng, n)
    path = burden_path(programme, site_key, np.random.default_rng(99), d, defeated, stage)
    m = -path["lowest ln burden"]
    axes = {"residual burden at the site": d.burden_log10, "growth rate": d.growth,
            "burden an immune response can clear": d.immune_capacity_log10}
    shares = {}
    for name, x in axes.items():
        shares[name] = 0.0 if np.std(x) == 0 or np.std(m) == 0 else float(
            np.corrcoef(x, m)[0, 1] ** 2)
    total = sum(shares.values()) or 1.0
    base = margin(programme, site_key, np.random.default_rng(99), d, defeated, stage)
    return {"site": site_key, "state": base["state"], "margin": base["margin"],
            "variance share": {k: v / total for k, v in sorted(
                shares.items(), key=lambda kv: -kv[1])},
            "dominant": max(shares, key=shares.get)}
