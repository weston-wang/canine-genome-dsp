"""Net survival: is the dog more likely to be alive under the programme than under surgery alone?

THE THING THIS MODULE IS BUILT AROUND. This is an operation-first disease, and the operation
already cures a large share of the dogs in the early strata. An adjuvant treatment's benefit can
only reach the dogs the operation did NOT cure, while its harm is paid by every dog treated. So
the same drug, with the same kill and the same toxicity, is a different proposition in stage 0
and in stage IIIB, and the difference is not a matter of degree: in the lowest stratum most of the
harm lands on dogs that were already cured before the first dose.

THAT ASYMMETRY IS NOT THIS LINE'S ASSUMPTION. It is what the largest adjuvant dataset in the
counterpart human disease reports: across about 100,000 women in 123 randomised trials the
PROPORTIONAL reduction in breast cancer mortality was "little affected by age, nodal status,
tumour diameter or differentiation, oestrogen receptor status", from which the trialists draw the
conclusion in their own words -- "low absolute risk implies low absolute benefit". Harm has no
such scaling: it is charged per dog treated. The ledger carries that as a direction input and this
module is its consumer.

HOW THE GATE IS SCORED.
  * Against STANDARD OF CARE, which here is surgery alone, not against doing nothing.
  * Over the WHOLE curve -- 30, 90, 180, 365 and 730 days -- not at one endpoint. A programme that
    is behind at 30 days and ahead at 730 is a different thing from one that is ahead throughout,
    and a single endpoint hides which one it is.
  * Mortality is DECOMPOSED per episode, each with its own denominator, never as one cohort
    figure. Four anaesthetic episodes pay the anaesthetic risk four times.
  * The operation is in EVERY arm including doing nothing, so it is netted out of both sides.
  * A programme fails when it kills more dogs than the cancer it prevents.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import brentq

from canine_dsp import mammary_catalogue as cat
from canine_dsp import mammary_inputs as mi
from canine_dsp import mammary_toxicity as tox
from canine_dsp.mammary_evidence import LEDGER

CHECKPOINTS = (30, 90, 180, 365, 730)


# ------------------------------------------------------------------ the curve under surgery alone
@dataclass(frozen=True)
class SurgeryAlone:
    """A cure-fraction mixture fitted to this stratum's own measured curve.

    S_cancer(t) = pi + (1 - pi) * exp(-lambda t), fitted to two cancer-specific measurements of the
    same cohort: the share alive and cancer-free at one year, and the median cancer-specific
    survival. Both come from the 433 bitches who had surgery and nothing else.
    """
    stage: str
    cure_fraction: float
    hazard_per_day: float
    fitted_to: str

    def cancer_survival(self, t: float | np.ndarray) -> float | np.ndarray:
        return self.cure_fraction + (1 - self.cure_fraction) * np.exp(-self.hazard_per_day * t)


def _fit(stage: str) -> SurgeryAlone:
    """Fit pi and lambda to this stratum's two cancer-specific measurements.

    THE FIRST VERSION OF THIS FUNCTION REPORTED A SOLVER LIMITATION AS A FACT ABOUT THE DISEASE.
    It handed the residual to `brentq`, which requires a sign change across the bracket. For stage
    II the residual is POSITIVE AT BOTH ENDS with its root in the middle (+0.50 at the slow end,
    +0.26 at the fast end, dipping through zero at lambda = 0.00129), so brentq raised, the except
    branch caught it, and the stratum was recorded as admitting NO CURE FRACTION -- with a written
    explanation of what that meant for the biology. It admits one: pi = 0.36. Stage I likewise
    admits pi = 0.0625, not zero.

    Two entries of this line's record were built on that artefact in opposite directions, and both
    were wrong. The growth rate this line derived per stratum from ln2/lambda used the broken
    lambdas; the superseded single rate's own note objected that a low stage's long median is a
    cure-fraction effect rather than a slower tumour, and that note was right about the mechanism
    while the fit it relied on was hiding the cure fraction it named.

    So the search is now over lambda by scan and refine, which does not need a sign change, and a
    stratum is recorded as admitting no plateau only when the best achievable residual is still
    large -- a statement about the fit's quality, not about which exception was raised.
    """
    s1 = 1.0 - LEDGER.get(f"nh.cancer_death_1y.{_tag(stage)}", "net survival").central()
    key = f"nh.median_css_days.{_tag(stage)}"
    if key in LEDGER.keys():
        med = LEDGER.get(key, "net survival").central()

        def pi_at(lam: float) -> float:
            u = np.exp(-lam * 365.0)
            return float(np.clip((s1 - u) / (1.0 - u), 0.0, 0.999)) if u < 1.0 else 0.0

        def resid(lam: float) -> float:
            pi = pi_at(lam)
            return pi + (1 - pi) * np.exp(-lam * med) - 0.5

        grid = np.geomspace(1e-6, 0.2, 20001)
        vals = np.abs([resid(float(x)) for x in grid])
        lam = float(grid[int(np.argmin(vals))])
        # refine around the best grid point
        lo, hi = lam / 1.5, lam * 1.5
        for _ in range(80):
            a, b = lo + (hi - lo) / 3.0, hi - (hi - lo) / 3.0
            if abs(resid(a)) < abs(resid(b)):
                hi = b
            else:
                lo = a
        lam = 0.5 * (lo + hi)
        pi = pi_at(lam)
        best = abs(resid(lam))
        if best > 0.02:
            lam = float(np.log(2.0) / med)
            return SurgeryAlone(
                stage, 0.0, lam,
                f"cancer death at one year {1 - s1:.0%} and median cancer-specific survival "
                f"{med:.0f} days. NO PLATEAU FITS THESE TWO: the best achievable residual is "
                f"{best:.3f}, so pi is 0 and the hazard is ln2 over the median ({lam:.6f}/day). "
                f"This is a statement about how well a mixture fits, not about which exception a "
                f"solver raised")
        # WHERE pi IS CLIPPED TO ZERO THE ONE-YEAR POINT IS NO LONGER HONOURED, because pi is
        # parameterised FROM that point. The residual then measures the median alone and can read
        # 0.0000 while the curve misses the other published number -- which is how stage IIIA looked
        # like a perfect fit while sitting 3.3 points off its own one-year survival. Say the miss.
        at_one_year = float(pi + (1 - pi) * np.exp(-lam * 365.0))
        miss = abs(at_one_year - s1)
        if pi <= 0.0 and miss > 0.005:
            return SurgeryAlone(
                stage, 0.0, float(lam),
                f"cancer death at one year {1 - s1:.0%} and median cancer-specific survival "
                f"{med:.0f} days. THESE TWO ADMIT NO NON-NEGATIVE PLATEAU: the cure fraction a "
                f"mixture would need is negative, so it is clipped to 0 and the curve matches the "
                f"median exactly while missing the one-year point ({at_one_year:.3f} against the "
                f"published {s1:.3f}). Mortality in this stratum is more front-loaded than any "
                f"cure-fraction mixture can represent, which is a statement about the SHAPE of the "
                f"curve, not about which exception a solver raised")
        return SurgeryAlone(
            stage, float(pi), float(lam),
            f"cancer death at one year {1 - s1:.0%} and median cancer-specific survival "
            f"{med:.0f} days, both from the surgery-alone cohort; they are fitted by a cure "
            f"fraction of {pi:.1%} with hazard {lam:.6f}/day, residual {best:.4f}")
    ref = _fit("stage I")
    lam = ref.hazard_per_day
    pi = (s1 - np.exp(-lam * 365)) / (1 - np.exp(-lam * 365))
    return SurgeryAlone(stage, float(min(max(pi, 0.0), 0.999)), float(lam),
                        f"cancer death at one year {1 - s1:.0%}; the median is not reached in this "
                        f"stratum, so the hazard is borrowed from stage I and only the cure "
                        f"fraction is fitted")


def _tag(stage: str) -> str:
    return stage.replace("stage ", "")


SURGERY_ALONE = {s: _fit(s) for s in mi.STAGES}


def other_cause_survival(stage: str, t: float | np.ndarray) -> float | np.ndarray:
    """Survival of everything that is not this cancer. See other_cause_hazard for the derivation."""
    return np.exp(-other_cause_hazard() * np.asarray(t, dtype=float))


# ------------------------------------------------------------------------- what a programme costs
def anaesthetic_episodes_of(programme: tox.Programme, rng: np.random.Generator | None = None,
                            n: int = 1) -> np.ndarray:
    """How many general anaesthetics this programme actually needs.

    DERIVED FROM THE AGENTS, NOT PASSED IN. The default used to be one episode for any programme,
    which is right only for a programme whose single procedure is the operation. A canine
    radiation course is anaesthetised ONCE PER FRACTION, so a programme containing it needs as
    many episodes as it has fractions; charging one undercounts the course's mortality by every
    fraction after the first. An agent given during another agent's operation declares zero.
    """
    rng = rng or np.random.default_rng(0)
    total = np.zeros(n)
    for a in programme.agents():
        if a.episodes_key:
            total = total + np.round(LEDGER.get(
                a.episodes_key, consumer=f"net survival:{a.key}").draw(rng, n))
        else:
            total = total + a.anaesthetic_episodes
    return total


#: Which anaesthetic-risk band each stratum's dog belongs in. A late-stage dog is not an
#: early-stage dog having the same operation; the cohort's own ASA split says so, 27-fold.
ANAESTHETIC_BAND_BY_STAGE = {
    "stage 0": "harm.anaesthetic_death_early_stage",
    "stage I": "harm.anaesthetic_death_early_stage",
    "stage II": "harm.anaesthetic_death_early_stage",
    "stage IIIA": "harm.anaesthetic_death_per_episode",   # between the bands, by the all-dog figure
    "stage IIIB": "harm.anaesthetic_death_late_stage",
}


def treatment_mortality(programme: tox.Programme, rng: np.random.Generator, n: int,
                        anaesthetic_episodes: int | None = None,
                        stage: str | None = None) -> np.ndarray:
    """Per-dog chance of dying OF THE TREATMENT, decomposed per episode and per agent.

    The operation's own rows are excluded here when `netted_out` is true, because every arm has
    the operation; what is charged is each ADDITIONAL episode and each agent's own death row.
    """
    survive = np.ones(n)
    for agent_key, ledger_key, times in tox.death_rows(programme):
        if agent_key == "mastectomy":
            continue                     # netted out: in every arm, including no treatment
        inp = LEDGER.get(ledger_key, consumer=f"net survival:{agent_key}")
        p = np.clip(inp.draw(rng, n), 0.0, 1.0)
        survive *= (1.0 - p) ** times
    if stage is not None:
        key = ANAESTHETIC_BAND_BY_STAGE[stage]
        # read with the subject the cohort actually studied: these bands are from 98,036 dogs
        # having ANY surgical procedure, so they are a transfer and the guard must see that
        band = LEDGER.get(key, consumer=f"net survival:{stage}",
                          about=("mammary carcinoma"
                                 if key == "harm.anaesthetic_death_per_episode"
                                 else "any surgical procedure"))
    else:
        band = LEDGER.get("harm.anaesthetic_death_per_episode", "net survival:extra episodes")
    if anaesthetic_episodes is None:
        episodes = anaesthetic_episodes_of(programme, rng, n)
    else:
        episodes = np.full(n, float(anaesthetic_episodes))
    extra = np.maximum(episodes - 1.0, 0.0)       # the first is the operation's own
    if float(np.max(extra)) > 0.0:
        p = np.clip(band.draw(rng, n), 0.0, 1.0)
        survive = survive * (1.0 - p) ** extra
    return 1.0 - survive


def cancer_survival_under(programme_kill: float, stage: str, t: float | np.ndarray,
                          ) -> float | np.ndarray:
    """The cancer-specific curve when the programme clears a share of the uncured dogs.

    `programme_kill` is the share of the dogs the operation did NOT cure that the programme does
    cure. Nothing else about the curve changes: the dogs the programme fails to cure die on the
    same hazard they would have died on, which is the conservative reading of a treatment that
    either clears a deposit or does not.
    """
    s = SURGERY_ALONE[stage]
    pi = s.cure_fraction + (1 - s.cure_fraction) * programme_kill
    return pi + (1 - pi) * np.exp(-s.hazard_per_day * np.asarray(t, dtype=float))


def other_cause_hazard(stage: str = "") -> float:
    """The daily hazard of dying of everything that is not this cancer, for a dog of about ten.

    DERIVED FROM THE STAGE 0 STRATUM AND APPLIED TO ALL OF THEM, deliberately. In that stratum the
    cancer kills 3% in a year, so almost the whole gap between the all-cause curve and the
    cancer-specific curve is the rest of the dog's life, and the quotient of the two at two years
    is a clean read on it. Taking it from each stratum's own quotient instead produces an
    artefact: where the cancer dominates, the two curves nearly coincide and the method returns an
    other-cause hazard near zero, which would say an advanced-stage dog is immortal but for her
    tumour. The strata differ in their cancer, not in the rest of the animal, and she is the same
    ten-year-old dog in every one of them.
    """
    ref = "stage 0"
    alive_any = LEDGER.get(f"nh.alive_2y_any_cause.{_tag(ref)}", "net survival").central()
    cancer = float(SURGERY_ALONE[ref].cancer_survival(730))
    ratio = min(max(alive_any / max(cancer, 1e-6), 1e-6), 1.0)
    return float(-np.log(ratio) / 730.0)


def other_cause_hazard_from_own_stratum(stage: str) -> float:
    """The same quantity taken from this stratum's own two curves, kept as a cross-check.

    Reported beside the figure actually used so that the artefact described above is visible
    rather than hidden: in the advanced strata this returns a near-zero hazard, which is why it is
    not the one the gate reads.
    """
    alive_any = LEDGER.get(f"nh.alive_2y_any_cause.{_tag(stage)}", "cross-check").central()
    cancer = float(SURGERY_ALONE[stage].cancer_survival(730))
    ratio = min(max(alive_any / max(cancer, 1e-6), 1e-6), 1.0)
    return float(-np.log(ratio) / 730.0)


def harm_paid_by_dogs_who_never_needed_it(stage: str) -> dict:
    """The share of any harm that lands on a dog the treatment could never have helped.

    THE NUMBER THIS MODULE EXISTS TO COMPUTE. A dog cannot be helped by an adjuvant treatment if
    the operation already cured her, and she cannot be helped either if something else kills her
    before this cancer would have. Both groups pay the harm in full, because no treatment can tell
    them apart from the dog it might save.

        P(this cancer eventually kills her) = (1 - pi) * lambda / (lambda + mu)

    with lambda the cancer hazard on the uncured dogs and mu the hazard of everything else, both
    taken from the same cohort's own curves. One minus that is the share of the harm that buys
    nothing. The two components are reported separately so that neither can be mistaken for the
    other: this disease's early strata have no fitted cure fraction, and their asymmetry comes
    from competing risk instead.
    """
    s = SURGERY_ALONE[stage]
    mu = other_cause_hazard()
    lam = s.hazard_per_day
    p_cancer_death = (1 - s.cure_fraction) * lam / (lam + mu) if (lam + mu) > 0 else 0.0
    return {
        "cured by the operation": s.cure_fraction,
        "not cured, but outlived by another cause": (1 - s.cure_fraction) * mu / (lam + mu),
        "this cancer eventually kills her": p_cancer_death,
        "share of any harm that buys nothing": 1.0 - p_cancer_death,
        "other-cause hazard per day": mu,
    }


def harm_paid_by_already_cured(stage: str) -> float:
    """Kept as the narrow question: harm landing on dogs the OPERATION cured."""
    return SURGERY_ALONE[stage].cure_fraction


def gate(programme: tox.Programme, stage: str, programme_kill: float,
         rng: np.random.Generator | None = None, n: int = 20000,
         anaesthetic_episodes: int | None = None) -> dict:
    """Net survival against surgery alone, at every checkpoint, for one stratum."""
    rng = rng or np.random.default_rng(314159)
    m = treatment_mortality(programme, rng, n, anaesthetic_episodes)
    rows = []
    for t in CHECKPOINTS:
        soc = float(SURGERY_ALONE[stage].cancer_survival(t)) * float(other_cause_survival(stage, t))
        treated = float(cancer_survival_under(programme_kill, stage, t)) * float(
            other_cause_survival(stage, t)) * (1.0 - m)
        rows.append({"day": t, "surgery alone": soc, "programme": float(np.median(treated)),
                     "net": float(np.median(treated)) - soc,
                     "share of the space ahead": float(np.mean(treated >= soc))})
    worst = min(rows, key=lambda r: r["net"])
    return {
        "stage": stage,
        "programme": programme.key,
        "cure fraction after surgery alone": SURGERY_ALONE[stage].cure_fraction,
        "share of the harm paid by dogs already cured": harm_paid_by_already_cured(stage),
        "share of the harm that buys nothing":
            harm_paid_by_dogs_who_never_needed_it(stage)["share of any harm that buys nothing"],
        "treatment mortality (median)": float(np.median(m)),
        "share of uncured dogs the programme cures": programme_kill,
        "by day": tuple(rows),
        "worst checkpoint": worst["day"],
        "worst net": worst["net"],
        # A programme that costs nothing and buys nothing sits exactly level with standard care,
        # which is not a failure of the gate; a programme that is BEHIND at any checkpoint is.
        "passes at every checkpoint": all(r["net"] >= -1e-12 for r in rows),
    }


def kill_needed_to_break_even(programme: tox.Programme, stage: str, day: int = 365,
                              rng: np.random.Generator | None = None, n: int = 4000,
                              anaesthetic_episodes: int | None = None) -> float:
    """The share of uncured dogs a programme must cure merely to pay for its own harm.

    This is the quantity that makes the stratum difference concrete. It rises as the cure fraction
    rises, because a treatment that cannot tell a cured dog from an uncured one spends its harm on
    both and can only earn it back from one.
    """
    rng = rng or np.random.default_rng(2718)
    m = float(np.median(treatment_mortality(programme, rng, n, anaesthetic_episodes, stage)))
    s = SURGERY_ALONE[stage]
    soc = float(s.cancer_survival(day))
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if float(cancer_survival_under(mid, stage, day)) * (1.0 - m) < soc:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def by_stage(programme: tox.Programme, programme_kill: float,
             anaesthetic_episodes: int | None = None) -> dict:
    rng = np.random.default_rng(161803)
    return {s: gate(programme, s, programme_kill, rng, 8000, anaesthetic_episodes)
            for s in mi.STAGES}


def table() -> str:
    out = ["| stratum | cancer death in the first year | cured by the operation | not cured, but "
           "another cause reaches her first | this cancer eventually kills her | so this share of "
           "any harm buys nothing |", "|---|---|---|---|---|---|"]
    for s in mi.STAGES:
        b = harm_paid_by_dogs_who_never_needed_it(s)
        d = LEDGER.get(f"nh.cancer_death_1y.{_tag(s)}", "record").central()
        out.append(f"| {s} | {d:.0%} | {b['cured by the operation']:.0%} | "
                   f"{b['not cured, but outlived by another cause']:.0%} | "
                   f"{b['this cancer eventually kills her']:.0%} | "
                   f"{b['share of any harm that buys nothing']:.0%} |")
    return "\n".join(out)


_UNUSED = cat


# --------------------------------------------------------------------------------------------
# THE HAZARD-SHAPE TEST, from the bone line. A treated arm whose hazard of relapse FALLS as dogs
# survive longer, against a comparator whose hazard does not, is the signature of a MIXTURE: some
# dogs are actually cured and the rest relapse on their own schedule, so the survivors are
# increasingly the cured ones. That line found 0.67-0.88 treated against 1.02-1.14 untreated and
# read it as the first evidence that the cure was MADE BY THE TREATMENT.
#
# WHY IT IS WORTH RUNNING HERE EVEN THOUGH THIS LINE'S VERDICT IS THAT NOTHING HOLDS. The two
# claims are not in tension -- this model already credits a large cure fraction to the OPERATION
# (79.9% at stage 0) and says only that the DRUG catalogue's sustained kill cannot hold a tumour
# steady -- but a bend in a treated arm would still be evidence that something in that trial cured
# dogs the operation alone did not, and a model in which the drugs do nothing would then be reading
# the trial wrongly. A flat or rising hazard is positive support for the verdict rather than
# support by absence, which is why it is computed and reported either way.

#: The one arm on this line with enough published points to fit a shape at all: the adjuvant trial,
#: 36 dogs, survivors past one, two and three years. Two points fit an exponential and say nothing
#: about shape, which is why the per-stratum comparators below cannot be tested this way.
TREATED_ARM_SURVIVORS = ((1.0, 22, 36), (2.0, 13, 36), (3.0, 4, 36))


def hazard_shape(points=TREATED_ARM_SURVIVORS, draws: int = 4000, seed: int = 19) -> dict:
    """Fit a Weibull shape to an arm's survivors. Shape below 1 = a falling hazard = a mixture."""
    rng = np.random.default_rng(seed)
    t = np.array([p[0] for p in points], dtype=float)
    k_obs = _weibull_shape(np.array([p[1] / p[2] for p in points]), t)
    # 36 dogs is a small arm, so the shape is reported with a bootstrap over the binomial counts
    # rather than as a point. Each draw re-samples each time point's survivor count.
    shapes = []
    for _ in range(draws):
        s = np.array([rng.binomial(p[2], p[1] / p[2]) / p[2] for p in points], dtype=float)
        if np.all((s > 0.0) & (s < 1.0)):
            shapes.append(_weibull_shape(s, t))
    shapes = np.array(shapes)
    lo, hi = float(np.percentile(shapes, 5)), float(np.percentile(shapes, 95))
    falling = hi < 1.0
    rising = lo > 1.0
    decisive = falling or rising
    return {
        "arm": "the adjuvant trial, 36 dogs",
        "survivors": points,
        "Weibull shape": float(k_obs),
        "shape, 5th to 95th": (lo, hi),
        "hazard falls (shape below 1 across the interval)": falling,
        "the test is decisive": decisive,
        "reading": (
            f"FALLING hazard (shape {k_obs:.2f}, 5th-95th {lo:.2f}-{hi:.2f}): the survivors are "
            f"increasingly the cured ones, i.e. a cured fraction made by the treatment."
            if falling else
            f"RISING hazard and the interval excludes 1 (shape {k_obs:.2f}, {lo:.2f}-{hi:.2f}): "
            f"the survivors are increasingly at risk, and no cured fraction is emerging."
            if rising else
            f"INCONCLUSIVE, and this must not be reported as support either way. The point "
            f"estimate is {k_obs:.2f}, a rising hazard, but the 5th-to-95th interval "
            f"{lo:.2f}-{hi:.2f} CROSSES 1, so 36 dogs at three time points cannot distinguish a "
            f"rising hazard from a mildly falling one -- the lower bound {lo:.2f} sits inside the "
            f"0.67-0.88 band a sibling line read as a treatment-made cure. So this arm does not "
            f"show that signature AND does not exclude it. Claiming it as positive support for "
            f"this line's verdict would be grading an absence of power as evidence."),
        "what it cannot say": (
            "The comparator cannot be tested the same way: every surgery-alone stratum here is "
            "fitted from TWO published points, which fixes an exponential and carries no shape "
            "information at all. So this is the treated arm's shape against a theoretical flat "
            "hazard, not against a measured one. A rising shape in an OVERALL-survival arm can "
            "also reflect competing risks, the median dog being 11 at surgery -- which pushes the "
            "same way and is a second reason not to read a rising hazard as proof of anything "
            "beyond the absence of a bend."),
    }


def _weibull_shape(survival: np.ndarray, t: np.ndarray) -> float:
    """Slope of ln(-ln S) against ln t. Above 1 is a rising hazard, below 1 a falling one."""
    y = np.log(-np.log(survival))
    x = np.log(t)
    return float(np.polyfit(x, y, 1)[0])
