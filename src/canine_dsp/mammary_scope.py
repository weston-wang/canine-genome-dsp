"""WHICH DISEASE THIS LINE IS ABOUT, decided on the face of the record.

"Mammary tumour" is at least three different things in a dog, and they do not behave alike:

  * a BENIGN growth, which surgery ends;
  * a MALIGNANT carcinoma, which surgery cures in some dogs and not in others, depending mostly on
    whether tumour cells had already entered vessels or a node when it came out;
  * the INFLAMMATORY form, which arrives already spread, is not operable, and kills in weeks.

A line that lets one of these stand in for another reports a verdict about the wrong dogs. So each
presentation gets ONE mark below, and a test checks that every presentation has exactly one and
that every mark other than COVERED says what it would cost to bring that presentation in.

THE CASE UNDER ANALYSIS (CLAUDE.md rule 10). A female dog, spayed years before the tumour was
found, otherwise healthy, about ten to eleven years old, with a NON-INFLAMMATORY mammary
carcinoma that can be removed by surgery and has not reached a distant organ at diagnosis. The
verdict is reported separately for each of the five histological stages of that case, because a
programme that helps one stage harms another: the standard of care is surgery alone, and in the
low stages surgery has already cured most dogs, so any added treatment's harm is paid by dogs who
needed nothing.

THE TEN-YEAR STANDARD, read for this disease. The standing criterion is "looking for 10+ years of
durability". The median dog here is eleven years old at surgery and the stage-0 dogs, almost none
of whom die of the tumour, have a median survival of 3.4 years from all causes. So ten years of
being alive is not a thing this patient can do whatever the tumour does. The criterion is therefore
graded on the TUMOUR: the clone is cleared and does not come back within ten years of follow-up
time, whether or not the dog lives that long. All-cause survival is carried beside it and never
substituted for it. This reading makes the standard HARDER to claim, not easier: a dog dying of
old age at thirteen with dormant cells in her marrow has not met it.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_dsp import mammary_inputs  # noqa: F401  (loads the ledger)
from canine_dsp.mammary_evidence import (
    BENIGN, INFLAMMATORY, LEDGER, METASTATIC, THIS_DISEASE, UnknownName, source,
)

_ME = "mammary_scope"

COVERED = "COVERED"
PRECURSOR = "PRECURSOR STATE"
ESCAPE_ROUTE = "COVERED AS AN ESCAPE ROUTE"
OUTSIDE_THE_CASE = "OUTSIDE THE CASE"
OUT_OF_SCOPE = "OUT OF SCOPE"
OUTSIDE_PATIENT_MODEL = "OUTSIDE THE PATIENT MODEL"
MARKS = (COVERED, PRECURSOR, ESCAPE_ROUTE, OUTSIDE_THE_CASE, OUT_OF_SCOPE, OUTSIDE_PATIENT_MODEL)

WHAT_EACH_MARK_MEANS = {
    COVERED: "the programme is built for this presentation and the verdict is reported for it "
             "as its own stratum",
    PRECURSOR: "not the disease, but the tissue state the disease arises from; it enters the "
               "model only as the source of a NEW primary tumour",
    ESCAPE_ROUTE: "not a way a dog enters the programme, but a way the disease comes back inside "
                  "it; the programme has to close it",
    OUTSIDE_THE_CASE: "the same disease further along; it is the state the programme exists to "
                      "prevent, and a dog already there is not the patient this line treats",
    OUT_OF_SCOPE: "a different disease, or a different starting state of this one, that needs "
                  "its own line; nothing this line reports is a statement about it",
    OUTSIDE_PATIENT_MODEL: "excluded by the standing assumption about the patient, not by "
                           "anything about the tumour",
}


@dataclass(frozen=True)
class Presentation:
    key: str
    what: str
    mark: str
    why: str
    cost_of_bringing_it_in: str = ""      # required for every mark other than COVERED
    figures: tuple[tuple[str, str], ...] = ()   # (ledger key, stratum the figure is about)
    sources: tuple[str, ...] = ()
    stratum: str = ""                     # for COVERED rows, the stage it is reported under


PRESENTATIONS: tuple[Presentation, ...] = (
    Presentation(
        "benign tumours and hyperplasia",
        "adenomas, benign mixed tumours, fibroadenomas, duct papillomas, lobular hyperplasia",
        PRECURSOR,
        "surgery ends a benign tumour, so there is no residual clone to close. It matters here "
        "for one reason: the same glands go on to grow new tumours, and a fraction of those are "
        "malignant. In a lifetime study of 672 Beagle bitches 70.8% grew at least one mammary "
        "neoplasm, and of 1,639 carcinomas only 73 were fatal, which is why 'a mammary lump' "
        "cannot be scored as one disease.",
        cost_of_bringing_it_in="none to the escape ledger; it would add a stratum whose "
            "standard of care is already curative, so every added treatment would fail the "
            "net-survival gate on harm alone",
        sources=("benjamin1999", "kristiansen2013")),
    Presentation(
        "carcinoma in situ",
        "malignant cells still enclosed by an intact myoepithelial layer, no vascular invasion",
        COVERED,
        "it is the same clone before it has broken out, and it is what early detection finds. "
        "3% of these dogs still die of the cancer within a year, so it is not zero-risk.",
        figures=(("nh.cancer_death_1y.0", THIS_DISEASE),),
        sources=("chocteau2019",), stratum="stage 0"),
    Presentation(
        "invasive carcinoma, 20 mm or smaller, no vascular invasion, node clear or unsampled",
        "the low-risk invasive stratum", COVERED,
        "the commonest outcome of early detection.",
        figures=(("nh.cancer_death_1y.I", THIS_DISEASE),),
        sources=("chocteau2019",), stratum="stage I"),
    Presentation(
        "invasive carcinoma, larger than 20 mm, no vascular invasion, node clear or unsampled",
        "the intermediate stratum", COVERED,
        "size alone raises the risk even with clean vessels.",
        figures=(("nh.cancer_death_1y.II", THIS_DISEASE),),
        sources=("chocteau2019",), stratum="stage II"),
    Presentation(
        "invasive carcinoma, 20 mm or smaller, WITH vascular invasion and/or a positive node",
        "small, but tumour cells have already left", COVERED,
        "this stratum is the reason 'assuming early detection' does not reduce the problem to "
        "the low stages: of invasive carcinomas 20 mm or smaller, 79 of 160 are already here.",
        figures=(("nh.cancer_death_1y.IIIA", THIS_DISEASE),
                 ("nh.small_but_already_spreading", THIS_DISEASE)),
        sources=("chocteau2019",), stratum="stage IIIA"),
    Presentation(
        "invasive carcinoma, larger than 20 mm, WITH vascular invasion and/or a positive node",
        "the highest-risk operable stratum", COVERED,
        "68% die of the cancer within a year of surgery alone; this is the stratum the programme "
        "has most to gain in and the one where its harm is most easily afforded.",
        figures=(("nh.cancer_death_1y.IIIB", THIS_DISEASE),),
        sources=("chocteau2019",), stratum="stage IIIB"),
    Presentation(
        "several tumours at once",
        "more than one mammary tumour at presentation, often of different types", COVERED,
        "it is the usual presentation, not a special one. The dog is staged by her worst tumour, "
        "and the others enter through the remaining-tissue route.",
        sources=("nguyen2018", "benjamin1999"), stratum="by the worst tumour"),
    Presentation(
        "distant metastasis already present at diagnosis",
        "deposits in lung or another distant organ when the dog is first seen", OUTSIDE_THE_CASE,
        "6 of 350 operated dogs. This is the state the programme is built to prevent. It is NOT "
        "covered by the verdict: a programme sized to clear microscopic residual disease has not "
        "been shown to clear a visible deposit, and the measured facts about these dogs are "
        "worse in every respect (tumour cells in the marrow in 11 of 14, in the blood in 12 of "
        "27, median survival about six months).",
        cost_of_bringing_it_in="a burden several orders of magnitude larger at every site, a "
            "standard-of-care comparator that is palliative rather than curative, and the "
            "marrow occupied before the first dose is given",
        figures=(("scope.distant_spread_at_diagnosis", THIS_DISEASE),
                 ("occ.marrow_cells_in_metastatic_dogs", METASTATIC),
                 ("occ.blood_cells_in_metastatic_dogs", METASTATIC)),
        sources=("nguyen2018", "marconato2019")),
    Presentation(
        "primary inflammatory carcinoma",
        "a hot, swollen, painful mammary chain with tumour cells plugging the skin's lymph "
        "vessels, as the FIRST presentation", OUT_OF_SCOPE,
        "it is a different starting state, not a later stage of the covered case. 35 of 43 dogs "
        "already had distant spread at the first examination, surgery is contraindicated rather "
        "than curative, mean survival is 25 to 60 days, 32 of 33 were intact (so the standing "
        "patient assumption makes it rarer), and its spread pattern differs: bladder and "
        "reproductive tract are reached, bone is not. Nothing this line reports is a statement "
        "about it.",
        cost_of_bringing_it_in="a separate line: no operation, a comparator of weeks, a clotting "
            "disorder in about a fifth of dogs before treatment starts, and a different site "
            "table",
        figures=(("ic.share_of_dogs_with_a_malignant_tumour", THIS_DISEASE),
                 ("ic.distant_spread_at_first_examination", INFLAMMATORY),
                 ("ic.intact", INFLAMMATORY),
                 ("ic.clotting_disorder", INFLAMMATORY)),
        sources=("perezalenza2001", "marconato2009", "clemente2010", "pena2003")),
    Presentation(
        "inflammatory carcinoma arising after surgery",
        "the same inflammatory picture appearing in the operated field of a dog whose first "
        "tumour was an ordinary carcinoma", ESCAPE_ROUTE,
        "17 of 43 inflammatory cases arose this way. For the covered case it is a way the "
        "disease comes back, through tumour cells left in the skin's lymph vessels, so it is on "
        "the escape list and the programme has to close it. It is covered as a route and NOT as "
        "a presentation: a dog who arrives already in this state is the out-of-scope row above.",
        cost_of_bringing_it_in="already in, as an escape route",
        figures=(("ic.arose_after_surgery", INFLAMMATORY),),
        sources=("marconato2009", "kim2011")),
    Presentation(
        "carcinosarcoma and mammary sarcomas",
        "tumours with a malignant connective-tissue component: carcinosarcoma, osteosarcoma and "
        "fibrosarcoma of the mammary gland", OUT_OF_SCOPE,
        "a different cell of origin with different drug sensitivities and a different spread. In "
        "the Beagle lifetime study carcinosarcoma metastasised in 5 of 5 dogs against 22 of 64 "
        "for the carcinomas counted the same way. A kill rate measured in a carcinoma is not "
        "evidence about a sarcoma.",
        cost_of_bringing_it_in="its own kill rates for every agent and its own natural history; "
            "no stage-specific surgery-alone curve exists for it in the cohorts used here",
        sources=("benjamin1999",)),
    Presentation(
        "spindle cell tumours of the mammary gland",
        "malignant myoepithelioma and the other spindle cell tumours, about 1% of all mammary "
        "tumours", OUT_OF_SCOPE,
        "a different entity that happens to sit in the same gland: large, but with low "
        "metastatic potential and 8% tumour-related mortality, and the diagnosis changed after "
        "immunostaining in three quarters of the malignant cases. The carcinoma strata's risk "
        "figures would over-treat it.",
        cost_of_bringing_it_in="its own natural history and its own stratum; nothing in the "
            "covered strata is calibrated on it",
        sources=("alonsodiez2019",)),
    Presentation(
        "male dogs",
        "mammary tumours in males", OUTSIDE_PATIENT_MODEL,
        "about 1 case in 250 in a 1,304-dog biopsy series; the patient here is female.",
        cost_of_bringing_it_in="a testis and prostate row in the site table and a separate "
            "hormone model",
        sources=("oliveirafilho2010", "mulligan1975")),
    Presentation(
        "intact (unspayed) females",
        "the same carcinoma in a dog that still has her ovaries", OUTSIDE_PATIENT_MODEL,
        "the standing assumption is a neutered dog. This is the one exclusion that removes a "
        "TREATMENT rather than a risk: an intact dog can be spayed at tumour surgery, and that "
        "lever has measured value. See NEUTERED_ASSUMPTION.",
        cost_of_bringing_it_in="adds the spay-at-surgery lever and an ovary row; three quarters "
            "of the dogs in the cohorts this line is calibrated on were intact",
        sources=("sorenmo2000", "kristiansen2016")),
)

PRESENTATIONS_BY_KEY = {p.key: p for p in PRESENTATIONS}
COVERED_STRATA = tuple(p.stratum for p in PRESENTATIONS
                       if p.mark == COVERED and p.stratum.startswith("stage"))


# =================================================================================================
# THE NEUTERED ASSUMPTION, and which way it runs. It does not run one way.
# =================================================================================================
FOR = "FOR the dog"
AGAINST = "AGAINST the dog"
NEUTRAL = "NEUTRAL"
NOT_ABOUT_CLOSURE = "REAL, BUT NOT ABOUT CLOSURE"
DIRECTIONS = (FOR, AGAINST, NEUTRAL, NOT_ABOUT_CLOSURE)


@dataclass(frozen=True)
class AssumptionEffect:
    aspect: str
    direction: str
    plainly: str
    figures: tuple[tuple[str, str], ...] = ()
    sources: tuple[str, ...] = ()
    grade_note: str = ""


NEUTERED_ASSUMPTION: tuple[AssumptionEffect, ...] = (
    AssumptionEffect(
        "whether she gets the disease at all", NOT_ABOUT_CLOSURE,
        "spaying before the first heats lowers the chance of ever developing a mammary tumour. "
        "That is a fact about incidence. This line starts from a dog who HAS the tumour, so it "
        "buys nothing toward closing an escape.",
        figures=(("spay.direction_early_spay_on_incidence", THIS_DISEASE),),
        sources=("schneider1969",),
        grade_note="direction only; the source was not re-read"),
    AssumptionEffect(
        "the spay-at-surgery lever", AGAINST,
        "the one hormone treatment with measured value in dogs is removing the ovaries at or "
        "shortly before tumour surgery: dogs spayed within two years before surgery lived a "
        "median 755 days against 286 for intact dogs. A dog spayed years ago has already spent "
        "that lever. Her group lived 301 days, no better than intact dogs.",
        figures=(("spay.recent_spay_death_ratio", THIS_DISEASE),
                 ("spay.median_days_spayed_long_before", THIS_DISEASE),
                 ("spay.median_days_intact", THIS_DISEASE),
                 ("spay.median_days_spayed_recently", THIS_DISEASE),
                 ("spay.at_surgery_relapse_ratio_randomised", THIS_DISEASE)),
        sources=("sorenmo2000", "kristiansen2016"),
        grade_note="the randomised trial did not reach significance overall (relapse ratio 0.64, "
                   "P = 0.18); the benefit sat in dogs with high oestrogen and grade 2 tumours"),
    AssumptionEffect(
        "the hormonal state the tumour grew up in", AGAINST,
        "a tumour that arises years after the ovaries are gone has grown without ovarian "
        "hormones, so it is hormone-independent by selection: there is nothing for an "
        "anti-hormone drug to take away. In dogs intact until the tumour, low serum oestrogen "
        "went with earlier metastasis and with more cancers elsewhere in the body. No dog in "
        "that cohort was spayed long before, so applying it to this patient is a transfer; its "
        "direction is unfavourable.",
        figures=(("spay.high_oestrogen_metastasis_ratio", THIS_DISEASE),
                 ("esc.hormone_receptor_negative", THIS_DISEASE)),
        sources=("sorenmo2019", "nguyen2018"),
        grade_note="TRANSFERRED from intact dogs with low oestrogen to a long-spayed dog"),
    AssumptionEffect(
        "prognosis after surgery, against an intact dog", NEUTRAL,
        "spayed long before versus intact: 301 against 286 days. The surgery-alone curves this "
        "line is calibrated on come from cohorts that were three-quarters intact, so they are "
        "carried to the neutered patient as a transfer of no stated direction rather than as a "
        "measurement in her.",
        figures=(("spay.median_days_spayed_long_before", THIS_DISEASE),
                 ("spay.median_days_intact", THIS_DISEASE)),
        sources=("sorenmo2000",)),
    AssumptionEffect(
        "new tumours in the glands that remain", FOR,
        "removing the ovaries when a benign tumour was taken out roughly halved the rate of new "
        "mammary tumours. A dog without ovaries has that protection already. It is measured for "
        "new tumours after BENIGN disease, so for this patient it is a transfer.",
        figures=(("spay.new_tumours_after_benign_ratio", BENIGN),),
        sources=("kristiansen2013",),
        grade_note="TRANSFERRED from non-malignant disease; a ceiling on the protection"),
    AssumptionEffect(
        "the site table", FOR,
        "the ovaries are absent, so the ovary row is NOT APPLICABLE. The uterus is absent only "
        "if the spay removed it: where the ovaries alone were taken, as is common outside North "
        "America, the uterus is still there. The uterus row is therefore SCORED, not retired, "
        "and the vagina and bladder rows are unaffected. Marking a site not applicable is a fact "
        "about the patient and credits the programme with nothing.",
        sources=("clemente2010",)),
    AssumptionEffect(
        "the inflammatory form", FOR,
        "32 of 33 dogs with the inflammatory form were intact, so a neutered dog is less likely "
        "to present with it. It stays out of scope either way; this only says the exclusion "
        "removes fewer dogs than it would from an intact population.",
        figures=(("ic.intact", INFLAMMATORY),),
        sources=("perezalenza2001",)),
    AssumptionEffect(
        "the operations charged to the programme", NOT_ABOUT_CLOSURE,
        "no spay is performed, so none is charged to the mortality ledger. That lowers the "
        "programme's cost and is NOT an improvement to the programme: the patient model got "
        "easier, the treatment did not get better.",
        sources=()),
)


def direction_summary() -> dict:
    out = {d: [] for d in DIRECTIONS}
    for a in NEUTERED_ASSUMPTION:
        out[a.direction].append(a.aspect)
    return {
        "by_direction": out,
        "plainly": "The neutered assumption runs BOTH ways and the net is against the dog for "
                   "closure. It makes the disease rarer and takes two rows off the site table, "
                   "which helps the patient model. It removes the only hormone treatment with "
                   "measured value in dogs and selects for a tumour that never needed hormones, "
                   "which takes a whole class of treatment off the table before the search "
                   "starts.",
    }


# =================================================================================================
# CHECKS
# =================================================================================================
def validate() -> None:
    seen = set()
    for p in PRESENTATIONS:
        if p.key in seen:
            raise UnknownName(f"presentation {p.key!r} listed twice")
        seen.add(p.key)
        if p.mark not in MARKS:
            raise UnknownName(f"{p.key}: mark {p.mark!r} is not one of {MARKS}")
        if p.mark != COVERED and not p.cost_of_bringing_it_in:
            raise ValueError(f"{p.key} is marked {p.mark} and does not say what it would cost "
                             f"to bring it in, so the exclusion could read as coverage")
        if p.mark == COVERED and not p.stratum:
            raise ValueError(f"{p.key} is COVERED and names no stratum it is reported under")
        for k in p.sources:
            source(k)
        for key, about in p.figures:
            LEDGER.get(key, _ME, about=about)
    for a in NEUTERED_ASSUMPTION:
        if a.direction not in DIRECTIONS:
            raise UnknownName(f"{a.aspect}: direction {a.direction!r}")
        for k in a.sources:
            source(k)
        for key, about in a.figures:
            LEDGER.get(key, _ME, about=about)
    if set(COVERED_STRATA) != set(mammary_inputs.STAGES):
        raise ValueError(f"covered strata {COVERED_STRATA} do not match the stages the natural "
                         f"history is recorded for {mammary_inputs.STAGES}")


def marks() -> dict:
    """Each presentation under exactly one mark."""
    validate()
    out = {m: [] for m in MARKS}
    for p in PRESENTATIONS:
        out[p.mark].append(p.key)
    assert sum(len(v) for v in out.values()) == len(PRESENTATIONS)
    return out


def the_case() -> dict:
    validate()
    return {
        "patient": "female, spayed years before diagnosis, otherwise healthy, about 10 to 11 "
                   "years old",
        "disease": "non-inflammatory mammary carcinoma, operable, no distant spread at diagnosis",
        "strata": COVERED_STRATA,
        "standard_of_care_comparator": "surgery alone",
        "evidence_from_elsewhere_is": "indirect, and labelled: the inflammatory form, dogs "
                                      "already metastatic, benign disease, intact dogs, other "
                                      "tumours, other species",
        "ten_year_standard_read_as": "the tumour clone cleared and not back within ten years of "
                                     "follow-up time; all-cause survival carried beside it, "
                                     "never in place of it",
    }
