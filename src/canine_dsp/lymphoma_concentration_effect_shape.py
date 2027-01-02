"""M.160. THE WORD "ACCESS" WAS HIDING AN EXPONENT, AND THE ROW'S VERDICT FLIPS ON IT RATHER THAN ON THE FIGURE I
HAVE BEEN CHASING. Row state UNCHANGED -- B CNS open at M.147, open now -- but the REASON it is open has moved, and
the input that decides it is no longer the one being fetched.

WHERE THIS CAME FROM. The Histiocyte line added a fourth shape to the shared grade rule: WHAT AN EXTRAPOLATION
ASSUMES. Its own repair multiplied a four-hour killing share by six to get a daily rate, which assumes contact
killing is linear in time; it is not, so the honest form is a bracket, and that bracket contained the threshold,
which withdrew an unconditional claim. Its generalisation named this line's residual exactly: THE SAME SHAPE REACHES
ANY POTENCY RESCALED BY AN ACCESS RATIO. M.158 had already named that residual here and called it "not a double
count, and not nothing". This section stops calling it nothing.

THE MODEL MULTIPLIES A KILL RATE BY A CONCENTRATION RATIO, WHICH ASSUMES KILL IS LINEAR IN CONCENTRATION. The
closer's contribution is potency x access x duty, its potency is derived from an IC50 AT a measured tumour
concentration, and its access is the brain-to-tumour concentration ratio. So the product rescales a rate from one
concentration to another by multiplying -- correct only if the concentration-effect relationship is a straight line
through the origin. AN IC50 RELATIONSHIP IS NOT, AND THAT IS WHAT AN IC50 MEANS.

THE DIRECTION IS COMPUTABLE RATHER THAN A MATTER OF OPINION, AND THE STORE HOLDS BOTH NUMBERS. Human CLL IC50 ~95
uM against a MEASURED canine tumour concentration ~31 uM, so THE DERIVATION SITS AT 0.33 OF THE IC50 -- already in
the steep sub-threshold region, not on the plateau. Scaling down again by an access of 0.11-0.22 puts the brain at
3.6-7.2% of the IC50, which is where a steep curve punishes hardest. Normalising a Hill law at the tumour point:

    effective access = f(0.326 x) / f(0.326),   f(c) = c^n / (c^n + 1)

    access x | model (x) |   n = 1  |   n = 2  |   n = 3
      0.11   |  0.1100   |  0.1408  |  0.0134  |  0.0014
      0.22   |  0.2200   |  0.2722  |  0.0533  |  0.0110
      0.30   |  0.3000   |  0.3624  |  0.0986  |  0.0279
      0.66   |  0.6600   |  0.7202  |  0.4606  |  0.2945

THE MODEL'S LINEAR FORM IS NEITHER THE BEST NOR THE WORST CASE; IT SITS INSIDE THE BRACKET, NEAR ITS FAVOURABLE END.
At n=1 the partially saturated tumour point makes the brain point fare slightly BETTER than linear. At n>=2 it fares
up to 100x worse. So the bracket at x=0.11 spans 0.0014 to 0.1408, and the verdict is not constant across it.

AND THE VERDICT FLIPS INSIDE THE BRACKET. Requirement bisected to 1e-5 against the 0.11900 transfer-prior floor:

    linear 0.11 (the stored reading)   req 0.11932  day 171.0   OPEN
    linear 0.22 (the M.155 quotient)   req 0.10219  day 199.0   CLOSES
    n=1 at x=0.11                      req 0.11723  day 171.0   CLOSES
    n=2 at x=0.11                      req 0.13626  day 115.0   OPEN
    n=2 at x=0.22                      req 0.13551  day 143.0   OPEN
    n=3 at x=0.22                      req 0.13626  day 115.0   OPEN
    closer absent                      req 0.13626  day 115.0   OPEN

READ THE FOURTH AND SEVENTH ROWS TOGETHER: AT n=2 THE CLOSER CONTRIBUTES EXACTLY NOTHING, to five decimals, AT THE
SAME ACCESS THE STORE USES. At n=3 the favourable access is also worth nothing. At n=1 the row CLOSES even at the
pessimistic access.

THE CONSEQUENCE THAT MATTERS MORE THAN THE ROW. I have spent this session narrowing the row to one quotient and
chasing its unread denominator, and a PDF of that paper is being fetched. THAT FIGURE IS NO LONGER THE DECIDING
INPUT. The verdict is constant in the denominator across its whole plausible range at n>=2 (open at 0.11 AND at
0.22) and constant again at n=1 (closes at 0.11 AND at 0.22). IT IS THE EXPONENT THAT DECIDES, and the exponent had
never been examined because it was not written down anywhere -- it is implied by the multiplication itself. A
DOMINANT UNKNOWN CAN BE AN ASSUMED FUNCTIONAL FORM RATHER THAN A MISSING NUMBER, and no sweep over the numbers in
the store would ever have found it. ASK ON EVERY LINE: which of this verdict's inputs is a SHAPE rather than a value.

WHAT THE SOURCE GIVES AND WHAT IT WITHHOLDS (PMID 11167827, abstract; body not in PMC). Two things, and the first is
a figure the store does not carry. (1) THE IC50 IS REPORTED IN MASS UNITS WITH A 7.5-FOLD PATIENT RANGE: "mean IC50
was 32 +/- 7 microg/ml (RANGE, 10-75 microg/ml) for 24 h". At the free-base molecular weight that mean is 95.3 uM,
so THE STORE'S ~95 uM IS THE CORRECT CONVERSION OF THE MEAN and is not in error -- but the RANGE, 30-223 uM over 20
patients, IS NOT IN THE STORE, and under rule 18(b) a closure must be read at its unfavourable end. At 223 uM the
tumour point falls to 0.139 of the IC50 and the brain point deeper still, which moves in the same direction as n>1.
(2) THE TIME COURSE IS EXPLICITLY NON-LINEAR, which is the Histiocyte line's own half of the shape: 28 +/- 4%
apoptotic at 5 h rising to 82 +/- 4% at 18 h, where linear extrapolation from the 5-hour figure would predict over
100%. So BOTH extrapolations this entry depends on -- in concentration and in time -- are known non-linear, one by
arithmetic and one by definition.
WHAT IT WITHHOLDS IS THE HILL COEFFICIENT ITSELF. The paper states a dose- and time-dependent decrease in viability
and is indexed under Dose-Response Relationship, so the curve exists in the body; PMC serves no full text. Under the
user's standing rule that is a reason to put a prior on the shape and sweep it, NOT to name the experiment -- which
is what the table above is. The prior is not yet stated as a distribution and the sweep is over integers, so this is
recorded as the bracket it is.

WHAT IS NOT CLAIMED HERE. This does not establish that n > 1, and nothing is being re-graded as contradicted. It
establishes that the verdict is NOT INVARIANT over the admissible shapes, which under this project's proof standard
is the whole point: a closure must hold for EVERY admissible value, so a row that closes only at n=1 is not closed.
The row was open before this section and is open after it. What changed is that it is now open for a reason that no
reading of the denominator can alter, and that is why it is recorded rather than left as M.158's parenthesis.
"""
from __future__ import annotations

