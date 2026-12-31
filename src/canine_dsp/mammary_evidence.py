"""The Mammary line's source registry and input ledger.

WHY THIS MODULE EXISTS BEFORE ANY MODEL DOES. This line was branched from project/spleen for its
machinery, and the instruction it was built under is: inherit the MACHINERY, never the NUMBERS. An
inherited figure that reads as measured is the worst defect class this project has found. So no
mammary module imports a number from any other disease's module (a test enforces that no
`mammary_*` module imports `hsa_*`, `mapk_*`, `histiocytic_*` or `osteosarcoma_*` at all), and
every number this line uses is declared ONCE, in `mammary_inputs`, through the classes defined
here, with:

  * what it is, in words;
  * its GRADE (see below), which is not decoration: `Input.draw()` samples an input AT ITS GRADE,
    so re-grading an input changes every number computed from it;
  * its source, which carries the SUBJECT of the paper (species, disease, stratum), so that a
    citation about the wrong subject is a structural error rather than something a reader has to
    notice. An input graded MEASURED whose source is not about dogs with this disease raises at
    import time;
  * for a transfer, the DIRECTION the gap pushes the number, and whether the value is therefore a
    floor, a ceiling, or unbounded either way (CLAUDE.md rule 15);
  * for a harm, the KIND OF EVENT counted (a death, a grade 3 or worse event, any grade), because
    an any-grade count, a serious-event count and a death summed on one axis is a category error
    the spleen line found twice.

GRADES.
  MEASURED            dogs, mammary carcinoma, the stratum the input is used for.
  MEASURED_OTHER_DOGS dogs, but another tumour or a healthy population. Used mainly for what a drug
                      or an operation does to a dog, which is a fact about the dog and the agent.
                      Still a transfer across disease; the direction is stated.
  TRANSFERRED         another species, or another stratum of this disease (inflammatory to
                      non-inflammatory, bulk metastatic to microscopic residual).
  DERIVED             computed from measured inputs by a formula written beside it.
  CLASS_ASSUMPTION    no anchor for this agent in any species: the drug class at its maximum
                      tolerated dose, labelled as an assumption and never as a measurement.
  ASSUMED             no basis. May exist only as an inert placeholder; may not carry a closure.

HOW A GRADE ENTERS THE ARITHMETIC (the lesson of two platform audits: ask of any audit layer not
"are the caveats recorded" but "does a caveat change a number").
  * a COUNT (events, n) is drawn from its Beta posterior, so a small trial is automatically wide;
  * a transferred EFFICACY is a CEILING: its draw is multiplied by a discount with all its mass at
    or below one (`TRANSFER_DISCOUNT`), so a transfer can only lower a kill, never raise it;
  * a transferred HARM is a FLOOR: its draw is multiplied by an inflation with all its mass at or
    above one, so a transfer can only raise a load;
  * a CLASS_ASSUMPTION harm is the 3+3 anchor, Beta on 1 of 6 per cycle at full dose.
The asymmetry is deliberate. A toxicity bound used as a load over-charges and is harmless however
loose; an efficacy ceiling used as a kill is the dangerous shape.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

MEASURED = "MEASURED"
MEASURED_OTHER_DOGS = "MEASURED_OTHER_DOGS"
TRANSFERRED = "TRANSFERRED"
DERIVED = "DERIVED"
CLASS_ASSUMPTION = "CLASS_ASSUMPTION"
ASSUMED = "ASSUMED"
GRADES = (MEASURED, MEASURED_OTHER_DOGS, TRANSFERRED, DERIVED, CLASS_ASSUMPTION, ASSUMED)

THIS_DISEASE = "mammary carcinoma"
# Strata and neighbouring states that are NOT the covered case. A number about one of these is
# never read as a number about the case; see `Input.about` and `Ledger.get`.
INFLAMMATORY = "inflammatory mammary carcinoma"
METASTATIC = "mammary carcinoma already metastatic to distant sites"
BENIGN = "non-malignant mammary tumours and hyperplasia"

# How far a transfer may move a number, and only in the unfavourable direction.
# Efficacy: uniform on [0.5, 1.0] of the source value for another species or stratum, [0.75, 1.0]
# for dogs with another tumour. Harm: the mirror image, [1.0, 2.0] and [1.0, 1.33].
# These are priors on a bounded unknown, stated once, and swept everywhere they are used.
TRANSFER_DISCOUNT = {TRANSFERRED: (0.5, 1.0), MEASURED_OTHER_DOGS: (0.75, 1.0)}
TRANSFER_INFLATION = {TRANSFERRED: (1.0, 2.0), MEASURED_OTHER_DOGS: (1.0, 1.33)}

EFFICACY = "efficacy"
HARM = "harm"
NATURAL_HISTORY = "natural history"
OCCUPANCY = "occupancy"
PREVALENCE = "prevalence"
ACCESS = "access"
ROLES = (EFFICACY, HARM, NATURAL_HISTORY, OCCUPANCY, PREVALENCE, ACCESS)

# Kinds of harm event. Required on every HARM input; an undeclared kind raises.
DEATH = "death"
SERIOUS = "grade 3 or worse / dose-limiting"
ANY_GRADE = "any grade"
EVENT_KINDS = (DEATH, SERIOUS, ANY_GRADE)

KINDS = ("count", "km", "median_days", "ratio_ci", "range", "point", "direction")


class SubjectMismatch(ValueError):
    """An input claims a grade its source's subject does not support."""


