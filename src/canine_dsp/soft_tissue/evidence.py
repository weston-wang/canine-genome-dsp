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
    _s("vanstee2017", "28911840", "10.1016/j.tvjl.2017.07.002", 2017, NERVE_SHEATH_LIMB, "compartmental resection", 16, where="Netherlands"),
    _s("beebe2023", "36508875", "10.1016/j.neo.2022.100858", 2023, FIBROUS, "proteome of tumour against adjacent tissue", 30, where="Switzerland"),
    _s("avallone2025", "39651618", "10.1177/03009858241300556", 2025, GROUP, "immune infiltrate by tissue type", 87, where="Italy"),
    _s("stevenson2023", "37680007", "10.1111/vco.12934", 2023, GROUP, "checkpoint transcripts by grade", None, where="USA"),
    _s("nururrozi2024", "38936907", "10.21873/invivo.13620", 2024, GROUP, "immune infiltrate and growth signalling", 59, where="Japan"),
    # --- entities outside the group (scope evidence) ---------------------------------------------
    _s("stokes2023", "37727977", "10.1111/vco.12938", 2023, NERVE_TRUNK, "amputation with or without laminectomy", 30),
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
    _s("vujaskovic2000", "10656391", None, 2000, GROUP, "tumour oxygen measured", 13, where="USA"),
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
                out = base * np.exp(rng.normal(0.0, 0.35, size))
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
]

FIGURES: dict[str, Figure] = {f.name: f for f in _FIGURE_LIST}
assert len(FIGURES) == len(_FIGURE_LIST), "a figure name is duplicated"


def add(fig: Figure) -> Figure:
    """Register a figure from another module of this line. A duplicate name is an error."""
    if fig.name in FIGURES:
        raise ValueError(f"figure already registered: {fig.name}")
    FIGURES[fig.name] = fig
    return fig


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