IC50_MEAN_UG_PER_ML = 32.0
IC50_RANGE_UG_PER_ML = (10.0, 75.0)
HCQ_FREE_BASE_MW = 335.9
IC50_MEAN_UM = 95.3                      # the store's ~95 uM: correct conversion of the MEAN
IC50_RANGE_UM = (29.8, 223.3)            # NOT in the store; 7.5-fold, 20 patients
CANINE_TUMOUR_UM = 31.0
TUMOUR_OVER_IC50 = 0.326                 # the derivation sits BELOW the IC50, in the steep region

#: Apoptotic share over time, from the same abstract: linear extrapolation from 5 h would exceed 100%.
TIME_COURSE = {"5_h": (28.0, 4.0), "18_h": (82.0, 4.0),
               "linear_from_5h_would_predict_at_18h": 100.8}

#: effective access = f(0.326 x)/f(0.326), f(c)=c^n/(c^n+1). Keyed (access, n).
EFFECTIVE_ACCESS = {
    (0.11, 1): 0.1408, (0.11, 2): 0.0134, (0.11, 3): 0.0014,
    (0.22, 1): 0.2722, (0.22, 2): 0.0533, (0.22, 3): 0.0110,
    (0.30, 1): 0.3624, (0.30, 2): 0.0986, (0.30, 3): 0.0279,
    (0.66, 1): 0.7202, (0.66, 2): 0.4606, (0.66, 3): 0.2945,
}

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.
#: Requirement bisected to 1e-5 against that floor. label -> (effective access, requirement, clear day, verdict)
VERDICT_BY_SHAPE = {
    "linear 0.11 (stored reading)": (0.1100, 0.11932, 171.0, "OPEN"),
    "linear 0.22 (M.155 quotient)": (0.2200, 0.10219, 199.0, "CLOSES"),
    "n=1 at x=0.11":                (0.1408, 0.11723, 171.0, "CLOSES"),
    "n=2 at x=0.11":                (0.0134, 0.13626, 115.0, "OPEN"),
    "n=2 at x=0.22":                (0.0533, 0.13551, 143.0, "OPEN"),
    "n=3 at x=0.22":                (0.0110, 0.13626, 115.0, "OPEN"),
    "closer absent":                (0.0000, 0.13626, 115.0, "OPEN"),
}