class UnknownName(KeyError):
    """A source, input, site, route, organ or agent name that nothing declares.

    Every lookup on this line goes through a function that raises this, because a constraint keyed
    by a name the model does not store matches nothing and passes silently -- which is how another
    line's first marrow coupling did nothing while reporting a clean result.
    """


@dataclass(frozen=True)
class Source:
    key: str
    citation: str
    pmid: str | None
    doi: str | None
    subject: str              # what the paper is ABOUT, one line, checked against the claim
    species: str              # "dog", "human", "mouse", "in vitro (canine cells)", ...
    disease: str              # THIS_DISEASE or the other disease's name
    language: str = "en"      # language the source was read in
    read_as: str = "abstract (PubMed)"   # or "full text (PMC)", "secondary: quoted by <key>"
    also_about: tuple[str, ...] = ()     # a second stratum the same paper reports on


def _s(*args, **kw) -> Source:
    return Source(*args, **kw)


SOURCES: dict[str, Source] = {s.key: s for s in (
    # ------------------------------------------------------------ natural history, surgery alone
    _s("chocteau2019",
       "Chocteau F, Abadie J, Loussouarn D, Nguyen F. Front Vet Sci 2019;6:388",
       "31788485", "10.3389/fvets.2019.00388",
       "433 bitches, mammary carcinoma, surgery alone, 2-year outcome by histological stage",
       "dog", THIS_DISEASE, read_as="full text (PMC6854021)"),
    _s("nguyen2018",
       "Nguyen F, Pena L, Ibisch C, et al. Breast Cancer Res Treat 2018;167:635-648",
       "29086231", "10.1007/s10549-017-4548-2",
       "350 bitches, invasive mammary carcinoma, surgery alone, 2-year outcome and prognostic "
       "factors", "dog", THIS_DISEASE, read_as="full text (PMC5807494)"),
    _s("benjamin1999",
       "Benjamin SA, Lee AC, Saunders WJ. Vet Pathol 1999;36:423-436",
       "10490210", "10.1354/vp.36-5-423",
       "lifetime observation of 672 female Beagles: mammary neoplasm incidence, metastasis, "
       "fatality by histological type", "dog", THIS_DISEASE),
    _s("dearaujo2015",
       "de Araujo MR, Campos LC, Ferreira E, Cassali GD. J Vet Intern Med 2015;29:1360-1367",
       "26130166", "10.1111/jvim.13576",
       "90 bitches, malignant mammary tumours, surgery alone: regional node metastatic burden "
       "and survival", "dog", THIS_DISEASE, read_as="full text (PMC4858035)"),
    _s("kim2024",
       "Kim SH, Yoo DS, Park CH, et al. Animals (Basel) 2024;14(24):3687",
       "39765590", "10.3390/ani14243687",
       "95 dogs, malignant mammary tumours, Chonnam National University: extent of mastectomy, "
       "margins, complications, survival", "dog", THIS_DISEASE,
       read_as="full text (PMC11672819)"),
    _s("stratmann2008",
       "Stratmann N, Failing K, Richter A, Wehrend A. Vet Surg 2008;37:82-86",
       "18199060", "10.1111/j.1532-950X.2007.00351.x",
       "99 bitches after regional mastectomy for a single mammary tumour: new tumours in the "
       "ipsilateral chain", "dog", THIS_DISEASE),
    _s("hornfeldt2023",
       "Hornfeldt MB, Mortensen JK. Acta Vet Scand 2023;65:12",
       "36906609", "10.1186/s13028-023-00674-1",
       "literature review of 12 studies on extent of surgery and outcome in canine mammary "
       "tumours", "dog", THIS_DISEASE, read_as="full text (PMC10008593)"),
    # ------------------------------------------------------------ where it goes
    _s("oliveirafilho2010",
       "Oliveira Filho JC, Kommers GD, Masuda EK, et al. Pesq Vet Bras 2010;30(2):177-185",
       None, "10.1590/S0100-736X2010000200014",
       "1,647 canine mammary tumours, Santa Maria, Brazil: biopsy series and a 132-dog necropsy "
       "series with metastasis by organ", "dog", THIS_DISEASE, language="pt",
       read_as="full text (SciELO, Portuguese)"),
    _s("clemente2010",
       "Clemente M, Perez-Alenza MD, Pena L. J Comp Pathol 2010;143:157-163",
       "20427049", "10.1016/j.jcpa.2010.02.002",
       "necropsy of 72 intact bitches: metastasis pattern of 39 inflammatory against 33 "
       "non-inflammatory malignant mammary tumours", "dog", THIS_DISEASE,
       also_about=(INFLAMMATORY,)),
    _s("kim2011",
       "Kim JH, Im KS, Kim NH, et al. J Vet Diagn Invest 2011;23:1079-1082",
       "21908380", "10.1177/1040638711416622",
       "secondary inflammatory mammary carcinoma with brain metastasis in a spayed Shih Tzu; its "
       "discussion quotes the brain-metastasis counts of two necropsy series",
       "dog", THIS_DISEASE, read_as="full text (publisher)", also_about=(INFLAMMATORY,)),
    _s("fidler1967",
       "Fidler IJ, Brodey RS. J Am Vet Med Assoc 1967;151:710-715",
       "5233810", None,
       "necropsy study of canine malignant mammary neoplasms", "dog", THIS_DISEASE,
       read_as="secondary: quoted by kim2011 (no abstract exists on PubMed)"),
    _s("patsikas2006",
       "Patsikas MN, Karayannopoulou M, Kaldrymidoy E, et al. Anat Histol Embryol "
       "2006;35:228-234", "16836586", "10.1111/j.1439-0264.2005.00664.x",
       "indirect lymphography of neoplastic mammary glands in 41 bitches: which nodes each gland "
       "drains to", "dog", THIS_DISEASE),
    _s("trost2014",
       "Trost ME, Inkelmann MA, Galiza GJN, Silva TM, Kommers GD. J Comp Pathol 2014;150:8-17",
       "24011903", "10.1016/j.jcpa.2013.07.002",
       "skeletons of 110 dogs with malignant tumours examined at necropsy for bone metastasis",
       "dog", "malignant tumours of any origin, mammary the commonest primary of bone lesions"),
    _s("agnoli2023",
       "Agnoli C, Sabattini S, Ubiali A, et al. J Small Anim Pract 2023;64:561-567",
       "37186237", "10.1111/jsap.13621",
       "50 dogs with bone metastasis from a solid cancer: sites, skeletal-related events, "
       "survival", "dog",
       "solid cancers of any origin, mammary gland the commonest primary location"),
    _s("marconato2019",
       "Marconato L, Facchinetti A, Zanardello C, et al. Cancers (Basel) 2019;11(2):163",
       "30717110", "10.3390/cancers11020163",
       "32 bitches with metastatic mammary carcinoma: circulating tumour cells in blood and "
       "disseminated tumour cells in bone marrow", "dog", METASTATIC,
       read_as="full text (PMC6406716)"),
    _s("bandinelli2020",
       "Bandinelli MB, Viezzer Bianchi M, Wronski JG, et al. Vet Ophthalmol 2020;23:814-827",
       "32687655", "10.1111/vop.12803",
       "ocular metastases at necropsy in 233 dogs with metastatic disease", "dog",
       "metastatic neoplasms of any origin, mammary carcinoma second commonest in the eye"),
    _s("behlingkelly2010",
       "Behling-Kelly E, Petersen S, Muthuswamy A, Webb JL, Young KM. Vet Clin Pathol "
       "2010;39:247-252", "20070645", "10.1111/j.1939-165X.2009.00211.x",
       "one spayed dog: mammary carcinoma with brain metastasis, meningeal carcinomatosis and "
       "tumour cells in cerebrospinal fluid", "dog", THIS_DISEASE),
    _s("mccourt2018",
       "McCourt MR, Dieterly AM, Mackey PE, et al. Vet Clin Pathol 2018;47:477-483",
       "29733437", "10.1111/vcp.12615",
       "one dog: complex mammary carcinoma metastatic to nodes, subcutis and the synovium of "
       "several joints", "dog", THIS_DISEASE),
    _s("salgado2013",
       "Salgado BS, Monteiro LN, Colodel MM, et al. Vet Clin Pathol 2013;42:382-385",
       "23919629", "10.1111/vcp.12060",
       "one dog: micropapillary mammary carcinoma with an inflammatory presentation; necropsy "
       "sites include popliteal and mediastinal nodes, thigh muscle, liver, heart, lung, bladder",
       "dog", INFLAMMATORY),
    _s("garcia2025",
       "Garcia APV, Souza FR, Telles LF, et al. Braz J Vet Med 2025;47:e009124",
       None, "10.29374/2527-2179.bjvm009124",
       "two bitches with bone metastasis of mammary carcinoma (distal femur; humerus), one "
       "necropsied", "dog", THIS_DISEASE, read_as="full text (journal)"),
    _s("nakagawa2006",
       "Nakagawa T, Watanabe M, Ohashi E, et al. Res Vet Sci 2006;80:317-323",
       "16181651", "10.1016/j.rvsc.2005.07.011",
       "paired cell lines from primary and metastatic canine mammary adenocarcinoma, one "
       "metastatic line derived from a pleural effusion (University of Tokyo)",
       "dog", THIS_DISEASE),
    _s("snyder2008",
       "Snyder JM, Lipitz L, Skorupski KA, Shofer FS, Van Winkle TJ. J Vet Intern Med "
       "2008;22:172-177", "18289306", "10.1111/j.1939-1676.2007.0002.x",
       "177 secondary brain tumours at necropsy in dogs", "dog",
       "secondary brain tumours of any origin, 21 metastatic carcinomas"),
    _s("merinogutierrez2020",
       "Merino-Gutierrez V, Feo-Bernabe L, Clemente-Vicario F, Puig J. J Am Anim Hosp Assoc "
       "2020;56(2):e56203", "31961213", "10.5326/JAAHA-MS-6953",
       "one dog: grade 3 solid mammary carcinoma of the fifth gland; both adrenal glands, "
       "popliteal nodes, vertebral bodies and paralumbar muscle at necropsy; died of adrenal "
       "failure four days after presentation", "dog", THIS_DISEASE),
    _s("nam2022",
       "Nam A, Hong SH, Jee HC, et al. Vet Med (Praha) 2022;67:644-650",
       "38623307", "10.17221/140/2021-VETMED",
       "one spayed Toy Poodle (Konkuk and Chungnam National Universities, Korea): mammary "
       "adenocarcinoma metastatic to the third cervical vertebra with spinal cord compression",
       "dog", THIS_DISEASE),
    _s("soultani2017",
       "Soultani C, Patsikas MN, Karayannopoulou M, et al. Vet Radiol Ultrasound "
       "2017;58:186-196", "28009075", "10.1111/vru.12460",
       "33 bitches with mammary tumours: computed-tomographic lymphography of 65 sentinel nodes "
       "against histology", "dog", THIS_DISEASE),
    _s("mulligan1975",
       "Mulligan RM. Am J Vet Res 1975;36:1391-1396", "169716", None,
       "120 dogs with mammary cancer: gland affected, spay status, sex", "dog", THIS_DISEASE),
    _s("alonsodiez2019",
       "Alonso-Diez A, Ramos A, Roccabianca P, et al. Vet Pathol 2019;56:526-535",
       "30857503", "10.1177/0300985819829522",
       "67 malignant spindle cell mammary tumours in dogs (1% of all mammary tumours): mostly "
       "malignant myoepithelioma, low metastatic potential, 8% tumour-related mortality",
       "dog", "spindle cell mammary tumours"),
    # ------------------------------------------------------------ the inflammatory form
    _s("perezalenza2001",
       "Perez Alenza MD, Tabanera E, Pena L. J Am Vet Med Assoc 2001;219:1110-1114",
       "11700710", "10.2460/javma.2001.219.1110",
       "33 dogs with inflammatory mammary carcinoma against 153 with other malignant mammary "
       "tumours", "dog", INFLAMMATORY, also_about=(THIS_DISEASE,)),
    _s("marconato2009",
       "Marconato L, Romanelli G, Stefanello D, et al. J Am Vet Med Assoc 2009;235:967-972",
       "19827983", "10.2460/javma.235.8.967",
       "43 dogs with inflammatory mammary carcinoma: staging, treatment, survival",
       "dog", INFLAMMATORY),
    _s("pena2003",
       "Pena L, Perez-Alenza MD, Rodriguez-Bertos A, Nieto A. Breast Cancer Res Treat "
       "2003;78:141-148", "12725414", "10.1023/a:1022991802116",
       "21 necropsied dogs with inflammatory mammary carcinoma: histology and hormone receptors",
       "dog", INFLAMMATORY),
    # ------------------------------------------------------------ hormones and the spay
    _s("sorenmo2000",
       "Sorenmo KU, Shofer FS, Goldschmidt MH. J Vet Intern Med 2000;14:266-270",
       "10830539", "10.1892/0891-6640(2000)014<0266:eosato>2.3.co;2",
       "137 dogs with mammary carcinoma: survival by spay status and by how long before tumour "
       "surgery the dog was spayed", "dog", THIS_DISEASE),
    _s("sorenmo2019",
       "Sorenmo KU, Durham AC, Radaelli E, et al. PLoS One 2019;14(10):e0224504",
       "31652293", "10.1371/journal.pone.0224504",
       "159 dogs with mammary carcinoma, all intact until the tumour: serum oestrogen, receptor "
       "status, spaying at surgery, and outcome", "dog", THIS_DISEASE,
       read_as="full text (PMC6814212)"),
    _s("kristiansen2016",
       "Kristiansen VM, Pena L, Diez Cordova L, et al. J Vet Intern Med 2016;30:230-241",
       "26687731", "10.1111/jvim.13812",
       "randomised trial, 60 intact dogs with mammary carcinoma: ovariohysterectomy at tumour "
       "removal or not", "dog", THIS_DISEASE),
    _s("kristiansen2013",
       "Kristiansen VM, Nodtvedt A, Breen AM, et al. J Vet Intern Med 2013;27:935-942",
       "23701181", "10.1111/jvim.12110",
       "randomised trial, 84 intact bitches with NON-malignant mammary tumours: "
       "ovariohysterectomy at tumour removal and new tumour development",
       "dog", BENIGN),
    _s("schneider1969",
       "Schneider R, Dorn CR, Taylor DON. J Natl Cancer Inst 1969;43:1249-1261",
       "4319248", None,
       "factors influencing canine mammary cancer development, including age at spaying",
       "dog", THIS_DISEASE,
       read_as="secondary: no abstract on PubMed; the figures usually quoted from it were not "
               "re-read, so this source may support a DIRECTION and never a number"),
    _s("rutteman1992",
       "Rutteman GR. Tijdschr Diergeneeskd 1992;117:71-77", "1736405", None,
       "review, Utrecht: hormones and mammary tumours in the bitch; no indication that removing "
       "the ovaries lowers the risk of metastasis once a carcinoma is present",
       "dog", THIS_DISEASE, language="nl",
       read_as="abstract (PubMed, English abstract of a Dutch paper)"),
    # ------------------------------------------------------------ escape mechanisms
    _s("levi2021",
       "Levi M, Muscatello LV, Brunetti B, et al. Animals (Basel) 2021;11(3):658",
       "33801360", "10.3390/ani11030658",
       "50 canine mammary carcinomas never exposed to chemotherapy: P-glycoprotein and breast "
       "cancer resistance protein expression", "dog", THIS_DISEASE,
       read_as="full text (PMC8001331)"),
    _s("pang2011",
       "Pang LY, Cervantes-Arias A, Else RW, Argyle DJ. Cancers (Basel) 2011;3:1744-1762",
       "24212780", "10.3390/cancers3021744",
       "sphere-forming cells of the canine mammary carcinoma line REM134: resistance to "
       "doxorubicin and radiation, epithelial-mesenchymal transition markers",
       "in vitro (canine cells)", THIS_DISEASE, read_as="full text (PMC3757388)"),
    _s("parisi2023",
       "Parisi F, Millanta F, Nicastro M, Vannozzi I, Poli A. Animals (Basel) 2023;13(3):505",
       "36766393", "10.3390/ani13030505",
       "Foxp3-positive regulatory T cells in 39 canine mammary carcinomas and 20 adenomas, "
       "against grade, lymphatic invasion and survival", "dog", THIS_DISEASE,
       read_as="full text (PMC9913641)"),
    _s("lee2019",
       "Lee KH, Hwang HJ, Noh HJ, Shin TJ, Cho JY. Cancers (Basel) 2019;11(12):2006",
       "31842489", "10.3390/cancers11122006",
       "exome sequencing of 20 and targeted sequencing of 62 canine mammary tumours (Seoul "
       "National University): PIK3CA H1047R frequency", "dog", THIS_DISEASE,
       read_as="full text (PMC6966585)"),
    _s("lavalle2009",
       "Lavalle GE, Bertagnolli AC, Tavares WLF, Cassali GD. Vet Pathol 2009;46:1275-1280",
       "19605908", "10.1354/vp.08-VP-0226-C-FL",
       "46 canine mammary carcinomas: COX-2 and microvessel density against overall survival",
       "dog", THIS_DISEASE),
    _s("bae2024",
       "Bae MK, Ko YU, Seung BJ, Sur JH, Choe NH. Vet Pathol 2024;61:402-409",
       "38281145", "10.1177/03009858241226621",
       "PD-L1 messenger RNA and protein in canine mammary carcinomas against grade and "
       "molecular markers (Konkuk University, Korea)", "dog", THIS_DISEASE),
    _s("lim2015",
       "Lim HY, Im KS, Kim NH, Kim HW, Shin JI, Sur JH. Vet J 2015;203:326-331",
       "25641553", "10.1016/j.tvjl.2015.01.005",
       "70 malignant and 28 benign canine mammary tumours: macrophage infiltration, body "
       "condition, grade and lymphatic invasion (Konkuk University, Korea)",
       "dog", THIS_DISEASE),
    _s("qiu2015",
       "Qiu HB, Sun WD, Yang X, Jiang QY, Chen S, Lin DG. Res Vet Sci 2015;103:143-148",
       "26679809", "10.1016/j.rvsc.2015.10.003",
       "BRCA1 promoter mutation and reduced BRCA1 expression in 15 malignant canine mammary "
       "tumours (China Agricultural University)", "dog", THIS_DISEASE),
    _s("kim2020",
       "Kim TM, Yang IS, Seung BJ, et al. Nat Commun 2020;11:3616",
       "32680987", "10.1038/s41467-020-17458-0",
       "whole-exome and transcriptome analysis of 191 canine mammary tumours (Korea): PIK3CA "
       "and PI3K-Akt pathway changes, a basal-like subtype with epithelial-mesenchymal "
       "transition and poor prognosis, little ERBB2 amplification", "dog", THIS_DISEASE),
    _s("clemente2010b",
       "Clemente M, Perez-Alenza MD, Illera JC, Pena L. Vet Pathol 2010;47:265-274",
       "20106772", "10.1177/0300985809353167",
       "tumour cells forming their own blood channels in 21 inflammatory and 20 metastatic "
       "grade III non-inflammatory canine mammary cancers", "dog", THIS_DISEASE,
       also_about=(INFLAMMATORY,)),
    _s("sorenmo2020",
       "Sorenmo K, Durham AC, Evans B, Scavello H, Stefanovski D. Vet Comp Oncol "
       "2020;18:796-803", "32441479", "10.1111/vco.12619",
       "randomised trial, 24 dogs with mammary carcinoma: perioperative desmopressin or placebo",
       "dog", THIS_DISEASE),
)}


