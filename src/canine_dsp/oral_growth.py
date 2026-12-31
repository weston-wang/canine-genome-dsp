"""The growth bar for the Oral line: how fast a residual population of this tumour regrows.

WHY THIS MODULE EXISTS
----------------------
Every margin in a closure model is a kill rate minus a growth rate, so the growth bar decides every
verdict. On another line of this project a bare uncited literal was gating every margin, and that is
the single defect this project has paid most for. So the bar here is COMPUTED from published cohorts
of this disease, never stored, and the function that computes it is the only place a growth rate
comes from.

HOW THE BAR IS DERIVED
----------------------
A residual population of N0 cells grows until it is detectable at N_detect, which takes T days:

    g = ln(N_detect / N0) / T

T is measured: it is the disease-free or progression-free interval in a cohort whose visible disease
was cleared, so the residual was microscopic by construction. N_detect is geometry times cell
density. N0 is the one term with no measurement, and it is swept over six orders of magnitude rather
than chosen.

The bar is then checked against a CEILING from this tumour's own proliferation: a population cannot
grow faster than its cells divide, so a bar above the cell-loss-free maximum is arithmetically
impossible and the derivation is wrong, not the biology.

WHAT THIS MODULE REFUSES TO DO
------------------------------
It will not compute a bar from a cohort whose residual was a measurable lesion. A partial response
leaves an unknown and large N0, so a time-to-progression measured from a partial response gives a
smaller ln ratio over a shorter time and reads as a LOWER growth rate. Those cohorts are recorded
here as context and are excluded from the derivation with that reason stated.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import numpy as np

from . import oral_evidence as ev
from . import oral_sources as src
from .oral_evidence import Direction, Grade, Transfer
from .oral_sources import THIS_DISEASE


class Stage(str, Enum):
    """World Health Organization clinical stage, as every cohort of this disease reports it."""
    I = "stage I: tumour under 2 cm, no node, no distant"
    II = "stage II: tumour 2-4 cm, no node, no distant"
    III = "stage III: tumour over 4 cm or any node involvement"
    IV = "stage IV: distant metastasis"


class GrowthError(ValueError):
    """The growth derivation is being asked for something it cannot honestly give."""


@dataclass(frozen=True)
class Anchor:
    """A measured interval from clearance to detectable relapse, in a cohort of this disease."""
    key: str
    cohort: str
    n: int
    days: float               # median interval
    stages: tuple[Stage, ...]
    residual_is_microscopic: bool
    sources: tuple[str, ...]
    note: str = ""


#: Cohorts whose visible disease was cleared, so the residual was microscopic. These derive the bar.
ANCHORS: tuple[Anchor, ...] = (
    Anchor("piras_controls",
           "stage II-III dogs given surgery alone, the control arm of the vaccine trial",
           19, 180.0, (Stage.II, Stage.III), True, ("27146852",),
           "Disease-free interval 180 d against 477 d in the vaccinated arm. The control arm is the "
           "one used here, because the question is how fast the residual grows WITHOUT a systemic "
           "agent acting on it."),
    Anchor("tuohy_curative",
           "dogs given curative-intent excision, 51 of 70 with complete histological margins",
           70, 508.0, (Stage.I, Stage.II, Stage.III), True, ("25406707",),
           "Progression-free interval 508 d, survival 723 d. A mixed-stage cohort, so it enters the "
           "pooled bar and not a stage-specific one."),
    Anchor("tellado_complete_responders",
           "dogs whose local treatment achieved a confirmed complete response",
           14, 380.0, (Stage.I, Stage.II, Stage.III, Stage.IV), True, ("32187017",),
           "Median disease-free survival 12.5 months (range 3-30) among the 14 of 67 dogs reaching a "
           "complete response; 4 of the 14 had bone involvement, and 6 of the 14 died of unrelated "
           "causes, which is competing mortality in a cohort of mean age 11.7 years rather than "
           "disease control."),
    Anchor("freeman_local_recurrence",
           "dogs with incompletely resected disease given hypofractionated radiotherapy, among the "
           "15% who recurred locally",
           39, 139.0, (Stage.I, Stage.II), True, ("12564733",),
           "Median time to local recurrence 139 d among recurrers only. Conditioning on recurrence "
           "selects the fastest, so this anchor is a FLOOR on T and therefore a CEILING on g. It is "
           "kept for exactly that reason: it bounds the bar from above."),
    Anchor("baja_progression_free",
           "dogs given 36 Gy in six weekly fractions, gross and subclinical disease together",
           101, 171.0, (Stage.I, Stage.II, Stage.III, Stage.IV), True, ("35338766",),
           "Progression-free survival 171 d. 33 of the 101 were irradiated for subclinical disease "
           "and 68 for gross disease, so the cohort is mixed and enters the pooled bar only."),
)

#: Cohorts recorded and NOT used, with the reason. Kept visible so the exclusion is a stated
#: judgement rather than a silent omission.
EXCLUDED: tuple[tuple[str, str], ...] = (
    ("time to progression by stage after a partial response (11, 7, 4 and 4 months for stages I to "
     "IV, 67 dogs)",
     "Measured from a confirmed response that was a PARTIAL response in 33 of 47 responders, so the "
     "residual was a measurable lesion of unknown size. A large unknown N0 over a short T reads as a "
     "LOW growth rate, which would flatter every margin in the model. Used instead as the source of "
     "the stage RATIO, where the bias is common to both stages and cancels."),
    ("median survival by stage (16.5, 9, 7.5 and 4.5 months for stages I to IV)",
     "Overall survival, not disease-free interval. Using a survival figure where a disease-free one "
     "is meant is a mistake this project has already made on another line, and it removes a growth "
     "bar's claimed conservatism."),
    ("the randomised macrophage-activator trial's by-stage disease-free medians",
     "Read in a review table rather than in the original. The original states no difference in "
     "disease-free survival with all stages combined, so the medians cannot carry a growth bar."),
)


# --------------------------------------------------------------------------------------------
# the three terms
# --------------------------------------------------------------------------------------------
DETECTABLE_DIAMETER_CM = ev.Input(
    "detectable_diameter_cm",
    "diameter at which a relapse of this tumour becomes detectable, cm",
    ev.loguniform(0.5, 2.0), Grade.DERIVED,
    sources=("35338766", "32187017"), subject=(THIS_DISEASE,),
    population="follow-up in the radiotherapy and electrochemotherapy cohorts: oral examination plus "
               "thoracic radiographs at 14, 30 and 60 days and then every three to four months",
    derivation="Not stated as a number in any cohort. Bounded by what the follow-up used: an oral "
               "mass found on examination and a pulmonary nodule found on plain radiographs are both "
               "in the 0.5 to 2 cm range, and a tumour under 2 cm is the stage I definition, so 2 cm "
               "is the upper end a 'relapse' can mean. Swept across the decade.",
    note="A LARGER detectable size raises the derived growth rate, so the lower end of this range is "
         "the conservative one for a programme and the sweep covers both.")

CELL_DENSITY_PER_CM3 = ev.Input(
    "cell_density_per_cm3",
    "cells per cubic centimetre of solid tumour",
    ev.loguniform(1e8, 1e9), Grade.TRANSFERRED,
    sources=("19176997",), subject=("cell-density",),
    population="the conventional figure and its critique across solid tumours",
    transfer=Transfer(
        from_population="solid tumours generally",
        differs=("tumour type", "the stroma and vessel fraction, which this tumour has not had "
                 "measured", "necrosis in a large lesion"),
        pushes="the conventional 1e9 per gram counts no stroma, vessels or necrosis, so it OVERSTATES "
               "the malignant cell count; the critique puts 1e8 closer for many tumours. A higher "
               "density raises N_detect and therefore the derived growth rate, so the ceiling end is "
               "the unflattering one for a programme and is kept in the sweep.",
        direction=Direction.CEILING,
        justification="Cell density per unit volume is a property of packed tissue rather than of a "
                      "tumour type, and no canine measurement for this disease exists. The quantity "
                      "transferred is a packing density, not a behaviour."),
    note="flag=1e9 the conventional figure, which the cited critique argues is too high. Drawn at or "
         "below it.")

RESIDUAL_CELLS = ev.Input(
    "residual_cells_after_clearance",
    "cells left behind when the visible disease is cleared",
    ev.loguniform(1.0, 1e6), Grade.ASSUMED,
    population="no cohort of this disease measures a residual burden",
    note="Stated prior, no basis, and therefore swept rather than chosen. One cell is the floor by "
         "definition; a million is where the lesion would be approaching detection again. This is the "
         "dominant unknown in the derivation and the module reports its share of the variance, "
         "because a bar derived from an assumed N0 must say so on its face.")


def _draw_terms(rng: np.random.Generator, n: int) -> tuple[np.ndarray, np.ndarray]:
    """N_detect and N0 draws. Both are per-draw, so the ln ratio carries their joint spread."""
    d = DETECTABLE_DIAMETER_CM.draw(rng, n)
    density = CELL_DENSITY_PER_CM3.draw(rng, n)
    volume = (np.pi / 6.0) * d ** 3
    return volume * density, RESIDUAL_CELLS.draw(rng, n)


def growth_draws(anchor: Anchor, rng: np.random.Generator, n: int = 200_000) -> np.ndarray:
    """Draws of the growth rate implied by one anchor, per day."""
    if not anchor.residual_is_microscopic:
        raise GrowthError(
            f"{anchor.key}: the residual was a measurable lesion, so this cohort cannot carry a "
            f"growth bar. See EXCLUDED for why.")
    n_detect, n0 = _draw_terms(rng, n)
    return np.log(n_detect / n0) / anchor.days


def pooled_growth_draws(rng: np.random.Generator, n: int = 200_000,
                        stage: Stage | None = None) -> np.ndarray:
    """Draws over every admissible anchor, equally weighted, optionally restricted to a stage.

    Equal weighting is deliberate and stated: the cohorts differ in size from 14 to 101 dogs, but
    they also differ in how cleanly their residual was microscopic, and weighting by size alone
    would hand the bar to the largest and most mixed cohort.
    """
    usable = [a for a in ANCHORS if stage is None or stage in a.stages]
    if not usable:
        raise GrowthError(f"no anchor covers {stage}")
    per = max(1, n // len(usable))
    return np.concatenate([growth_draws(a, rng, per) for a in usable])


# --------------------------------------------------------------------------------------------
# the ceiling: a population cannot grow faster than its cells divide
# --------------------------------------------------------------------------------------------
LABELLING_INDEX = ev.Input(
    "brdu_labelling_index",
    "share of cells in S phase of this tumour, by bromodeoxyuridine labelling",
    ev.beta_from_count(3, 40), Grade.MEASURED,
    sources=("9921754",), subject=(THIS_DISEASE, "proliferation"),
    population="ONE tumour of this disease in a 23-dog study of canine oral masses, labelling index "
               "7.5%; entered as 3 of 40 so the posterior carries the uncertainty a single tumour "
               "deserves rather than reading as a cohort figure",
    note="A single tumour. The posterior is deliberately wide: 3 of 40 has median near 7.9% and a "
         "95% interval of roughly 2% to 19%, which spans the Ki-67 threshold reported as prognostic "
         "in a 79-tumour series.")

S_PHASE_HOURS = ev.Input(
    "s_phase_duration_hours",
    "duration of S phase, hours",
    ev.uniform(8.0, 12.0), Grade.CLASS_ASSUMPTION,
    sources=("38891124",), subject=("proliferation",),
    population="not measured in this disease; the class range for mammalian tumour cells",
    note="A class assumption, labelled as one. It is used only in the CEILING, where its effect is to "
         "set how fast division could possibly be, and the ceiling is a check on the derivation "
         "rather than an input to any margin.")


def proliferation_ceiling(rng: np.random.Generator, n: int = 200_000) -> np.ndarray:
    """Draws of the fastest a population of these cells could grow with NO cell loss, per day.

    Potential doubling time is the S-phase duration divided by the labelling index, so the
    cell-loss-free growth rate is ln(2) divided by that. Every real tumour loses cells, so this is
    an upper bound and nothing else.
    """
    li = LABELLING_INDEX.draw(rng, n)
    ts = S_PHASE_HOURS.draw(rng, n) / 24.0
    t_pot = ts / li                      # lambda, the non-uniform-distribution correction, taken as 1
    return np.log(2.0) / t_pot


#: The population doubling time of cell lines of this disease in culture is 22.2 h, which is a growth
#: rate of 0.7493 per day. In culture nothing limits supply and nothing kills cells, so no tumour
#: in a dog can exceed it. It is an absolute bound on the derivation, never a bar.
IN_VITRO_GROWTH_BOUND = ev.Input(
    "in_vitro_growth_bound_per_day",
    "fastest growth rate observed for this disease in culture, per day",
    ev.point(0.749348), Grade.TRANSFERRED,
    sources=("38891124",), subject=(THIS_DISEASE, "proliferation"),
    population="established cell lines of this disease, population doubling time 22.2 h in culture",
    transfer=Transfer(
        from_population="cell lines of this disease in culture",
        differs=("no supply limit in culture", "no immune or stromal contribution",
                 "no cell loss to necrosis or shedding", "lines selected for growing in plastic"),
        pushes="every difference raises the culture rate above anything achievable in a dog, so the "
               "cultured rate bounds the in-vivo rate from ABOVE and cannot bound it from below.",
        direction=Direction.CEILING,
        justification="A doubling time in culture is the division rate of these very cells with every "
                      "brake removed. That makes it a valid arithmetic bound on a population growth "
                      "rate even though it is not an estimate of one."),
    note="flag=0.749348 the cultured rate. Used only as a bound on the derivation.")


def bar(n: int = 200_000, seed: int = 11) -> dict:
    """The growth bar, computed. This is the ONLY source of a growth rate on this line.

    Pooled over every admissible anchor. There is deliberately NO per-stage version here: see
    `bar_for_stage`, and the note it carries about why subsetting the anchors by stage would read as
    evidence of a stage ordering when it is really an artefact of which cohorts report which stage.
    """
    rng = np.random.default_rng(seed)
    g = pooled_growth_draws(rng, n)
    median = float(np.median(g))
    q05, q95 = (float(x) for x in np.quantile(g, (0.05, 0.95)))

    # The ceiling is evaluated AT THE MEASURED labelling index, not draw-paired against the bar.
    # Pairing an independent low-labelling draw with an independent fast-growth draw compares two
    # different tumours, so its overlap is an artefact of the pairing and is reported as such.
    li = LABELLING_INDEX.central
    ts_days = S_PHASE_HOURS.central / 24.0
    ceiling_at_measured_li = float(np.log(2.0) / (ts_days / li))
    paired = proliferation_ceiling(np.random.default_rng(seed + 1), g.size)
    return {
        "anchors": tuple(a.key for a in ANCHORS),
        "median_per_day": median,
        "interval_5_95": (q05, q95),
        "doubling_time_days_at_median": float(np.log(2.0) / median),
        "ceiling_at_measured_labelling_index": ceiling_at_measured_li,
        "upper_end_against_that_ceiling": q95 / ceiling_at_measured_li,
        "ceiling_check": ("passes: the whole 5-95 range is below what these cells could do with no "
                          "cell loss" if q95 < ceiling_at_measured_li else
                          "FAILS: the derivation implies growth faster than these cells can divide"),
        "labelling_index_that_would_make_the_upper_end_impossible": float(q95 * ts_days / np.log(2.0)),
        "paired_draw_overlap": float(np.mean(g > paired)),
        "paired_draw_overlap_note":
            "Share of draws where an independently drawn growth rate exceeds an independently drawn "
            "ceiling. It is NOT a failure rate: the two draws describe different tumours, and the "
            "labelling index comes from a single tumour entered with a deliberately wide posterior, "
            "whose low tail pairs with fast-growth draws from unrelated cohorts.",
        "in_vitro_bound_per_day": IN_VITRO_GROWTH_BOUND.central,
        "share_above_the_in_vitro_bound": float(np.mean(g > IN_VITRO_GROWTH_BOUND.central)),
    }


def bar_for_stage(stage: Stage, n: int = 200_000, seed: int = 11) -> dict:
    """The pooled bar scaled by the measured stage ratio.

    WHY NOT SUBSET THE ANCHORS BY STAGE: doing that gives stage III a LOWER bar than stage I, which
    contradicts every clinical measurement in this disease. The reason is that the anchor reporting
    the shortest interval (local recurrence among recurrers) covers stages I and II only, so the
    stage ordering it produces is an artefact of which cohorts report which stage, not a finding.
    Scaling the pooled bar by a ratio measured WITHIN one stage-stratified cohort avoids that,
    because the ratio's biases are common to both stages and cancel.
    """
    ratios = stage_ratio()["growth_ratio_against_stage_I"]
    # the anchor cohorts are predominantly stages I to III; the reference is their mean ratio
    reference = float(np.mean([ratios["I"], ratios["II"], ratios["III"]]))
    scale = ratios[stage.name] / reference
    rng = np.random.default_rng(seed)
    g = pooled_growth_draws(rng, n) * scale
    ceiling = float(np.log(2.0) / (S_PHASE_HOURS.central / 24.0 / LABELLING_INDEX.central))
    truncated = float(np.mean(g > ceiling))
    g = np.minimum(g, ceiling)
    q05, q95 = (float(x) for x in np.quantile(g, (0.05, 0.95)))
    median = float(np.median(g))
    return {
        "stage": stage.value,
        "scale_against_the_pooled_bar": scale,
        "median_per_day": median,
        "interval_5_95": (q05, q95),
        "doubling_time_days_at_median": float(np.log(2.0) / median),
        "ceiling_per_day": ceiling,
        "share_truncated_at_the_ceiling": truncated,
        "derivation": "pooled bar times the stage's time-to-progression ratio, referenced to the "
                      "mean ratio of stages I to III, which is the stage mix of the anchor cohorts, "
                      "then truncated at the cell-loss-free maximum because a population cannot grow "
                      "faster than its cells divide",
        "why_the_ceiling_is_conservative_here":
            "The ceiling is computed at the labelling index measured in ONE tumour of this disease "
            "and is held fixed across stages. A faster tumour almost certainly has a higher labelling "
            "index (mitotic index above 6 per 10 fields and Ki-67 above 19.5 are both prognostic in "
            "this disease), so a stage-aware ceiling would be HIGHER for late stage and would "
            "truncate less. Holding it fixed therefore caps the late-stage bar rather than inflating "
            "it, which is the direction that makes a programme look better, so the share truncated is "
            "reported on the face of the result.",
    }


def dominant_unknown(n: int = 60_000, seed: int = 12) -> dict:
    """Which term carries the spread of the bar, by freezing each at its median in turn.

    Reported because a bar derived partly from an assumed residual must say so on its face, and
    because the project's standing rule is to name the unknown that dominates.
    """
    rng = np.random.default_rng(seed)
    base = pooled_growth_draws(rng, n)
    base_sd = float(np.std(np.log(base)))
    out: dict[str, float] = {}
    for name, frozen in (("residual_cells_after_clearance", RESIDUAL_CELLS),
                         ("detectable_diameter_cm", DETECTABLE_DIAMETER_CM),
                         ("cell_density_per_cm3", CELL_DENSITY_PER_CM3)):
        held = frozen.dist
        try:
            object.__setattr__(frozen, "dist", ev.point(frozen.central))
            d = pooled_growth_draws(np.random.default_rng(seed), n)
            out[name] = 1.0 - float(np.std(np.log(d))) / base_sd
        finally:
            object.__setattr__(frozen, "dist", held)
    ranked = sorted(out.items(), key=lambda kv: -kv[1])
    return {"variance_share_removed_by_freezing": dict(ranked), "dominant": ranked[0][0],
            "note": "Shares are of the spread in log growth rate and do not sum to one, because the "
                    "terms enter as a ratio inside a logarithm."}


def stage_ratio() -> dict:
    """How much faster late-stage disease progresses, from the one stage-stratified cohort.

    Taken as a RATIO rather than as a rate, because the cohort's residual was a partial response for
    most of its dogs: that bias is common to both stages and cancels in the ratio, while it would
    flatter an absolute rate.
    """
    months = {Stage.I: 11.0, Stage.II: 7.0, Stage.III: 4.0, Stage.IV: 4.0}
    return {
        "time_to_progression_months": {s.name: v for s, v in months.items()},
        "growth_ratio_against_stage_I": {s.name: months[Stage.I] / v for s, v in months.items()},
        "source": src.cite("32187017").short,
        "n": 67,
        "why_a_ratio": "The absolute rate from this cohort is excluded; see EXCLUDED.",
    }


def summary() -> dict:
    out: dict = {"pooled": bar()}
    for s in Stage:
        out[s.name] = bar_for_stage(s)
    out["dominant_unknown"] = dominant_unknown()
    out["stage_ratio"] = stage_ratio()
    out["excluded_cohorts"] = EXCLUDED
    return out
