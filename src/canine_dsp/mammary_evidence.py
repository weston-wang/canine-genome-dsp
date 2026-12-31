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


class SupersededInput(ValueError):
    """Raised when a consumer reads an input that is kept for the record only.

    The ledger refuses rather than serving it. An input is marked inert when something replaced it
    and the old figure would be wrong if read -- keeping it visible is the record's job, and
    refusing to serve it is what stops the record becoming a trap.
    """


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

    # =============================================================================================
    # TREATMENT. Added by the closing work. Every kill rate and every harm rate the catalogue
    # carries is traced to one of these, and the grade says which kind of thing it is.
    # ---------------------------------------------------------------- treated, this disease, dogs
    _s("tran2016",
       "Tran CM, Moore AS, Frimberger AE. Vet Comp Oncol 2016;14:252-262",
       "24735412", "10.1111/vco.12092",
       "94 bitches, mammary carcinoma: surgery alone (58) or with chemotherapy (36); survival by "
       "margin completeness, lymphatic invasion and ulceration", "dog", THIS_DISEASE),
    _s("simon2006",
       "Simon D, Schoenrock D, Baumgartner W, Nolte I. J Vet Intern Med 2006;20:1184-1190",
       "17063714", "10.1892/0891-6640(2006)20[1184:patimm]2.0.co;2",
       "31 bitches, malignant mammary tumours: surgery alone (19) or with adjuvant doxorubicin or "
       "docetaxel (12)", "dog", THIS_DISEASE),
    _s("karayannopoulou2001",
       "Karayannopoulou M, Kaldrymidou E, Constantinidis TC, Dessiris A. J Vet Med A 2001;48:85-96",
       "11315572", "10.1046/j.1439-0442.2001.00336.x",
       "16 bitches, WHO stage III malignant mammary tumours: surgery alone (8) or with adjuvant "
       "5-fluorouracil and cyclophosphamide (8); 6 of the 16 were carcinosarcomas",
       "dog", THIS_DISEASE),
    _s("lavalle2012",
       "Lavalle GE, De Campos CB, Bertagnolli AC, Cassali GD. In Vivo 2012;26:375-379",
       "22523289", None,
       "29 bitches, advanced-stage mammary tumours: surgery alone (7, owners declined adjuvant) "
       "or with carboplatin, carboplatin plus piroxicam, or carboplatin plus firocoxib; includes "
       "5 carcinosarcomas and 1 anaplastic carcinoma",
       "dog", THIS_DISEASE, read_as="full text (iv.iiarjournals.org)"),
    _s("arenas2016",
       "Arenas C, Pena L, Granados-Soler JL, Perez-Alenza MD. Vet Rec 2016;179:125",
       "27377395", "10.1136/vr.103398",
       "28 bitches, highly malignant mammary carcinoma: adjuvant mitoxantrone (8), firocoxib (7) "
       "or neither (13, owners declined)", "dog", THIS_DISEASE),
    _s("marconato2008",
       "Marconato L, Lorenzo RM, Abramo F, Ratto A, Zini E. Vet Comp Oncol 2008;6:90-101",
       "19178668", "10.1111/j.1476-5829.2007.00143.x",
       "19 bitches with stage IV-V mammary carcinoma: surgery alone (9) or with adjuvant "
       "gemcitabine (10)", "dog", METASTATIC, also_about=(THIS_DISEASE,)),
    _s("kluthcovsky2024",
       "Kluthcovsky LC, Jennifer M, Merisio TM, et al. J Vet Med Sci 2024;86:677-683",
       "38692860", "10.1292/jvms.23-0393",
       "19 bitches with mammary gland tumours given oral sodium dichloroacetate 10 mg/kg every 12 h "
       "for 15 days before mastectomy; tumour volume mean 33.3 cm3 (range 1.7-107.8), no abdominal "
       "metastasis, 1 of 8 evaluated nodes positive, 2 with possible lung nodules. NOTE: the Methods "
       "section says 25 animals while the rest of the paper reports 19",
       "dog", THIS_DISEASE, language="en", read_as="full text (PMC11187584)"),
    _s("qiu2014",
       "Qiu F, Chen YR, Liu X, et al. Sci Signal 2014;7:ra31",
       "24692592", "10.1126/scisignal.2004761",
       "149 random human breast cancer biosamples scored for argininosuccinate synthetase 1 (ASS1) "
       "abundance, plus ASS1-deficient breast cancer lines and xenografts exposed to pegylated "
       "arginine deiminase (ADI-PEG20) or arginine-free medium",
       "human", "breast carcinoma", language="en", read_as="abstract via PubMed"),
    _s("chu2021",
       "Chu CY, Lee YC, Hsieh CH, et al. Theranostics 2021;11:3624-3641",
       "33664852", "10.7150/thno.51795",
       "independently derived ADI-PEG20-resistant clones of human breast (MDA-MB-231, BT-549) and "
       "prostate lines, with genome-wide CRISPR/Cas9 knockout screening and RNA-seq to identify "
       "the resistance factors",
       "human", "breast carcinoma", language="en", read_as="abstract via PubMed"),
    _s("cheng2018",
       "Cheng CT, Qi Y, Wang YC, et al. Commun Biol 2018;1:178",
       "30393775", "10.1038/s42003-018-0178-4",
       "mechanism of arginine-starvation killing in ASS1-deficient cells (asparagine synthetase "
       "induction, aspartate exhaustion, mitochondrial dysfunction), with dietary arginine "
       "restriction in an ASS1-deficient breast cancer xenograft",
       "human", "breast carcinoma", language="en", read_as="abstract via PubMed"),
    _s("valdivia2023",
       "Valdivia G, Alonso-Miguel D, Perez-Alenza MD, et al. Cells 2023;12:2241",
       "37759464", "10.3390/cells12182241",
       "11 bitches, canine mammary cancer, prospective open-label neoadjuvant intratumoral empty "
       "cowpea mosaic virus (0.2 mg per injection, two injections, surgery on days 12-17); tumour "
       "volume measured weekly as 0.5 x long axis x short axis squared; no control arm",
       "dog", THIS_DISEASE, language="en", read_as="full text (PMC10527658)"),
    _s("sergent2024",
       "Sergent P, Pinto-Cardenas JC, Arreguin Carrillo AJ, et al. Cells 2024;13:1478",
       "39273048", "10.3390/cells13171478",
       "9 bitches, canine mammary cancer, neoadjuvant intratumoral anti-canine PD-1 alone (3) or "
       "with cowpea mosaic virus (3), plus 3 not candidates for surgery treated up to 11 weeks; "
       "includes two dogs with measured lung metastases followed to day 254",
       "dog", THIS_DISEASE, language="en", read_as="full text (PMC11394642)"),
    _s("finocchiaro2018",
       "Finocchiaro LME, Fondello C, Gil-Cardeza ML, et al. Vet Sci 2018;5:70",
       "30081470", "10.3390/vetsci5030070",
       "36 bitches, mammary carcinoma, surgery then lipoplex suicide-gene and interferon-beta "
       "gene transfer into the tumour bed followed by a cytokine-gene-adjuvanted autologous "
       "vaccine; single arm against a historical control",
       "dog", THIS_DISEASE, language="en", read_as="full text (PMC6164682)"),
    _s("bird2019",
       "Bird RC, Smith BF, Dominguez JM, et al. J Vet Sci 2019;20:e48",
       "31565891", "10.4142/jvs.2019.20.e48",
       "dendritic-cell / allogeneic tumour-cell fusion vaccine with CpG and gemcitabine after "
       "surgery for canine mammary carcinoma, against an unvaccinated control group",
       "dog", THIS_DISEASE,
       read_as="abstract (PubMed); the full text could not be fetched (rate limit), so no group "
               "size is carried from it"),
    _s("hermo2011",
       "Hermo GA, Torres P, Ripoll GV, et al. J Am Anim Hosp Assoc 2011;47:21-27",
       "21164169", "10.5326/JAAHA-MS-5509",
       "28 intact bitches with stage III-IV mammary carcinoma randomised to perioperative "
       "desmopressin (18) or saline (10)", "dog", THIS_DISEASE),
    _s("decampos2018",
       "de Campos CB, Lavalle GE, Monteiro LN, et al. In Vivo 2018;32:1659-1666",
       "30348731", "10.21873/invivo.11429",
       "58 bitches, malignant mammary neoplasms: surgery, surgery with chemotherapy, and either "
       "thalidomide or metronomic chemotherapy added to both", "dog", THIS_DISEASE),
    _s("kim2026lapatinib",
       "Kim D, Kim D, Kim KW, et al. J Vet Intern Med 2026;40(6):aalag301",
       "43118148", "10.1093/jvimsj/aalag301",
       "15 dogs with stage IV-V mammary carcinoma treated with lapatinib, 5 of them the "
       "inflammatory form; survival by HER2 status", "dog", METASTATIC,
       language="en (Korean centres)", also_about=(INFLAMMATORY,)),
    _s("rossi2018",
       "Rossi F, Sabattini S, Vascellari M, Marconato L. Vet Comp Oncol 2018;16:497-504",
       "29806156", "10.1111/vco.12407",
       "18 dogs with inflammatory mammary carcinoma given toceranib, thalidomide and piroxicam, "
       "4 of them also hypofractionated radiation", "dog", INFLAMMATORY),
    _s("garciadelavirgen2024",
       "Garcia-de la Virgen M, Del Portillo Miguel I, Maiques E, et al. Vet Sci 2024;11:430",
       "39330809", "10.3390/vetsci11090430",
       "15 dogs with measurable inflammatory mammary carcinoma given toceranib and carprofen",
       "dog", INFLAMMATORY, language="en (Spanish centre)"),
    _s("barbieri2015",
       "Barbieri F, Thellung S, Ratto A, et al. BMC Cancer 2015;15:228",
       "25884842", "10.1186/s12885-015-1235-8",
       "stem-like cells cultured from primary canine mammary carcinomas: resistant to "
       "doxorubicin, sensitive to metformin in vitro and in immunodeficient mice",
       "in vitro (canine cells) and mouse", THIS_DISEASE),
    _s("leisfilho2021",
       "Leis-Filho AF, de Faria Lainetti P, Emiko Kobayashi P, et al. Pharmaceutics 2021;13:897",
       "34204236", "10.3390/pharmaceutics13060897",
       "lapatinib on four primary and two paired metastatic canine mammary carcinoma cell "
       "cultures: inhibitory concentration by HER2 expression",
       "in vitro (canine cells)", THIS_DISEASE),
    _s("araujo2016",
       "Araujo MR, Campos LC, Damasceno KA, et al. Res Vet Sci 2016;106:121-130",
       "27234549", "10.1016/j.rvsc.2016.03.020",
       "HER-2, EGFR, COX-2 and Ki67 in 83 canine mammary carcinomas and 25 paired node "
       "metastases, against survival", "dog", THIS_DISEASE),

    # ------------------------------------------------- harm and dose, dogs, other tumour types
    _s("wouda2018",
       "Wouda RM, Hocker SE, Higginbotham ML. Vet Comp Oncol 2018;16:E52-E60",
       "28799187", "10.1111/vco.12332",
       "phase I dose-finding study of carboplatin with toceranib in 11 tumour-bearing dogs: "
       "maximum tolerated doses and the dose-limiting toxicity", "dog", "mixed solid tumours"),
    _s("frimberger2016",
       "Frimberger AE, Moore AS, Schrempp DR, et al. J Am Anim Hosp Assoc 2016;52:149-156",
       "27008320", "10.5326/JAAHA-MS-6315",
       "38 dogs with osteosarcoma on an accelerated doxorubicin and carboplatin protocol: "
       "hospitalisation and treatment-related death", "dog", "appendicular osteosarcoma"),
    _s("vidal2021",
       "Vidal P, Pollard RE, Griffin L, et al. Front Vet Sci 2021;8:647846",
       "34277751", "10.3389/fvets.2021.647846",
       "acute kidney injury after zoledronate in 44 dogs", "dog", "mixed, bone-directed therapy"),
    _s("autefage2011",
       "Autefage A, Palissier FM, Asimus E, Pepin-Richard C. Vet Rec 2011;168:617",
       "21642297", "10.1136/vr.d1456",
       "firocoxib 5 mg/kg daily for 52 weeks in 39 dogs with osteoarthritis: withdrawal for "
       "gastrointestinal side effects", "dog", "osteoarthritis"),
    _s("yamazaki2020",
       "Yamazaki H, Tanaka T, Mie K, et al. J Vet Intern Med 2020;34:1272-1281",
       "32277529", "10.1111/jvim.15768",
       "randomised trial of adjuvant toceranib after surgery in 42 dogs with solid tumours: "
       "time to progression and adverse events", "dog", "mixed solid tumours"),
    _s("maekawa2021",
       "Maekawa N, Konnai S, Nishimura M, et al. NPJ Precis Oncol 2021;5:10",
       "33580183", "10.1038/s41698-021-00147-6",
       "canine chimeric anti-PD-L1 antibody in 29 dogs with pulmonary metastatic oral malignant "
       "melanoma: survival against a historical control and treatment-related adverse events",
       "dog", "oral malignant melanoma", language="en (Japanese centres)"),
    _s("igase2020",
       "Igase M, Nemoto Y, Itamoto K, et al. Sci Rep 2020;10:18311",
       "33110170", "10.1038/s41598-020-75533-4",
       "pilot study of a caninised anti-PD-1 antibody in dogs with advanced spontaneous cancers: "
       "safety and response", "dog", "mixed advanced cancers", language="en (Japanese centres)"),
    _s("willcox2012",
       "Willcox JL, Pruitt A, Suter SE. J Vet Intern Med 2012;26:1155-1163",
       "22882500", "10.1111/j.1939-1676.2012.00980.x",
       "autologous peripheral-blood haematopoietic cell transplantation in 24 dogs with B-cell "
       "lymphoma after 10 Gy total body irradiation: engraftment, in-hospital death and survival",
       "dog", "B-cell lymphoma"),
    _s("warry2014",
       "Warry EE, Willcox JL, Suter SE. J Vet Intern Med 2014;28:529-537",
       "24467413", "10.1111/jvim.12302",
       "autologous peripheral-blood haematopoietic cell transplantation in 15 dogs with T-cell "
       "lymphoma: engraftment, in-hospital death and survival", "dog", "T-cell lymphoma"),
    _s("pedrazzoli2015",
       "Pedrazzoli P, Martino M, Delfanti S, et al. J Natl Cancer Inst Monogr 2015;2015:70-75",
       "26063892", "10.1093/jncimonographs/lgv010",
       "EBMT Solid Tumor Working Party review of high-dose chemotherapy with autologous stem-cell "
       "support in high-risk primary breast cancer, including a meta-analysis of individual data "
       "from 15 randomised studies", "human", "early breast cancer"),
    _s("brodbelt2008",
       "Brodbelt DC, Blissitt KJ, Hammond RA, et al. Vet Anaesth Analg 2008;35:365-373",
       "18466167", "10.1111/j.1467-2995.2008.00397.x",
       "98,036 anaesthetised dogs: risk of anaesthetic-related death within 48 hours, separately "
       "for healthy (ASA 1-2) and sick (ASA 3-5) animals", "dog", "any surgical procedure"),
    _s("brodbelt2008b",
       "Brodbelt DC, Pfeiffer DU, Young LE, Wood JLN. J Am Vet Med Assoc 2008;233:1096-1104",
       "18828720", "10.2460/javma.233.7.1096",
       "case-control study of 148 anaesthetic-related deaths in dogs: which factors raise the "
       "odds", "dog", "any surgical procedure"),

    # --------------------------------------------------------------------- human, for transfers
    _s("weiskopf2016",
       "Weiskopf K, Anderson KL, Ito D, et al. Cancer Immunol Res 2016;4:1072-1087",
       "27856424", "10.1158/2326-6066.CIR-16-0105",
       "the canine CD47/SIRP-alpha axis: conserved biochemically and functionally, engineered "
       "high-affinity SIRP-alpha variants antagonise canine CD47 and drive phagocytosis of canine "
       "cancer cells in vitro; Fc fusions single-agent active, and curative in 100% of mice, in a "
       "MOUSE XENOGRAFT of canine lymphoma when combined with a canine anti-CD20 antibody",
       "dog molecule, mouse host", "canine diffuse large B-cell lymphoma"),
    _s("lee2025cd47",
       "Lee JW, Lee D, Shin KJ, Son KH, Cho JY. Sci Rep 2025;15:23404",
       "40603956", "10.1038/s41598-025-06296-z",
       "chromatin accessibility in peripheral blood mononuclear cells of dogs with mammary "
       "tumours (Seoul National University): CEBPD-bound peaks raise CD47 and MAP4K4 "
       "transcription IN MONOCYTES, not on the tumour cell",
       "dog", THIS_DISEASE),
    _s("abadie2018",
       "Abadie J, Nguyen F, Loussouarn D, et al. Breast Cancer Res Treat 2018;167:459-468",
       "29063312", "10.1007/s10549-017-4542-8",
       "350 bitches with invasive mammary carcinoma and 2-year follow-up, immunophenotyped to the "
       "human classifications: NO HER2-overexpressing tumour (3+ score) in the whole cohort; "
       "triple-negative 76%",
       "dog", THIS_DISEASE),
    _s("jaillardon2015",
       "Jaillardon L, Abadie J, Godard T, et al. BMC Cancer 2015;15:664",
       "26449867", "10.1186/s12885-015-1670-6",
       "150 bitches with canine mammary carcinoma and 2-year follow-up: IGF1R overexpressed "
       "(3+ score) in 41%, of which 76% triple-negative; associated with shorter survival",
       "dog", THIS_DISEASE),
    _s("oberkampf2023",
       "Oberkampf F, Gutierrez M, Trabelsi Grati O, et al. Neuro Oncol 2023;25:365-374",
       "35868630", "10.1093/neuonc/noac180",
       "phase II of INTRATHECAL trastuzumab 150 mg weekly in 19 patients with HER2-positive "
       "breast cancer and leptomeningeal metastasis: 14 of 19 free of neurological progression at "
       "8 weeks, median leptomeningeal progression-free survival 5.9 months, no toxicity above "
       "grade 3",
       "human", "HER2-positive breast cancer with leptomeningeal metastasis"),
    _s("lee2017itchemo",
       "Lee YC, Hsieh CC, Chuang JP, Li CY. Curr Probl Cancer 2017;41:355-370",
       "28779849", "10.1016/j.currproblcancer.2017.07.001",
       "pooled analysis of 34 patients from 32 studies of leptomeningeal breast cancer, "
       "EXCLUDING intrathecal trastuzumab: intrathecal CHEMOTHERAPY was not associated with "
       "overall survival; only an imaging response was",
       "human", "breast cancer with leptomeningeal metastasis"),
    _s("ebctcg2015bis",
       "Early Breast Cancer Trialists' Collaborative Group. Lancet 2015;386:1353-1361",
       "26211824", "10.1016/S0140-6736(15)60908-4",
       "individual data for 18,766 women in randomised trials of adjuvant bisphosphonates in "
       "early breast cancer: recurrence by site and by menopausal status", "human",
       "early breast cancer"),
    _s("ebctcg2012chemo",
       "Early Breast Cancer Trialists' Collaborative Group. Lancet 2012;379:432-444",
       "22152853", "10.1016/S0140-6736(11)61625-5",
       "individual data for about 100,000 women in 123 randomised trials of adjuvant "
       "polychemotherapy for early breast cancer: breast cancer mortality rate ratios, and "
       "whether the proportional reduction varies by stratum", "human", "early breast cancer"),
    _s("morikawa2015",
       "Morikawa A, Peereboom DM, Thorsheim HR, et al. Neuro Oncol 2015;17:289-295",
       "25015089", "10.1093/neuonc/nou141",
       "drug concentrations measured in SURGICALLY RESECTED brain metastases of breast cancer: "
       "lapatinib in 4 patients and capecitabine with its metabolites in 8, against paired serum",
       "human", "breast cancer brain metastasis"),
    _s("riccardi1992",
       "Riccardi R, Riccardi A, Di Rocco C, et al. Cancer Chemother Pharmacol 1992;30:21-24",
       "1586976", "10.1007/BF00686480",
       "free carboplatin in cerebrospinal fluid and plasma in 5 children with brain tumours, all "
       "of them carrying a ventricular-peritoneal shunt and four operated weeks before",
       "human", "childhood brain tumour"),
    _s("jacobs2005",
       "Jacobs SS, Fox E, Dennie C, et al. Clin Cancer Res 2005;11:1669-1674",
       "15746072", "10.1158/1078-0432.CCR-04-1807",
       "cerebrospinal-fluid penetration of oxaliplatin, cisplatin and carboplatin in nonhuman "
       "primates with an intact barrier, separating active drug from inert platinum",
       "nonhuman primate", "none (pharmacokinetics in healthy animals)"),
    _s("ebctcg2014pmrt",
       "EBCTCG (McGale P, Taylor C, Correa C, et al). Lancet 2014;383:2127-2135",
       "24656685", "10.1016/S0140-6736(14)60488-8",
       "individual data for 8,135 women in 22 randomised trials of radiotherapy after mastectomy "
       "and axillary dissection: recurrence and breast cancer mortality by number of positive "
       "nodes", "human", "early breast cancer"),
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
    # For a HARM rate: how many days the published rate already covers. The toxicity engine
    # compounds a per-cycle rate over the course; a rate that already covers a year must not be
    # compounded over thirteen cycles of itself. 0 means "per 28-day cycle", the default.
    period_days: int = 0
    event_kind: str = ""            # required for role == HARM
    derivation: str = ""            # required for grade == DERIVED
    note: str = ""
    # Marks an input that no computation reads. An inert input may be ASSUMED; a live one may not.
    #
    # THE FLAG NOW REFUSES, AND IT DID NOT USED TO. An audit of every field found this one carried
    # by nothing and read by nothing -- a marker for inertness that was itself inert. What made it
    # worth wiring rather than deleting was finding a real case for it: a growth rate that five
    # per-stratum inputs replaced was still sitting in the ledger under the most obvious name,
    # read by nothing, with a range that disagrees with the early strata by up to twenty-five-fold.
    # Deleting it would lose the record of what was used and why; leaving it live is a trap for the
    # next consumer that reaches for the obvious name. So the ledger REFUSES to serve it.
    inert: bool = False
    #: What to read instead. Required when `inert` is set, so the refusal can say where to go.
    superseded_by: str = ""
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
        if self.inert and not self.superseded_by:
            raise ValueError(
                f"{self.key}: an inert input must say what replaced it, or the refusal it causes "
                f"cannot tell the next reader where to go")
        if self.grade == ASSUMED and not self.inert:
            raise SubjectMismatch(
                f"{self.key}: an ASSUMED input may exist only as an inert placeholder")
        if self.role == HARM and self.event_kind not in EVENT_KINDS:
            raise SubjectMismatch(
                f"{self.key}: a harm input must declare its event kind, one of {EVENT_KINDS}; "
                f"got {self.event_kind!r}")
        if self.counts_dogs_over_a_trial() and not self.period_days:
            raise ValueError(
                f"{self.key}: every counted harm must DECLARE the exposure its figure covers. "
                f"Pass period_days=28 if it really is a per-cycle rate, or the trial's own "
                f"duration if it is a share of dogs over a course. Leaving it to a default is how "
                f"a whole-course proportion gets compounded over its own cycles; an earlier "
                f"version of this check guessed from the wording, which is not a unit.")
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
        """The central estimate, WITH the bound applied.

        A bound that binds in the drawn path and not in the central one is a bound that binds in
        whichever path the reader does not look at. The same halving is applied here, so the
        verdict at the central estimate and the sweep around it cannot disagree about whether a
        figure is a ceiling.
        """
        x = self._central_raw()
        return 0.5 * x if self.bound_is_optimistic() else x

    def _central_raw(self) -> float:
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

    def counts_dogs_over_a_trial(self) -> bool:
        """Does this row have to declare the exposure its figure covers?

        THE UNIT IS IN THE DENOMINATOR AND IT IS EASY TO MISS. "Share of dogs with a grade 3 event"
        in a 15-dog trial is a WHOLE-COURSE figure; the toxicity engine compounds a per-cycle rate
        across the course, so such a figure raised to the thirteenth power is the same trial
        counted thirteen times. This line found one instance of that and fixed it as a one-off; a
        sibling line found it in 13 of its 16 harm-bearing agents, so it is now an assertion on
        every row rather than a repair of one.
        """
        return self.role == HARM and self.kind == "count"

    def bound_is_optimistic(self) -> bool:
        """True when taking this input AT its bound flatters the programme.

        A bound is a one-sided statement and the side matters. A CEILING on a benefit (an efficacy
        or an access figure) says the truth is at most this, so drawing across the whole range and
        using the result as an expected value credits the programme with the best case it could
        not exceed. That is the shape this module's docstring calls dangerous and it is the shape
        this project has recorded as a defect class of its own: a figure labelled a bound, used as
        an expected value. A FLOOR on a benefit is the opposite and needs no correction -- using
        the floor already understates the benefit.

        A floor on a HARM or an OCCUPANCY also flatters the programme, but it cannot be corrected
        the same way: there is no upper limit to inflate towards. Those are reported by
        `bounds_not_corrected()` instead of being silently left alone.
        """
        return self.bound == "ceiling" and self.role in (EFFICACY, ACCESS)

    def draw(self, rng: np.random.Generator, n: int) -> np.ndarray:
        """Posterior draws of this input AT ITS GRADE. See the module docstring."""
        x = self._raw(rng, n)
        if self.bound_is_optimistic():
            # The truth lies at or below the bound and nothing in the record says where. A uniform
            # prior under the drawn bound is the plainest statement of that, and it is the one the
            # standing instruction asks for: a prior with its mass below the flagged value. It
            # halves the central estimate, which is the cost of having labelled it a ceiling.
            x = x * rng.uniform(0.0, 1.0, n)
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


def bounds_not_corrected(ledger: "Ledger") -> tuple[dict, ...]:
    """Inputs whose bound flatters the programme and CANNOT be corrected by a prior under it.

    A floor on a harm or an occupancy says the truth is at least this, and there is no ceiling to
    put a prior below. Rather than leave that invisible, every such input is listed here with the
    code path that reads it, so the question "is it load-bearing" is answerable instead of implied.
    """
    out = []
    for k, i in ledger._inputs.items():
        if i.bound == "floor" and i.role in (HARM, OCCUPANCY):
            out.append({"input": k, "bound": i.bound, "role": i.role,
                        "read by": tuple(sorted(ledger._read.get(k, ()))) or ("nothing yet",),
                        "why it cannot be corrected": "a floor has no upper limit to put a prior "
                                                      "below; inflating it would need a number "
                                                      "the record does not have"})
    return tuple(out)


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
        if i.inert:
            raise SupersededInput(
                f"{consumer} asked for {key!r}, which is marked inert: it is kept for the record "
                f"and no computation may read it. {i.superseded_by or 'See its note for what '
                'replaced it.'}")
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