def source(key: str) -> Source:
    try:
        return SOURCES[key]
    except KeyError:
        raise UnknownName(f"no source registered under {key!r}") from None


@dataclass(frozen=True)
class Input:
    """One number, with what it is, where it came from, and how sure the line is of it."""
    key: str
    what: str
    role: str
    grade: str
    sources: tuple[str, ...]
    # "count"       (events, n)            Jeffreys Beta posterior
    # "km"          (probability, n)       a Kaplan-Meier probability over n dogs; Beta with n as the
    #                                      effective size (censoring ignored, so slightly too narrow)
    # "median_days" (median, events)       lognormal, sigma = 1/sqrt(events)
    # "ratio_ci"    (point, lower, upper)  a hazard or risk ratio with its 95% interval, lognormal
    # "range"       (low, high)            uniform; a stated prior on a bounded unknown
    # "point"       value                  a single figure with no spread (used for definitions)
    # "direction"   "+" | "-" | "0"        supports a direction and never a number
    kind: str
    value: tuple | float | str
    applies_to: tuple[str, ...] = ("all",)
    direction: str = ""             # required for every transfer and every class assumption
    bound: str = ""                 # "floor" | "ceiling" | "" (two-sided)
    event_kind: str = ""            # required for role == HARM
    derivation: str = ""            # required for grade == DERIVED
    note: str = ""
    # Marks an input that no computation reads. An inert input may be ASSUMED; a live one may not.
    inert: bool = False
    # True when any source was read only through another paper's quotation of it. Such an input
    # must say so, and may weight a site or support a direction but may not carry a closure.
    second_hand: bool = False
    # The disease or stratum the number is ABOUT. A consumer that reads an input about anything
    # other than the covered case has to say so (`Ledger.get(..., about=...)`), which is the
    # structural form of "those were the wrong dogs".
    about: str = THIS_DISEASE

    def validate(self) -> None:
        if self.grade not in GRADES:
            raise UnknownName(f"{self.key}: grade {self.grade!r} is not one of {GRADES}")
        if self.role not in ROLES:
            raise UnknownName(f"{self.key}: role {self.role!r} is not one of {ROLES}")
        if not self.sources and self.grade not in (DERIVED, ASSUMED, CLASS_ASSUMPTION):
            raise SubjectMismatch(f"{self.key}: graded {self.grade} with no source")
        srcs = [source(k) for k in self.sources]
        if self.grade == MEASURED:
            for s in srcs:
                if s.species != "dog" or self.about not in (s.disease, *s.also_about):
                    raise SubjectMismatch(
                        f"{self.key} is graded MEASURED for {self.about!r} but its source "
                        f"{s.key!r} is about {s.species} / {s.disease}; grade it "
                        f"MEASURED_OTHER_DOGS or TRANSFERRED and state the direction")
        if any(s.read_as.startswith("secondary") for s in srcs) and not (
                self.second_hand or self.kind == "direction"):
            raise SubjectMismatch(
                f"{self.key} rests on a source read only at second hand and does not say so; set "
                f"second_hand=True (it may then weight or orient, never carry a closure)")
        if self.second_hand and self.role in (EFFICACY, HARM):
            raise SubjectMismatch(
                f"{self.key}: a second-hand figure may not be an efficacy or a harm input")
        if self.kind not in KINDS:
            raise UnknownName(f"{self.key}: kind {self.kind!r} is not one of {KINDS}")
        if self.grade == MEASURED_OTHER_DOGS:
            for s in srcs:
                if s.species != "dog":
                    raise SubjectMismatch(
                        f"{self.key} is graded MEASURED_OTHER_DOGS but {s.key!r} is {s.species}")
        if self.grade in (MEASURED_OTHER_DOGS, TRANSFERRED, CLASS_ASSUMPTION) \
                and not self.direction:
            raise SubjectMismatch(
                f"{self.key}: a {self.grade} input must say which way the gap pushes the number")
        if self.grade == DERIVED and not self.derivation:
            raise SubjectMismatch(f"{self.key}: DERIVED with no derivation written beside it")
        if self.grade == ASSUMED and not self.inert:
            raise SubjectMismatch(
                f"{self.key}: an ASSUMED input may exist only as an inert placeholder")
        if self.role == HARM and self.event_kind not in EVENT_KINDS:
            raise SubjectMismatch(
                f"{self.key}: a harm input must declare its event kind, one of {EVENT_KINDS}; "
                f"got {self.event_kind!r}")
        if self.bound not in ("", "floor", "ceiling"):
            raise UnknownName(f"{self.key}: bound {self.bound!r}")
        if self.kind == "count":
            ev, n = self.value
            if not (0 <= ev <= n and n > 0):
                raise ValueError(f"{self.key}: impossible count {self.value}")
        if self.kind == "km":
            p_, n = self.value
            if not (0.0 <= p_ <= 1.0 and n > 0):
                raise ValueError(f"{self.key}: impossible Kaplan-Meier input {self.value}")
        if self.kind == "ratio_ci":
            pt, lo, hi = self.value
            if not (0 < lo <= pt <= hi):
                raise ValueError(f"{self.key}: impossible ratio interval {self.value}")
        if self.kind == "direction" and self.value not in ("+", "-", "0"):
            raise ValueError(f"{self.key}: a direction is '+', '-' or '0', got {self.value!r}")

    # ------------------------------------------------------------------ sampling at the grade
    def central(self) -> float:
        if self.kind == "direction":
            raise SubjectMismatch(f"{self.key} supports a direction only; it has no number")
        if self.kind == "count":
            ev, n = self.value
            return (ev + 0.5) / (n + 1.0)           # Jeffreys posterior mean
        if self.kind == "km":
            return float(self.value[0])
        if self.kind == "range":
            lo, hi = self.value
            return 0.5 * (lo + hi)
        if self.kind in ("median_days", "ratio_ci"):
            return float(self.value[0])
        return float(self.value)

    def _raw(self, rng: np.random.Generator, n: int) -> np.ndarray:
        if self.kind == "direction":
            raise SubjectMismatch(f"{self.key} supports a direction only; it cannot be drawn")
        if self.kind == "count":
            ev, tot = self.value
            return rng.beta(ev + 0.5, tot - ev + 0.5, n)      # Jeffreys
        if self.kind == "km":
            p_, tot = self.value
            return rng.beta(p_ * tot + 0.5, (1.0 - p_) * tot + 0.5, n)
        if self.kind == "range":
            lo, hi = self.value
            return rng.uniform(lo, hi, n)
        if self.kind == "median_days":
            med, events = self.value
            return med * np.exp(rng.normal(0.0, 1.0 / np.sqrt(max(events, 1)), n))
        if self.kind == "ratio_ci":
            pt, lo, hi = self.value
            sigma = (np.log(hi) - np.log(lo)) / (2 * 1.959964)
            return np.exp(rng.normal(np.log(pt), sigma, n))
        return np.full(n, float(self.value))

    def draw(self, rng: np.random.Generator, n: int) -> np.ndarray:
        """Posterior draws of this input AT ITS GRADE. See the module docstring."""
        x = self._raw(rng, n)
        if self.role == EFFICACY and self.grade in TRANSFER_DISCOUNT:
            lo, hi = TRANSFER_DISCOUNT[self.grade]
            d = rng.uniform(lo, hi, n)
            if self.kind == "ratio_ci":
                # A hazard ratio is a benefit when it is BELOW one, so "multiply by a discount"
                # would make a transferred benefit larger. Shrink the log-ratio toward zero
                # instead: the transferred effect keeps a fraction d of its size.
                x = np.exp(np.log(x) * d)
            else:
                x = x * d
        elif self.role == HARM and self.grade in TRANSFER_INFLATION:
            lo, hi = TRANSFER_INFLATION[self.grade]
            x = np.clip(x * rng.uniform(lo, hi, n), 0.0, 1.0)
        return x


