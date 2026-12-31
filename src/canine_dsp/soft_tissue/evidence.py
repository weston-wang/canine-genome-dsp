"""Every source and every figure the Soft tissue line uses, with the subject of each.

Two rules are made executable here rather than left as habits.

1. A figure carries the ENTITY its source studied. `consume()` raises when a figure measured in
   one tissue type, one anatomical entity or another tumour is used to stand for something else,
   unless it is declared a TRANSFER with the direction of its error stated.
2. A figure enters the computation AT ITS GRADE. A measured count is drawn from its own sampling
   distribution; a transfer flagged as an upper bound is drawn with its mass below the flagged
   value; a bounded unknown is drawn from its stated prior. Flipping a grade moves a number.

Citations are by PubMed id and DOI. Titles are deliberately not reproduced.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

# ---------------------------------------------------------------------------------------------
# Entities. GROUP is what the line covers (see scope.py). The rest are single tissue types
# inside the group, entities outside it, or other populations.
# ---------------------------------------------------------------------------------------------
GROUP = "group: skin and subcutis of trunk and limbs, pooled tissue types"
VESSEL_WALL = "vessel-wall type"
MUCINOUS = "mucinous type"
FAT = "fat type"
FIBROUS = "fibrous type"
NERVE_SHEATH_LIMB = "nerve-sheath type, limb or skin"
NERVE_TRUNK = "nerve-sheath tumour of plexus, root or cranial nerve"
ORAL = "oral cavity"
JOINT = "joint lining"
VISCERAL = "abdominal viscera"
RETROPERITONEAL = "retroperitoneum"
BONE_FORMING = "bone-forming tumour outside the skeleton"
GROUP_WITH_VISCERAL = "grade III tumours of the group and of the abdominal viscera together"
MIXED_TUMOURS = "mixed solid tumours"
OTHER_TUMOUR = "a different tumour"
ALL_DOGS = "dogs in general"
HUMAN_SAME_GROUP = "the same group in people"

IN_GROUP_TYPES = (VESSEL_WALL, MUCINOUS, FAT, FIBROUS, NERVE_SHEATH_LIMB)
OUTSIDE_GROUP = (NERVE_TRUNK, ORAL, JOINT, VISCERAL, RETROPERITONEAL, BONE_FORMING)

# Grades of evidence. The grade is consumed by `Figure.draw`, so it is never decoration.
MEASURED = "MEASURED in this entity in dogs"
TRANSFER = "TRANSFER from another entity, tumour or species"
DERIVED = "DERIVED from measured figures by a stated calculation"
PRIOR = "PRIOR on a bounded unknown"
CLASS = "CLASS ASSUMPTION: drug class at its maximum tolerated dose"
GRADES = (MEASURED, TRANSFER, DERIVED, PRIOR, CLASS)

UPPER_BOUND = "the true value here is at or below this figure"
LOWER_BOUND = "the true value here is at or above this figure"
EITHER_WAY = "direction not known; carried wider"
DIRECTIONS = (UPPER_BOUND, LOWER_BOUND, EITHER_WAY)


class UnknownSource(KeyError):
    """A figure cites a source key that is not in SOURCES."""


class UnknownFigure(KeyError):
    """A figure name that is not in FIGURES was asked for."""


class FigureStandsForAnotherEntity(ValueError):
    """A figure measured in one entity was consumed for a different one without a declared transfer."""


class UngradedFigure(ValueError):
    """A figure with a grade or direction outside the declared vocabulary."""


@dataclass(frozen=True)
class Source:
    key: str
    pmid: str | None
    doi: str | None
    year: int
    entity: str
    species: str
    setting: str
    n: int | None
    where: str = ""
    url: str | None = None

    def cite(self) -> str:
        bits = []
        if self.pmid:
            bits.append(f"PMID {self.pmid}")
        if self.doi:
            bits.append(f"doi:{self.doi}")
        if self.url and not self.doi:
            bits.append(self.url)
        return ", ".join(bits) or self.key


def _s(key, pmid, doi, year, entity, setting, n, species="dog", where="", url=None) -> Source:
    return Source(key, pmid, doi, year, entity, species, setting, n, where, url)


_SOURCE_LIST = [
    # --- natural history of the group ---------------------------------------------------------
    _s("kuntz1997", "9364229", None, 1997, GROUP, "referral, surgery alone", 75, where="USA"),
    _s("dennis2011", "21139143", "10.1177/0300985810388820", 2011, GROUP, "review and grading consensus", None),
    _s("mcsporran2009", "19429989", "10.1354/vp.08-VP-0277-M-FL", 2009, GROUP, "first-opinion laboratory series", 236, where="New Zealand"),
    _s("bray2014", "24724565", "10.1111/j.1532-950X.2014.12185.x", 2014, GROUP, "first-opinion", 350, where="Australasia"),
    _s("chase2009", "19814769", "10.1111/j.1748-5827.2009.00809.x", 2009, GROUP, "first-opinion", 104, where="UK"),
    _s("milovancev2020", "31044443", "10.1111/vsu.13225", 2020, GROUP, "prospective, planned wide excision", 19, where="USA"),
    _s("milovancev2018", "29064583", "10.1111/vsu.12731", 2018, GROUP, "margin shrinkage measurement", None, where="USA"),
    _s("bacon2007", "17302554", "10.2460/javma.230.4.548", 2007, GROUP, "referral, re-excision of the scar", 41, where="UK"),
    _s("stefanello2008", "18986313", "10.1111/j.1532-950X.2008.00408.x", 2008, GROUP, "low grade, at or below elbow and stifle, marginal excision", 35, where="Italy"),
    _s("bakergabb2003", "15080482", "10.1111/j.1751-0813.2003.tb14601.x", 2003, GROUP, "referral surgery", 54, where="Australia"),
    _s("davis2023", "36751015", "10.1111/avj.13232", 2023, GROUP, "large low and intermediate grade, surgery", 39, where="Australia"),
    _s("paulos2022", "35420253", "10.1111/vco.12821", 2022, GROUP, "ischiatic region, surgery", 52, where="Brazil and USA"),
    _s("patel2026", "43013973", "10.2460/javma.26.07.0608", 2026, GROUP, "location and grade", 129, where="USA"),
    _s("delmagno2021", "33423367", "10.1111/vco.12676", 2021, GROUP, "histology of the overlying skin", 29, where="Italy"),
    _s("hayburn2025", "41375061", "10.3390/cancers17233860", 2025, GROUP, "immune and molecular prognosis", 75, where="UK"),
    _s("bray2023", "37104411", "10.3390/vetsci10040256", 2023, GROUP, "growth-factor expression and outcome", 100),
    _s("ettinger2006", "16579784", "10.2460/javma.228.7.1053", 2006, GROUP, "referral, proliferation markers", 60, where="USA"),
    _s("perry2014", "22617002", "10.1111/j.1476-5829.2012.00333.x", 2014, GROUP, "biopsy grade against excision grade", 68, where="USA"),
    _s("mizuta2026", "42713725", "10.1111/vco.70111", 2026, GROUP, "dogs whose tumour recurred after surgery", 27, where="Canada"),
    _s("chae2026", "43032204", "10.3389/fvets.2026.1948200", 2026, GROUP, "case, biopsy undergraded", 1, where="Korea"),
    # --- single tissue types inside the group ---------------------------------------------------
    _s("stefanello2011", "22092634", "10.1111/j.1939-1676.2011.00822.x", 2011, VESSEL_WALL, "surgery", 55, where="Italy"),
    _s("avallone2014", "24048324", "10.1177/0300985813503565", 2014, VESSEL_WALL, "pathology and outcome", 56, where="Italy"),
    _s("chiti2021", "33386693", "10.1111/vco.12673", 2021, VESSEL_WALL, "surgery", 102, where="Italy"),
    _s("avallone2020", "31778274", "10.1111/vco.12559", 2020, VESSEL_WALL, "review", None, where="Italy"),
    _s("godizzi2024", "38727195", "10.1177/03009858241246981", 2024, VESSEL_WALL, "proliferation index", None, where="Italy"),
    _s("iwaki2019", "31248415", "10.1186/s12917-019-1956-z", 2019, MUCINOUS, "retrospective", 32, where="USA"),
    _s("baez2004", "15070059", "10.2460/javma.2004.224.887", 2004, FAT, "retrospective", 56, where="USA"),
    _s("vanstee2017", "28911840", "10.1016/j.tvjl.2017.07.002", 2017, NERVE_SHEATH_LIMB,
       "compartmental resection with the limb kept, two institutions", 16, where="Netherlands and USA"),
    _s("beebe2023", "36508875", "10.1016/j.neo.2022.100858", 2023, FIBROUS, "proteome of tumour against adjacent tissue", 30, where="Switzerland"),
    _s("avallone2025", "39651618", "10.1177/03009858241300556", 2025, GROUP, "immune infiltrate by tissue type", 87, where="Italy"),
    _s("avallone2026", "41520222", "10.1177/03009858251409221", 2026, GROUP,
       "macrophage phenotype by histotype and grade", 85, where="Italy"),
    _s("stevenson2023", "37680007", "10.1111/vco.12934", 2023, GROUP, "checkpoint transcripts by grade", None, where="USA"),
    _s("nururrozi2024", "38936907", "10.21873/invivo.13620", 2024, GROUP, "immune infiltrate and growth signalling", 59, where="Japan"),
    _s("lopezmontano2023", "37672843", "10.1016/j.vetimm.2023.110647", 2023, OTHER_TUMOUR,
       "the natural killer cell's activating ligand, and the soluble form that blocks it", 36,
       where="Mexico"),
    _s("weiskopf2016", "27856424", "10.1158/2326-6066.CIR-16-0105", 2016, OTHER_TUMOUR,
       "blocking the do-not-eat-me signal: the dog's own axis, and cures in mice carrying canine "
       "tumour cells", None, where="USA"),
    _s("nemec2019", "30854786", "10.1111/vco.12475", 2019, OTHER_TUMOUR,
       "what the dog's class I molecule actually presents, read by mass spectrometry", None,
       where="USA"),
    _s("nemec2018", "30239163", "10.1111/tan.13398", 2018, ALL_DOGS,
       "the class I repertoire of a predisposed breed", None, where="USA"),
    _s("kerboeuf2024", "37341055", "10.1177/03009858231179947", 2024, OTHER_TUMOUR,
       "macrophage phenotype in another tumour of this kind in dogs", 17, where="Norway"),
    _s("chamel2026", "41474225", "10.1111/vco.70039", 2026, OTHER_TUMOUR,
       "macrophage phenotype against survival in another tumour of this kind", 84, where="France"),
    # --- entities outside the group (scope evidence) ---------------------------------------------
    _s("kraft2007", "17236352", "10.1111/j.1740-8261.2007.00195.x", 2007, NERVE_TRUNK,
       "contrast enhancement of the tumour at the plexus and inside the vertebral canal", 18,
       where="USA"),
    _s("stokes2023", "37727977", "10.1111/vco.12938", 2023, NERVE_TRUNK, "amputation with or without laminectomy", 30),
    # --- taking the compartment, instead of measuring the margin in centimetres ----------------
    _s("olimpo2023", "36670758", "10.3390/ani13020218", 2023, GROUP,
       "complete resection of one muscle belly inside its own fascia", 3, where="Italy"),
    _s("kawaguchi2004", "15021149", "10.1097/00003086-200402000-00027", 2004, HUMAN_SAME_GROUP,
       "Japanese Orthopaedic Association margin system, 901 operations", 837, species="human", where="Japan"),
    _s("matsumoto2004", "15446549", None, 2004, HUMAN_SAME_GROUP,
       "barrier tissues and the margin, published in Japanese", None, species="human", where="Japan"),
    _s("bray2017", "28160303", "10.1111/jsap.12629", 2017, GROUP,
       "review of margins, with the human comparison", None, where="New Zealand"),
    _s("potamopoulou2024", "39315668", "10.1111/vsu.14166", 2024, NERVE_TRUNK, "tumour inside the spinal canal", 9),
    _s("swift2017", "28758278", "10.1111/vru.12535", 2017, NERVE_TRUNK, "cranial nerve, stereotactic radiation", 27),
    _s("hansen2016", "27279132", "10.1111/jvim.13970", 2016, NERVE_TRUNK, "cranial nerve, stereotactic radiation", 8),
    _s("narita2020", "32074518", "10.1292/jvms.19-0113", 2020, NERVE_TRUNK, "case, spinal canal into abdomen", 1, where="Japan"),
    _s("martano2018", "30340654", "10.1016/j.tvjl.2018.09.005", 2018, ORAL, "review of outcomes", None, where="Italy"),
    _s("gualtieri2024", "39478420", "10.1667/RADE-24-00079.1", 2024, ORAL, "stereotactic radiation", None),
    _s("vail1994", "7698942", None, 1994, JOINT, "retrospective", None, where="USA"),
    _s("linden2019", "30666781", "10.1111/vco.12456", 2019, VISCERAL, "retrospective", None),
    _s("morey2026", "41139476", "10.1111/avj.70035", 2026, VISCERAL, "splenic stromal tumours", 115, where="Australia"),
    _s("walter2024", "38382204", None, 2024, RETROPERITONEAL, "retrospective", None),
    _s("langenbach1998", "9507423", None, 1998, BONE_FORMING, "retrospective", None, where="USA"),
    _s("bae2025", None, None, 2025, BONE_FORMING, "case, spread to a vertebra", 1, where="Korea, Korean J Vet Res 65(2)",
       url="https://scholarworks.gnu.ac.kr/item/37a0906b-3a95-4047-8ebe-3fff798f1804"),
    # --- where it goes ---------------------------------------------------------------------------
    _s("villedieu2021", "33405989", "10.2460/javma.258.2.179", 2021, GROUP, "chest imaging at presentation", 137, where="UK"),
    _s("lamb2019", "30784158", "10.1111/vru.12723", 2019, GROUP, "first chest CT, referral", 57, where="UK"),
    _s("jeong2025", "39681990", "10.1111/vru.13478", 2025, GROUP, "CT of regional nodes by grade", 30, where="Korea"),
    _s("hicks2023", "36584319", "10.5326/JAAHA-MS-7281", 2023, GROUP, "case, in-transit lymphatic spread", 1, where="USA"),
    _s("schaffer2013", "23782718", None, 2013, GROUP, "case, widespread spread", 1),
    _s("snyder2008", "18289306", "10.1111/j.1939-1676.2007.0002.x", 2008, ALL_DOGS, "necropsy, secondary brain tumours", 177, where="USA"),
    _s("cabon2016", "26746803", "10.1016/j.trsl.2015.12.001", 2016, GROUP, "fluorescence-guided surgery", 9, where="France"),
    _s("kjvr2014", None, None, 2014, NERVE_SHEATH_LIMB, "pathology series of skin tumours", 15, where="Korea, Korean J Vet Res 2014:7-12",
       url="https://search.bvsalud.org/gim/resource/pt/wpr-65257"),
    _s("zheng2020", None, None, 2020, VESSEL_WALL, "case at the carpus", 1, where="China, Acta Vet Zootech Sinica 51(5)",
       url="https://html.rhhz.net/XMSYXB/html/2020/5/1589616853158-1631240197.htm"),
    # --- local and systemic treatment, in this group unless stated ---------------------------------
    _s("mcknight2000", "10909459", "10.2460/javma.2000.217.205", 2000, GROUP, "prospective, operation then 21 fractions of 3 Gy", 48, where="USA"),
    _s("forrest2000", "11110377", None, 2000, GROUP, "operation then 42-57 Gy", 35, where="USA"),
    _s("kung2016", "25393921", "10.1111/vco.12121", 2016, GROUP, "operation then few large fractions", 48),
    _s("demetriou2012", "22931399", "10.1111/j.1748-5827.2011.01186.x", 2012, GROUP, "limb, planned marginal excision then 4 weekly fractions", 56, where="UK"),
    _s("fujita2012", None, None, 2012, GROUP, "limb, operation then few large fractions", 14,
       where="Japan, J Jpn Vet Cancer Soc 3(2), in Japanese",
       url="https://www.jstage.jst.go.jp/article/jvcs/3/2/3_2012-004/_article/-char/en"),
    _s("crownshaw2020", "32176583", "10.2460/javma.256.7.783", 2020, GROUP, "high grade, operation and radiation", 41),
    _s("hildebrandt2025", "39241800", "10.2460/javma.24.06.0363", 2025, GROUP, "nine centres, operation then full-course radiation", 272),
    _s("cancedda2016", "26551348", "10.1111/vru.12308", 2016, GROUP, "bulk disease, 5 fractions of 6 Gy", 50, where="Italy"),
    _s("tierce2021", "34473832", "10.1667/RADE-20-00271.1", 2021, GROUP, "bulk disease, stereotactic radiation", 52, where="USA"),
    _s("morales2026", "41956488", "10.1667/RADE-25-00208.1", 2026, GROUP, "bulk disease, randomised lattice radiation", 7),
    _s("gillette1992", "1607736", "10.3109/02656739209021786", 1992, GROUP, "bulk disease, randomised heat with radiation", 64, where="USA"),
    _s("thrall2005", "16033838", "10.1158/1078-0432.CCR-05-0091", 2005, GROUP, "bulk disease, randomised thermal dose with radiation", 122, where="USA"),
    _s("vujaskovic2000", "10656391", "10.1016/s0360-3016(99)00362-4", 2000, GROUP,
       "tumour oxygen measured with an electrode before and after heating", 13, where="USA"),
    _s("ramos2026", "42421602", "10.1111/vco.70088", 2026, GROUP, "cut-through margin, low and intermediate grade, with and without electro-chemotherapy", 43),
    _s("spugnini2007", "18019417", None, 2007, GROUP, "high grade, electro-chemotherapy after operation", 22, where="Italy"),
    _s("spugnini2019", "31086772", "10.4314/ovj.v9i1.15", 2019, GROUP, "electro-chemotherapy with two drugs after operation", 30, where="Italy"),
    _s("torrigiani2019", "30688021", "10.1111/vco.12462", 2019, GROUP, "electro-chemotherapy at or after operation", 52, where="Italy"),
    _s("bergman2016", "27135671", "10.2460/javma.248.10.1148", 2016, GROUP, "platinum beads in the wound", 62, where="USA"),
    _s("onoyama2014", "24136207", "10.4142/jvs.2014.15.1.117", 2014, GROUP, "light, heat and local drug after an insufficient margin; 10 dogs and 6 cats", 10, where="Japan"),
    _s("selting2005", "16279389", "10.2460/javma.2005.227.1442", 2005, GROUP_WITH_VISCERAL, "anthracycline after operation", 39, where="USA"),
    _s("elmslie2008", "18976288", "10.1111/j.1939-1676.2008.0179.x", 2008, GROUP, "cut-through margin, continuous low-dose alkylator with an anti-inflammatory", 85, where="USA"),
    _s("stinson2023", "37014656", "10.1158/1078-0432.CCR-23-0006", 2023, GROUP, "collagen-anchored cytokines injected into the tumour", 10, where="USA"),
    _s("proksch2022", "35315197", "10.1111/vco.12813", 2022, GROUP, "cytokine with an activating antibody injected into the tumour", 27, where="Australia"),
    _s("roberts2014", "25122639", "10.1126/scitranslmed.3008982", 2014, MIXED_TUMOURS, "anaerobic spores injected into the tumour", 16, where="USA"),
    _s("tomihari2026", None, None, 2026, OTHER_TUMOUR, "head tumours irradiated, eye complications", 86,
       where="Japan, Jpn J Vet Res 74(2):74-83",
       url="https://eprints.lib.hokudai.ac.jp/repo/huscap/all/99913/JJVR74-2_74-83_MizukiTomihari.pdf"),
    _s("maruo2021", "34602642", None, 2021, OTHER_TUMOUR, "nasal tumours, dye-and-light after marginal resection", 38, where="Japan"),
    # --- operative and anaesthetic risk ----------------------------------------------------------
    _s("brodbelt2008", "18466167", "10.1111/j.1467-2995.2008.00397.x", 2008, ALL_DOGS, "prospective cohort, anaesthetic death within 48 h", 98036, where="UK"),
    # --- agents aimed at spread, and harm anchors ------------------------------------------------
    _s("macewen1989", "2733037", "10.1093/jnci/81.12.935", 1989, OTHER_TUMOUR,
       "randomised double-blind, macrophage activator after amputation", 27, where="USA"),
    _s("kurzman1995", "9815961", None, 1995, OTHER_TUMOUR,
       "two randomised double-blind trials, macrophage activator after or with platinum", 89, where="USA"),
    _s("pervaiz2008", "18521899", "10.1002/cncr.23592", 2008, HUMAN_SAME_GROUP,
       "meta-analysis of 18 randomised adjuvant chemotherapy trials", 1953, species="human"),
    _s("mowery2024", "39547252", "10.1016/S0140-6736(24)01812-9", 2024, HUMAN_SAME_GROUP,
       "randomised, checkpoint antibody added to pre-operative radiation and surgery, grade 2-3 limb",
       127, species="human"),
    _s("yang1998", "9440743", "10.1200/JCO.1998.16.1.197", 1998, HUMAN_SAME_GROUP,
       "randomised post-operative radiation after limb-sparing surgery", 141, species="human"),
    _s("beane2014", "24756814", "10.1245/s10434-014-3732-4", 2014, HUMAN_SAME_GROUP,
       "20-year follow-up of that randomised trial", 141, species="human"),
    _s("maekawa2017", "28827658", "10.1038/s41598-017-09444-2", 2017, GROUP,
       "canine chimeric anti-PD-L1 antibody, pilot; 2 dogs of the undifferentiated type", 9, where="Japan"),
    _s("chon2026", "42247661", "10.1093/jvimsj/aalag098", 2026, OTHER_TUMOUR,
       "licensed caninised anti-PD-1 antibody, multi-centre", 51, where="USA"),
    _s("igase2020", "33110170", "10.1038/s41598-020-75533-4", 2020, OTHER_TUMOUR,
       "anti-canine PD-1 antibody, pilot", 30, where="Japan"),
    _s("hallman2019", "30697816", "10.1111/jvim.15414", 2019, ALL_DOGS,
       "clinical cardiotoxicity after the anthracycline", 494, where="USA"),
    _s("burton2011", "21736624", "10.1111/j.1939-1676.2011.0753.x", 2011, GROUP,
       "oral alkylator 28 days, regulatory T cells and tumour vessels measured", 11, where="USA"),
    _s("kluthcovsky2024", "38692860", "10.1292/jvms.23-0393", 2024,
       "mammary carcinoma in dogs, an epithelial tumour of another group",
       "an oral metabolic agent for 15 days before the operation", 19, where="Brazil"),
    _s("holt2015", "26160347", "10.1117/1.JBO.20.7.076002", 2015, GROUP,
       "near-infrared imaging of the wound bed during the operation", 15, where="USA"),
    _s("ye2021", "34173314", "10.1111/vco.12747", 2021, GROUP,
       "optical coherence tomography of the margin, read by a trained network, outside the body", None),
    _s("macneill2018", "30060548", "10.3390/v10080398", 2018, GROUP,
       "oncolytic virus into the tumour or after the operation", 10, where="USA"),
    _s("rebhun2025", "41209004", "10.3389/fimmu.2025.1672790", 2025, OTHER_TUMOUR,
       "randomised against a validated control, inhaled cytokine after amputation", None, where="USA"),
    _s("rebhun2022", "35680383", "10.1136/jitc-2022-004493", 2022, OTHER_TUMOUR,
       "inhaled cytokine, phase 1, visible lung deposits", 18, where="USA"),
    _s("canter2017", "29254507", "10.1186/s40425-017-0305-7", 2017, OTHER_TUMOUR,
       "focal radiation with killer cells into the tumour", 10, where="USA"),
    _s("mason2025", "39955616", "10.1016/j.ymthe.2025.02.023", 2025, OTHER_TUMOUR,
       "bacterial vector vaccine after standard care, one arm against a historical control", 118, where="USA"),
    _s("engbersen2025", "41009669", "10.3390/ijms26189096", 2025, OTHER_TUMOUR,
       "vaccine against a tumour-vessel protein with the anthracycline", 23, where="Netherlands"),
    _s("raske2015", "25703832", "10.1111/jsap.12330", 2015, ALL_DOGS,
       "wound complications after limb amputation; 39 dogs and 28 cats", 39, where="USA"),
    _s("teng2022", "35484374", "10.1038/s41598-022-10341-6", 2022, ALL_DOGS,
       "life tables from 30,563 deaths in primary-care practice", 30563, where="UK"),
    _s("borgatti2020", "31749286", "10.1111/vco.12554", 2020, GROUP,
       "review of advanced, recurrent and metastatic disease of this family", None),
    _s("weisnicht2026", "42461253", "10.1111/vco.70091", 2026, OTHER_TUMOUR,
       "donor killer cells infused after lymphodepletion, phase 1", 3, where="USA"),
    _s("gentschev2012", "22615950", "10.1371/journal.pone.0037239", 2012, GROUP,
       "oncolytic virus against a canine cell line of this group, grown in mice", None,
       species="mouse carrying a canine line"),
]

SOURCES: dict[str, Source] = {s.key: s for s in _SOURCE_LIST}
assert len(SOURCES) == len(_SOURCE_LIST), "a source key is duplicated"


def register(source: Source) -> None:
    """Add a source from another module of this line. A duplicate key is an error, not an update."""
    if source.key in SOURCES:
        raise ValueError(f"source key already registered: {source.key}")
    SOURCES[source.key] = source


@dataclass(frozen=True)
class Figure:
    """One number, with what it was measured in and how far it can be trusted."""

    name: str
    source: str
    grade: str
    entity: str                      # what the figure is ABOUT (the source's entity unless stated)
    k: int | None = None             # events, when the figure is a proportion with counts
    n: int | None = None
    value: float | None = None       # otherwise the reported value
    lo: float | None = None          # bounds of a prior, or a reported interval
    hi: float | None = None
    unit: str = "proportion"
    direction: str | None = None     # required when grade is TRANSFER
    log_scale: bool = False          # a PRIOR drawn log-uniform instead of uniform
    spread: tuple[float, float] | None = None   # TRANSFER: multiplier range applied to the value
    count_reconstructed: bool = False  # counts rebuilt from a reported percentage and denominator
    note: str = ""

    def __post_init__(self) -> None:
        if self.source not in SOURCES and self.grade != PRIOR and self.grade != DERIVED:
            raise UnknownSource(self.source)
        if self.grade not in GRADES:
            raise UngradedFigure(f"{self.name}: grade {self.grade!r}")
        if self.grade == TRANSFER and self.direction not in DIRECTIONS:
            raise UngradedFigure(f"{self.name}: a transfer must state its direction")
        if self.grade == PRIOR and (self.lo is None or self.hi is None):
            raise UngradedFigure(f"{self.name}: a prior must state both bounds")

    # -- the grade is consumed here ------------------------------------------------------------
    def central(self) -> float:
        if self.grade == PRIOR:
            if self.log_scale:
                return float(np.sqrt(self.lo * self.hi))
            return 0.5 * (self.lo + self.hi)
        base = (self.k + 0.5) / (self.n + 1.0) if self.k is not None else float(self.value)
        if self.grade == TRANSFER and self.direction != EITHER_WAY:
            lo, hi = self._spread()
            out = base * 0.5 * (lo + hi)
            return min(out, 1.0) if self.unit == "proportion" else out
        return base

    def _spread(self) -> tuple[float, float]:
        """The multiplier range of a transfer. An upper bound is drawn below itself, a lower bound above."""
        if self.spread is not None:
            return self.spread
        return (0.5, 1.0) if self.direction == UPPER_BOUND else (1.0, 2.0)

    def observed(self) -> float:
        """The figure as its source reported it, for display. The computation uses central()."""
        if self.k is not None:
            return self.k / self.n
        if self.value is not None:
            return float(self.value)
        return self.central()

    def draw(self, rng: np.random.Generator, size: int) -> np.ndarray:
        if self.grade == PRIOR:
            if self.log_scale:
                return np.exp(rng.uniform(np.log(self.lo), np.log(self.hi), size))
            return rng.uniform(self.lo, self.hi, size)
        if self.k is not None:
            base = rng.beta(self.k + 0.5, self.n - self.k + 0.5, size)      # Jeffreys posterior
        elif self.lo is not None and self.hi is not None:
            base = rng.uniform(self.lo, self.hi, size)
        else:
            base = np.full(size, float(self.value))
        if self.grade == TRANSFER:
            if self.direction == EITHER_WAY:
                out = base * np.exp(rng.normal(0.0, TRANSFER_SPREAD_EITHER_WAY, size))
            else:
                lo, hi = self._spread()
                out = base * rng.uniform(lo, hi, size)
            return np.clip(out, 0.0, 1.0) if self.unit == "proportion" else out
        return base

    def as_transfer(self, to_entity: str, direction: str, why: str,
                    spread: tuple[float, float] | None = None, name: str | None = None) -> "Figure":
        if not why:
            raise UngradedFigure(f"{self.name}: a transfer must say why its direction is what it is")
        if spread is not None:
            lo, hi = spread
            if direction == UPPER_BOUND and hi > 1.0:
                raise UngradedFigure(f"{self.name}: an upper bound cannot be drawn above itself")
            if direction == LOWER_BOUND and lo < 1.0:
                raise UngradedFigure(f"{self.name}: a lower bound cannot be drawn below itself")
        return replace(self, name=name or self.name, grade=TRANSFER, entity=to_entity,
                       direction=direction, spread=spread,
                       note=(self.note + " | transfer: " + why).strip(" |"))

    def cite(self) -> str:
        src = SOURCES.get(self.source)
        return src.cite() if src else self.source


# An element may carry a figure from outside the group when it only ever acts at rows where that
# entity IS the subject. That has to be declared, because nothing about a figure says where the
# element using it reaches, and a reach string is not an argument about evidence.
SITE_SCOPED_EFFECT = {
    "root_resection_with_laminectomy": (
        NERVE_TRUNK,
        "it reaches only the two nerve rows, and at the plexus and the vertebral canal the "
        "nerve-sheath tumour of the trunk IS the subject, so its figure is not standing for the "
        "group. Nothing in the code tied the two together until this was written down: the figure "
        "is graded MEASURED with no direction, which would have been wrong anywhere else, and "
        "consume() would have raised on it the first time it was called for the group"),
}


def entities_are_consumed() -> dict[str, object]:
    """Every element's effect figure, checked as consume() would check it, across the catalogue.

    A guard that is only called in its own test is not a guard. This runs the same check over every
    element in the catalogue, so a figure cannot stand for the group by nobody asking.
    """
    from . import agents as _ag
    out, declared, raised = {}, [], []
    for key in _ag.AGENT_ORDER:
        agent = _ag.AGENTS[key]
        if not agent.effect:
            continue
        fig = figure(agent.effect)
        if fig.entity == GROUP:
            out[key] = "about the group"
            continue
        if key in SITE_SCOPED_EFFECT:
            wanted, why = SITE_SCOPED_EFFECT[key]
            if fig.entity != wanted:
                raise FigureStandsForAnotherEntity(
                    f"{key} is declared site-scoped to [{wanted}] but its figure is about "
                    f"[{fig.entity}]")
            declared.append(key)
            out[key] = f"site-scoped: {why}"
            continue
        try:
            consume(fig, GROUP)
        except FigureStandsForAnotherEntity as exc:
            raised.append(f"{key}: {exc}")
    if raised:
        raise FigureStandsForAnotherEntity("; ".join(raised))
    return {"by_element": out, "site_scoped": declared,
            "reading": ("consume() raises when a figure measured in one entity is asked to stand "
                        "for another. It was written, tested that it bites when called, and called "
                        "from nowhere in the scoring path. This function calls it over the whole "
                        "catalogue, so the check runs whether or not a call site remembers")}


def consume(fig: Figure, for_entity: str) -> Figure:
    """Return the figure if it may stand for `for_entity`; raise otherwise.

    A figure may be used for the entity it is about. Anything else must have been converted with
    `as_transfer`, which forces the direction of the error to be written down and changes how the
    figure is drawn. This is the guard against one tissue type's number standing for the group.
    """
    if fig.entity == for_entity:
        return fig
    raise FigureStandsForAnotherEntity(
        f"{fig.name} is about [{fig.entity}] and was asked to stand for [{for_entity}]; "
        "declare a transfer with its direction, or find a figure measured in that entity")


# The width put on a TRANSFER whose direction is not stated: 0.35 on the log scale, so the 95 per
# cent band runs from about half the transferred value to about double it. Named rather than typed
# because it is a chosen width and it applies to every such figure at once, which makes it the most
# widely shared assumption in this module. A figure that states a direction uses its own spread
# instead, which is narrower and asymmetric.
TRANSFER_SPREAD_EITHER_WAY = 0.35


def _f(name, source, k=None, n=None, value=None, entity=None, grade=MEASURED, **kw) -> Figure:
    ent = entity or SOURCES[source].entity
    return Figure(name=name, source=source, grade=grade, entity=ent, k=k, n=n, value=value, **kw)


_FIGURE_LIST = [
    # --- grade mix -------------------------------------------------------------------------------
    _f("grade1_share_first_opinion", "mcsporran2009", 71, 139),
    _f("grade2_share_first_opinion", "mcsporran2009", 59, 139),
    _f("grade3_share_first_opinion", "mcsporran2009", 9, 139),
    _f("marginal_excision_share_first_opinion", "mcsporran2009", 104, 138, count_reconstructed=True,
       note="reported as 34 complete (25%) and 104 marginal (75%)"),
    _f("biopsy_grade_concordant", "perry2014", 40, 68, count_reconstructed=True, note="reported 59%"),
    _f("biopsy_grade_underestimated", "perry2014", 20, 68, count_reconstructed=True, note="reported 29%"),
    # --- local recurrence without adjuvant -------------------------------------------------------
    _f("recurrence_after_complete_excision", "mcsporran2009", 0, 30),
    _f("recurrence_marginal_grade1", "mcsporran2009", 3, 41),
    _f("recurrence_marginal_grade2", "mcsporran2009", 14, 41),
    _f("recurrence_marginal_grade3", "mcsporran2009", 3, 4),
    _f("recurrence_first_opinion_all", "bray2014", 73, 350),
    _f("recurrence_first_opinion_all_uk", "chase2009", 29, 104),
    _f("recurrence_referral_surgery", "kuntz1997", 11, 75),
    _f("recurrence_planned_wide_excision", "milovancev2020", 0, 19,
       note="30 mm lateral margins and one fascial plane; 12 grade 1, 6 grade 2, 1 grade 3; 24 months"),
    _f("recurrence_after_scar_reexcision", "bacon2007", 6, 39),
    _f("residual_tumour_found_in_scar", "bacon2007", 9, 41),
    _f("recurrence_distal_limb_low_grade_marginal", "stefanello2008", 4, 37, count_reconstructed=True,
       note="reported 10.8%"),
    _f("recurrence_large_low_intermediate", "davis2023", 2, 39),
    _f("overlying_skin_infiltrated", "delmagno2021", 15, 29),
    _f("overlying_skin_infiltrated_grade1", "delmagno2021", 8, 22),
    _f("overlying_skin_infiltrated_grade2_3", "delmagno2021", 7, 7),
    _f("histologic_margin_under_1mm_despite_30mm", "milovancev2020", 7, 19, count_reconstructed=True,
       note="reported 37%"),
    _f("margin_shrinkage_median_mm", "milovancev2018", value=5.0, unit="mm", hi=24.2,
       note="in-vivo margin to histologic margin; maximum 24.2 mm"),
    # --- time to local recurrence ----------------------------------------------------------------
    _f("days_to_recurrence_median", "mizuta2026", value=358.0, unit="days"),
    _f("days_to_recurrence_incomplete_ischiatic", "paulos2022", value=398.0, unit="days"),
    _f("days_to_recurrence_large_low_grade", "davis2023", value=1064.0, unit="days"),
    # --- spread ------------------------------------------------------------------------------------
    _f("lung_nodules_at_presentation_grade1", "villedieu2021", 5, 77),
    _f("lung_nodules_at_presentation_grade2", "villedieu2021", 2, 36),
    _f("lung_nodules_at_presentation_grade3", "villedieu2021", 9, 24),
    _f("lung_nodules_first_ct_referral", "lamb2019", 13, 57),
    _f("spread_ever_referral_surgery", "kuntz1997", 13, 75),
    _f("spread_ever_referral_markers", "ettinger2006", 8, 54),
    _f("spread_after_scar_reexcision", "bacon2007", 4, 39),
    # --- what dogs with this disease die of ----------------------------------------------------------
    _f("death_tumour_related_first_opinion", "chase2009", 18, 83),
    _f("death_unrelated_first_opinion", "chase2009", 50, 83),
    _f("death_tumour_related_referral", "kuntz1997", 25, 75),
    _f("death_tumour_related_referral_markers", "ettinger2006", 12, 54),
    _f("median_age_years", "kuntz1997", value=10.6, unit="years"),
    # --- single tissue types (usable only for that type, or as a declared transfer) -------------------
    _f("mucinous_recurrence", "iwaki2019", 13, 32),
    _f("mucinous_days_to_recurrence_median", "iwaki2019", value=115.5, unit="days"),
    _f("mucinous_node_or_lung_spread", "iwaki2019", 8, 32),
    _f("vessel_wall_local_relapse", "stefanello2011", 11, 55),
    _f("vessel_wall_spread", "stefanello2011", 2, 55),
    _f("fat_type_recurrence", "baez2004", 12, 43),
    # --- entities outside the group ---------------------------------------------------------------
    _f("nerve_trunk_recurrence", "stokes2023", 13, 28, count_reconstructed=True, note="reported 46%"),
    _f("nerve_trunk_two_year_survival", "stokes2023", value=0.22),
    _f("oral_recurrence_upper", "martano2018", value=0.57, note="reported as up to 57%"),
    _f("oral_spread", "martano2018", value=0.12, lo=0.10, hi=0.14),
    _f("oral_stereotactic_local_control_days", "gualtieri2024", value=161.0, unit="days"),
    _f("oral_stereotactic_bone_necrosis_or_fistula", "gualtieri2024", value=0.284),
    _f("joint_spread_at_diagnosis", "vail1994", value=0.22),
    _f("joint_spread_ultimately", "vail1994", value=0.41),
    _f("visceral_recurrence", "linden2019", value=0.047),
    _f("visceral_spread", "linden2019", value=0.404),
    _f("retroperitoneal_share_owned_by_the_spleen_line", "walter2024", value=0.76),
    _f("bone_forming_median_survival_days", "langenbach1998", value=26.0, unit="days"),
    # --- anaesthesia, per episode ---------------------------------------------------------------------
    _f("anaesthetic_death_healthy_dog", "brodbelt2008", value=0.0005, lo=0.0004, hi=0.0007,
       note="ASA 1-2, within 48 h, per anaesthetic or sedation"),
    _f("anaesthetic_death_sick_dog", "brodbelt2008", value=0.0133, lo=0.0107, hi=0.0160,
       note="ASA 3-5, within 48 h, per anaesthetic or sedation"),
    # --- MEASURED PROGRAMME ENDPOINTS: the share of dogs whose local compartment was shown to
    # --- still hold live tumour. This line's closure quantity, in the unit the series report. -----
    _f("residual_planned_wide_or_complete", "milovancev2020", 0, 49, grade=DERIVED,
       note="pooled: 0 of 30 after complete excision (McSporran 2009) and 0 of 19 after a planned "
            "wide one (Milovancev 2020). Same programme class: a margin taken on purpose. This is "
            "the measured closed case the closure threshold is tied to"),
    _f("residual_after_root_resection", "stokes2023", 13, 28,
       note="recurrence after taking the limb or the hemipelvis, with the canal opened in 13 of the "
            "30 dogs. Margins came out clean in only 40 per cent, and NO variable was associated "
            "with recurrence, the extent of the approach included: opening the canal did not "
            "measurably lower it in 30 dogs"),
    _f("root_resection_serious_complication", "stokes2023", 11, 30,
       note="complications after the operation; 4 of 30 during it. Carried whole as an upper bound "
            "because the series does not separate the serious ones"),
    # --- the compartment as the margin -----------------------------------------------------------
    _f("residual_after_compartmental_resection", "vanstee2017", 2, 16, grade=TRANSFER,
       entity=GROUP, direction=LOWER_BOUND, spread=(1.0, 3.0),
       count_reconstructed=True,
       note="16 dogs, the whole compartment taken and the LIMB KEPT: margins came out non-infiltrated "
            "in the majority and median survival was 1303 days, 2227 with a clean margin against 487 "
            "without, one- two- and three-year survival 68.8, 62.5 and 62.5 per cent. The series "
            "reports survival rather than a recurrence count, so the numerator here is reconstructed "
            "from the margin status it does report and is carried as a FLOOR with a wide spread. It "
            "is one tissue type of the group, not the group, and the transfer is up: a nerve-sheath "
            "tumour sits inside an epineurium, which Kawaguchi grades a thin barrier, so a tumour "
            "with no sheath of its own has less to hold it"),
    _f("charged_at_the_class_anchor", "olimpo2023", 1, 6, grade=CLASS, entity=GROUP,
       note="NOT A MEASUREMENT. One dose-limiting event in six dogs is what a 3+3 design calls a "
            "tolerated dose, so it is the most favourable rate a drug at its maximum tolerated dose "
            "can honestly be given. This figure exists so that a harm charged at the class anchor "
            "NAMES the anchor. Three harm slots held the name of an unrelated figure instead, one of "
            "them an efficacy endpoint, inert only because toxicity.py overrides the name whenever "
            "the pair is a declared class assumption. The source key is a formality: the anchor is "
            "the 3+3 rule, not a series"),
    _f("compartmental_resection_clean_margin", "olimpo2023", 0, 3,
       note="three dogs, one muscle belly taken whole with both tendons: margins free of tumour and "
            "the fascial plane intact on the slide in every case, full limb function inside a month, "
            "no dehiscence and no seroma. Three dogs is a Jeffreys bound of about 0.29, which is why "
            "this figure is used for the COMPLICATION side and not as a depth of kill"),
    _f("compartmental_resection_serious_complication", "vanstee2017", 2, 19, grade=DERIVED,
       entity=GROUP, count_reconstructed=True,
       note="POOLED serious events over both canine series, 19 dogs. Olimpo 2023 report NO major "
            "complication in their three: the events were a grade 2 mechanical lameness from the "
            "tenotomy needed to reach the far insertion, gone by two months, and grade 1 lameness in "
            "the other two, all self-limiting. Van Stee 2017 report good to excellent limb function "
            "in 14 of their 16, so 2 are charged. The first version of this figure charged 1 of 3, "
            "pricing a self-limiting lameness as a serious event, and THAT FAILED THE BUDGET at "
            "0.422 on skin and wound and so rejected the element outright. The correction runs in "
            "the programme's favour, which is why it is stated: the module charges SERIOUS events "
            "only, a VCOG grade 1 or 2 is not one, and no series here reports a grade 3 or worse. "
            "What is not corrected away is the denominator: 19 dogs cannot resolve a rate below "
            "about 0.1 whatever the operation does"),
    _f("compartment_eligible_share", "kawaguchi2004", 48, 143, grade=TRANSFER,
       entity=HUMAN_SAME_GROUP, direction=UPPER_BOUND, spread=(0.4, 1.0),
       count_reconstructed=True,
       note="of 143 human tumours only about one third could be taken compartmentally; the rest arose "
            "in the subcutis or had already crossed into the next compartment. A CEILING for dogs, and "
            "the spread runs well below it, because more canine tumours of this group arise in the "
            "subcutis than in muscle (Olimpo 2023, in their own words). The count is one third of 143 "
            "as the review states it, read through Olimpo 2023"),
    _f("margin_needed_at_high_grade_cm", "kawaguchi2004", value=3.0, unit="cm",
       grade=TRANSFER, entity=HUMAN_SAME_GROUP, direction=LOWER_BOUND, spread=(1.0, 1.0),
       note="over 901 operations: with no effective treatment before the operation a HIGH-GRADE "
            "tumour needs more than 3 cm, and a barrier is accepted in place of width only at LOW "
            "grade. When the treatment before the operation works, 2 cm is permissible. This is the "
            "measured reason the hardest state does not close: at grade III the fascia is not "
            "accepted as a margin, and Olimpo 2023 gives the mechanism, perforating vessels that "
            "cross it"),
    _f("residual_cut_through_alone", "ramos2026", 15, 22,
       note="surgery-alone arm of the one controlled canine comparison; low and intermediate grade"),
    _f("residual_cut_through_alone_long_follow_up", "elmslie2008", 55, 55,
       note="every one of the 55 contemporary control dogs with an incompletely resected tumour "
            "recurred; median 211 days. The denominator is the whole control arm"),
    _f("residual_after_operation_and_definitive_radiation", "hildebrandt2025", 90, 429, grade=DERIVED,
       note="pooled local progression after operation and radiation: 53/222 (Hildebrandt 2025, nine "
            "centres), 8/48 (McKnight 2000), 10/48 (Kung 2016), 10/56 (Demetriou 2012), 8/41 "
            "(Crownshaw 2020), 1/14 (Fujita 2012, in Japanese). Entry is an incomplete or close margin"),
    _f("residual_after_radiation_grade3", "crownshaw2020", 14, 63, grade=DERIVED,
       note="pooled grade III: 6/22 (Hildebrandt 2025) and 8/41 (Crownshaw 2020, all high grade)"),
    _f("residual_cut_through_plus_electrochemotherapy", "ramos2026", 7, 21,
       note="the treated arm of the same controlled comparison; two sessions two weeks apart"),
    _f("residual_incomplete_plus_electrochemotherapy_uncontrolled", "spugnini2019", 17, 104, grade=DERIVED,
       note="pooled uncontrolled series: 4/30 (Spugnini 2019), 1/22 (Spugnini 2007, high grade), "
            "12/52 (Torrigiani 2019). No control arm in any of the three"),
    _f("residual_after_platinum_beads", "bergman2016", 15, 51),
    _f("residual_after_light_heat_and_local_drug", "onoyama2014", 3, 10,
       note="dogs only; repeated 3 to 21 times; follow-up 238 to 1901 days"),
    _f("residual_after_a_clear_bed_reading", "holt2015", 0, 10,
       note="the 10 dogs whose wound bed showed no signal during the operation; none recurred at "
            "more than a year. The 5 with a high signal had tumour confirmed in 4"),
    _f("bed_reading_finds_residual", "holt2015", 5, 15),
    _f("residual_after_scar_reexcision_programme", "bacon2007", 6, 39, grade=DERIVED,
       note="same count as recurrence_after_scar_reexcision, named as a programme endpoint"),
    # --- EFFECT SIZES used to add an element onto a measured programme -----------------------------
    _f("anthracycline_arm_sizes_selting", "selting2005", k=21, n=39, grade=MEASURED,
       note="21 of 39 grade III dogs received the anthracycline after the operation and 18 did "
            "not; no variable including chemotherapy was associated with the local, metastatic or "
            "overall disease-free interval or with survival. The arm sizes are the point: this is "
            "a NULL in 21 against 18, and the authors conclude the chemotherapy 'did not benefit "
            "this population'. A null in those denominators excludes almost nothing"),
    _f("anthracycline_arm_sizes_crownshaw", "crownshaw2020", k=16, n=41, grade=MEASURED,
       note="16 of 41 incompletely excised high-grade dogs on definitive radiation also received "
            "chemotherapy; 10 of 41 developed metastasis and chemotherapy was not associated with "
            "improved survival. Simulated against that 10-of-41 rate in 16 against 25 dogs, a true "
            "HALVING of metastasis would have reached p<0.05 in 12 per cent of such trials and a "
            "true 40 per cent increase in 8 per cent, which is why the anthracycline's effect on "
            "spread is carried as a PRIOR centred on no effect and not as a measurement of one"),
    _f("oral_metabolic_agent_volume_response", "kluthcovsky2024", k=9, n=19,
       grade=MEASURED, entity="mammary carcinoma in dogs, an epithelial tumour of another group",
       note="an oral metabolic agent, 10 mg/kg twice daily for 15 days before the operation: 9 of 19 "
            "bitches had a tumour-volume reduction of 30 per cent or more, from 30.8 to 90.5 per "
            "cent, 9 were stable and 1 progressed. READ WITH THE PAPER'S OWN CAUTIONS, which are "
            "load-bearing here: volumes were taken with a CALIPER through the skin, the authors warn "
            "that oedema, inflammation and mastitis contribute to the measured volume of a solid "
            "tumour, and they report reductions in erythema and swelling that they themselves read "
            "as a possible anti-inflammatory effect. FIVE OF THE NINE RESPONDERS HAD BENIGN "
            "TUMOURS, which the authors attribute to their lower malignancy. Single arm, no "
            "control, 15 days. So this is a RESPONSE readout, and in this line a response may not "
            "carry an element's depth of kill"),
    _f("oral_metabolic_agent_anaemia", "kluthcovsky2024", k=5, n=19, grade=MEASURED,
       entity="mammary carcinoma in dogs, an epithelial tumour of another group",
       note="grade 1 anaemia in 5 of 19 after 15 days, with a significant fall in mean haematocrit "
            "(47.8 to 43.6 per cent, p=0.02) and in mean leukocytes (p=0.04), both means staying "
            "inside the reference range; 2 vomiting and 1 diarrhoea, all grade 1 and transient. The "
            "point for this line is that the agent is NOT free: its limiting organ is the red cell "
            "and the marrow, which carry a budget here"),
    _f("bed_reading_extended_resection_complication", "holt2015", k=5, n=39,
       grade=DERIVED, direction=UPPER_BOUND, spread=(0.20, 1.0),
       note="THE BED READING HAD NO HARM ENTRY AT ALL until 2026-12-31, which is the defect of "
            "reading an absent figure as a zero: it was the only element in the catalogue carrying "
            "an effect and charged nothing. It costs no separate anaesthetic (it happens inside the "
            "operation) but it prompts MORE TISSUE in the dog whose bed reads positive, 5 of 15 in "
            "the same series, and more tissue is more wound. Derived by charging the operation's "
            "own major-complication rate, 5 of 39, to that extended resection and scaling it by the "
            "share of dogs it happens to: an UPPER BOUND, because the extension is smaller than the "
            "operation whose rate it borrows, so the spread runs from a fifth of that rate to all "
            "of it. No canine series reports the complication rate of an intra-operative extension "
            "separately, which is why this is derived rather than measured"),
    _f("light_heat_severe_wound_event", "onoyama2014", k=0, n=10,
       grade=DERIVED,
       note="THE SEVERE AXIS OF THIS ELEMENT WAS UNCHARGED until 2026-12-31, and it was the only "
            "local adjuvant in the catalogue with no serious harm entry at all. The series reports "
            "no severe burn, necrosis or dehiscence, which the model read as a zero; a zero count is "
            "not a zero rate. Derived as the Jeffreys posterior of 0 of 10 dogs: mean 0.045, 95th "
            "percentile 0.171. That is the measurement in the compartment at issue, which is why it "
            "is preferred to the transfer below. DIRECTION, stated because the alternative is a "
            "cross-element transfer: the comparable local method in the same bed charges 3 of 22 "
            "(0.136), and the two differ BOTH WAYS -- the electrical method adds muscle contraction "
            "under the pulses, this one adds 3 to 21 repeated sessions at the same wound, and "
            "repeated sessions push wound breakdown UP. Neither is shown milder, so 0.136 BOUNDS "
            "this rate rather than replacing it, and both readings are reported. Note which way the "
            "old absence ran: the element resting on the FEWEST dogs of this group, 10 against more "
            "than 100 for the electrical method, was the one charged nothing"),
    _f("time_ratio_metronomic_on_local_failure", "elmslie2008", value=1.943, unit="ratio",
       grade=DERIVED,
       note="treated median not reached, predicted minimum 410 days, against 211 days in the "
            "matched controls (full text). As a hazard ratio under a constant hazard that is "
            "211/410 = 0.515, and because the treated median is a floor, 0.515 is a CEILING on the "
            "hazard ratio: the effect is at least this strong"),
    _f("checkpoint_disease_free_hazard_ratio_human", "mowery2024", value=0.61, lo=0.39, hi=0.96,
       unit="hazard ratio", grade=TRANSFER, direction=LOWER_BOUND, entity=GROUP,
       note="grade 2-3 stage III undifferentiated and pleomorphic tumours of the limb, the same "
            "histology and stage as this line's grade III; 2-year disease-free survival 52% to 67%. "
            "TRANSFER from people to dogs, not a measurement in dogs: the direction is that 0.61 is "
            "a FLOOR for the canine hazard ratio, because a higher ratio means LESS benefit and "
            "these tumours are described as immune deserts in the dog, so the canine effect is "
            "taken as no stronger than the human one. What is transferred is the effect of "
            "releasing the brake, not any canine exposure or dose"),
    _f("adjuvant_chemotherapy_distant_recurrence_odds_human", "pervaiz2008", value=0.67,
       lo=0.56, hi=0.82, unit="odds ratio", grade=TRANSFER, direction=LOWER_BOUND,
       note="TRANSFER from people. It is NOT used as an effect size here: two canine measurements "
            "in this group show no gain from the same class, and a transfer cannot overrule a "
            "measurement in the species and disease at issue. Carried so that the contradiction is "
            "on the record rather than resolved silently"),
    _f("adjuvant_chemotherapy_local_recurrence_odds_human", "pervaiz2008", value=0.73,
       lo=0.56, hi=0.94, unit="odds ratio", grade=TRANSFER, direction=LOWER_BOUND,
       note="the same, for the local endpoint"),
    _f("macrophage_activator_metastasis_treated", "kurzman1995", 8, 11),
    _f("macrophage_activator_metastasis_control", "kurzman1995", 13, 14),
    _f("anti_pd_l1_response_undifferentiated_type", "maekawa2017", 1, 2,
       note="the only canine checkpoint data in this group: 1 of 2 dogs of the undifferentiated "
            "type had an objective response. A response rate in visible disease, not a closure"),
    # --- OCCULT SPREAD AT DIAGNOSIS, by grade -------------------------------------------------------
    _f("spread_ever_grade1", "kuntz1997", 4, 31, count_reconstructed=True,
       note="Kuntz 1997 reports 13%, 7% and 41% by grade over 75 dogs with 13 metastases; "
            "4/31, 2/27 and 7/17 is the only split that reproduces all three percentages and both "
            "totals. Quoted as 13/7/41% by two open papers (Iwaki 2019; PMC3810003)"),
    _f("spread_ever_grade2", "kuntz1997", 2, 27, count_reconstructed=True),
    _f("spread_ever_grade3", "kuntz1997", 7, 17, count_reconstructed=True),
    # --- HARM, per organ, with the kind of event ------------------------------------------------------
    _f("anthracycline_clinical_heart_failure", "hallman2019", 20, 494),
    _f("checkpoint_serious_event", "chon2026", 3, 51,
       note="anaphylaxis, hypotension or tumour haemorrhage in a licensed caninised antibody"),
    _f("checkpoint_any_grade_event", "igase2020", 19, 30),
    _f("checkpoint_fatal_event", "igase2020", 1, 81, grade=DERIVED,
       note="pooled over both canine series of a checkpoint antibody: one grade 5 pneumonitis in "
            "the 30-dog pilot and no death among the 51 dogs of the licensed product's trial, which "
            "reported serious events in 3. A treatment death, charged as mortality and not as a "
            "severe event, because a reduced dose cannot undo it"),
    _f("metronomic_grade4_cystitis", "elmslie2008", 1, 30),
    _f("metronomic_mild_event", "elmslie2008", 12, 30),
    _f("electrochemotherapy_dehiscence", "spugnini2007", 3, 22),
    _f("electrochemotherapy_local_inflammation", "ramos2026", 8, 21, count_reconstructed=True,
       note="reported as mild transient local inflammation in 38%"),
    _f("radiation_serious_local_complication", "demetriou2012", 3, 56,
       note="dehiscence, self-trauma and dead bone under the field"),
    _f("radiation_minor_surgical_complication", "demetriou2012", 4, 56),
    _f("radiation_second_tumour_in_the_field", "mcknight2000", 1, 48),
    _f("radiation_injury_any_degree", "fujita2012", 12, 14, count_reconstructed=True,
       note="reported as 85.7% of 14 dogs, none severe"),
    _f("radiation_eye_complication_near_the_eye", "tomihari2026", 24, 172,
       note="per eye in the field, not per dog; acute eyelid and corneal injury"),
    _f("platinum_bead_local_toxicosis", "bergman2016", 24, 51),
    _f("operative_major_complication_large_tumour", "davis2023", 5, 39),
    _f("operative_minor_complication_large_tumour", "davis2023", 10, 39),
    _f("amputation_wound_infection", "raske2015", 5, 39, count_reconstructed=True,
       note="reported as 12.8% of the 39 dogs"),
    _f("amputation_major_complication", "raske2015", 1, 67,
       note="one major complication across 39 dogs and 28 cats; the species are not split"),
    # --- COMPETING MORTALITY: all-cause, from the life table ------------------------------------------
    _f("life_table_death_probability_age_10", "teng2022", value=0.134, unit="per year",
       note="annual probability of death at age 10-11 in primary-care practice. All causes, so an "
            "upper bound on death from something other than this tumour"),
    _f("life_table_death_probability_age_11", "teng2022", value=0.188, unit="per year"),
    _f("life_table_death_probability_age_12", "teng2022", value=0.244, unit="per year"),
    _f("life_table_death_probability_age_13", "teng2022", value=0.336, unit="per year"),
    _f("life_table_death_probability_age_14", "teng2022", value=0.417, unit="per year"),
    _f("life_table_death_probability_age_15", "teng2022", value=0.515, unit="per year"),
    _f("life_table_life_expectancy_at_10", "teng2022", value=3.28, unit="years", lo=3.25, hi=3.31),
]

FIGURES: dict[str, Figure] = {f.name: f for f in _FIGURE_LIST}
assert len(FIGURES) == len(_FIGURE_LIST), "a figure name is duplicated"


def add(fig: Figure) -> Figure:
    """Register a figure from another module of this line. A duplicate name is an error."""
    if fig.name in FIGURES:
        raise ValueError(f"figure already registered: {fig.name}")
    FIGURES[fig.name] = fig
    return fig


def audit_grades() -> dict[str, object]:
    """No figure from another SPECIES may be graded as measured in dogs, and each needs a direction.

    The grade string says "measured in this entity in dogs", which is true of a figure measured in
    one tissue type of this group and false of one measured in people. A record that says both at
    once is the defect this guard exists for: it was in three figures, the checkpoint antibody's
    effect size among them, and the figure is load-bearing.
    """
    wrong, no_direction = [], []
    for name, f in FIGURES.items():
        entity = SOURCES[f.source].entity
        if entity == HUMAN_SAME_GROUP:
            if f.grade == MEASURED:
                wrong.append(name)
            if not f.direction:
                no_direction.append(name)
    if wrong:
        raise ValueError(f"figures from people graded as measured in dogs: {wrong}")
    if no_direction:
        raise ValueError(f"cross-species transfers with no stated direction: {no_direction}")
    return {"figures": len(FIGURES),
            "from_people": sum(1 for f in FIGURES.values()
                               if SOURCES[f.source].entity == HUMAN_SAME_GROUP),
            "every_cross_species_figure_is_a_transfer_with_a_direction": True}


def figure(name: str) -> Figure:
    try:
        return FIGURES[name]
    except KeyError:
        raise UnknownFigure(name) from None


def prior(name: str, lo: float, hi: float, entity: str, note: str, unit: str = "proportion",
          log_scale: bool = False) -> Figure:
    """A bounded unknown with its stated prior. The note must say why the bounds are what they are."""
    if not note:
        raise UngradedFigure(f"{name}: a prior needs the reason for its bounds")
    return add(Figure(name=name, source="prior", grade=PRIOR, entity=entity, lo=lo, hi=hi,
                      unit=unit, log_scale=log_scale, note=note))


def subject_audit() -> dict[str, object]:
    """Which figures are about the group, which about one tissue type, which about something else."""
    by_entity: dict[str, list[str]] = {}
    for f in FIGURES.values():
        by_entity.setdefault(f.entity, []).append(f.name)
    reconstructed = sorted(f.name for f in FIGURES.values() if f.count_reconstructed)
    return {
        "figures": len(FIGURES),
        "sources": len(SOURCES),
        "by_entity": {k: sorted(v) for k, v in by_entity.items()},
        "counts_reconstructed_from_percentages": reconstructed,
        "by_grade": {g: sorted(f.name for f in FIGURES.values() if f.grade == g) for g in GRADES},
    }