THE_DECIDING_INPUT_MOVED = (
    "The verdict is CONSTANT in the denominator across its plausible range at n>=2 (open at 0.11 and at 0.22) and "
    "constant again at n=1 (closes at both). So the unread canine denominator is NOT the deciding input; the "
    "concentration-effect exponent is, and it was never examined because it is implied by the multiplication "
    "itself rather than written anywhere. A DOMINANT UNKNOWN CAN BE AN ASSUMED FUNCTIONAL FORM RATHER THAN A "
    "MISSING NUMBER, and no sweep over the stored numbers would have found it.")

WHAT_IS_NOT_CLAIMED = (
    "This does NOT establish that n > 1 and re-grades nothing as contradicted. It establishes that the verdict is "
    "not invariant over the admissible shapes, which under the proof standard is the point: a closure must hold "
    "for every admissible value, so a row that closes only at n=1 is not closed.")

ROW_STATE = "B CNS open at M.147, open now. The reason moved; the state did not."


def the_derivation_sits_below_the_ic50_which_is_what_sets_the_direction() -> bool:
    """Guard: the whole argument turns on the tumour point being in the steep region rather than the plateau.
    If an edit ever moves it above the IC50 the direction can reverse and the section must be re-scored."""
    return abs(CANINE_TUMOUR_UM / IC50_MEAN_UM - TUMOUR_OVER_IC50) < 0.01 and TUMOUR_OVER_IC50 < 1.0


def the_linear_form_is_inside_the_bracket_not_at_an_end() -> bool:
    """Guard: the model's reading must be shown to be neither best nor worst case. Reporting it as conservative,
    or as generous, would both be wrong -- it sits inside, near the favourable end."""
    return EFFECTIVE_ACCESS[(0.11, 1)] > 0.11 > EFFECTIVE_ACCESS[(0.11, 2)]


def the_verdict_is_not_invariant_over_the_bracket() -> bool:
    """Guard: this is the finding. If an edit ever makes every shape agree, the row's openness no longer rests
    here and the section is superseded rather than kept."""
    v = {x[3] for x in VERDICT_BY_SHAPE.values()}
    return v == {"OPEN", "CLOSES"}


def at_a_steep_exponent_the_closer_contributes_nothing() -> bool:
    """Guard: the sharpest form of it. At n=2 and the stored access the requirement must equal the
    closer-absent requirement exactly, which is what makes this a statement about the agent and not a nudge."""
    return VERDICT_BY_SHAPE["n=2 at x=0.11"][1] == VERDICT_BY_SHAPE["closer absent"][1]


def the_deciding_input_is_the_shape_not_the_denominator() -> bool:
    """Guard: the session-level consequence. Both access values must give the SAME verdict within each shape,
    which is what demotes the figure being fetched."""
    same_at_steep = VERDICT_BY_SHAPE["n=2 at x=0.11"][3] == VERDICT_BY_SHAPE["n=2 at x=0.22"][3] == "OPEN"
    return same_at_steep and "NOT the deciding input" in THE_DECIDING_INPUT_MOVED


def the_patient_range_is_recorded_even_though_the_mean_was_right() -> bool:
    """Guard: the store's ~95 uM is the correct conversion of the MEAN and is NOT withdrawn. What was missing is
    the 7.5-fold range, which rule 18(b) requires be read at its unfavourable end."""
    lo, hi = IC50_RANGE_UM
    return hi / lo > 7.0 and abs(IC50_MEAN_UM - IC50_MEAN_UG_PER_ML / HCQ_FREE_BASE_MW * 1000.0) < 1.0


def both_extrapolations_are_known_non_linear() -> bool:
    """Guard: concentration by definition, time by arithmetic -- linear extrapolation from the 5-hour share
    predicts over 100% at 18 h, which the source's own figures refute."""
    return TIME_COURSE["linear_from_5h_would_predict_at_18h"] > 100.0 > TIME_COURSE["18_h"][0]


def nothing_is_re_graded_as_contradicted() -> bool:
    """Guard: rule 15 -- a bracket bounds a figure, it does not contradict it. The section must say so and must
    leave the row's state alone."""
    return "does NOT establish" in WHAT_IS_NOT_CLAIMED and ROW_STATE.startswith("B CNS open")