class Ledger:
    """Every input this line uses. A model function gets a number ONLY through `get`."""

    def __init__(self) -> None:
        self._inputs: dict[str, Input] = {}
        self._read: dict[str, set[str]] = {}

    def add(self, *inputs: Input) -> None:
        for i in inputs:
            if i.key in self._inputs:
                raise UnknownName(f"input {i.key!r} declared twice")
            i.validate()
            self._inputs[i.key] = i

    def get(self, key: str, consumer: str, about: str = THIS_DISEASE) -> Input:
        """Return an input and record WHO read it, so an unread input and an unknown name are
        both findable. The consumer states which disease or stratum it wants a number ABOUT; an
        input about something else raises rather than being read as if it were about the case."""
        if key not in self._inputs:
            raise UnknownName(f"no input registered under {key!r} (asked for by {consumer})")
        i = self._inputs[key]
        if i.about != about:
            raise SubjectMismatch(
                f"{consumer} asked for {key!r} as a figure about {about!r}, but it is about "
                f"{i.about!r}; read it with about={i.about!r} and carry it as a transfer")
        self._read.setdefault(key, set()).add(consumer)
        return i

    def keys(self) -> tuple[str, ...]:
        return tuple(self._inputs)

    def all(self) -> tuple[Input, ...]:
        return tuple(self._inputs.values())

    def consumers(self) -> dict[str, tuple[str, ...]]:
        return {k: tuple(sorted(v)) for k, v in self._read.items()}

    def regraded(self, key: str, grade: str, direction: str = "re-graded for a sensitivity test"):
        """A copy of the ledger with one input re-graded. Used by the test that a grade changes a
        number: if the outputs are byte-identical after this, the grade is decoration."""
        out = Ledger()
        for k, i in self._inputs.items():
            if k == key:
                i = Input(**{**i.__dict__, "grade": grade,
                             "direction": i.direction or direction})
            out._inputs[k] = i
        return out


LEDGER = Ledger()


def tally() -> dict:
    """How many inputs sit at each grade and how many sources are in each language. A tally is
    not an audit: `mammary_audit` does the checking."""
    by_grade: dict[str, int] = {g: 0 for g in GRADES}
    for i in LEDGER.all():
        by_grade[i.grade] += 1
    by_lang: dict[str, int] = {}
    for s in SOURCES.values():
        by_lang[s.language] = by_lang.get(s.language, 0) + 1
    second_hand = tuple(s.key for s in SOURCES.values() if s.read_as.startswith("secondary"))
    return {"inputs": len(LEDGER.all()), "by_grade": by_grade, "sources": len(SOURCES),
            "sources_by_language": by_lang, "sources_read_at_second_hand": second_hand}
