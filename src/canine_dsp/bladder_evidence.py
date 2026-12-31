"""The bladder line's evidence ledger: every number the line uses, with its source and its grade.

Nothing here is imported from another disease line. The machinery of the spleen and lymph node lines
is reused as a pattern; their kill rates, harm rates, growth bars, access figures and escape rates are
not. A figure enters the bladder model only through this file, and each entry states

* its KIND: MEASURED (counted in the cited source), DERIVED (computed here from measured entries by
  a stated formula), TRANSFERRED (another species, presentation or compound, with the direction of
  the bias written down), CLASS ASSUMPTION (no anchor in any species: the drug class at its maximum
  tolerated dose), or PROJECT STANDARD (a rule the owner set for every line);
* its SCOPE relative to the case under analysis (CLAUDE.md rule 10): the tumour found by screening
  before urinary signs. Dogs diagnosed on clinical signs, the prostatic presentation, other tumours,
  people and laboratory systems are all indirect and say so;
* its denominator, where the source gives one.

`fact()` raises on a name that is not in the ledger, so a typo cannot silently become a default.
The disease is referred to by its organ label throughout, by the owner's standing rule.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Kind(str, Enum):
    MEASURED = "MEASURED"
    DERIVED = "DERIVED"
    TRANSFERRED = "TRANSFERRED"
    CLASS_ASSUMPTION = "CLASS ASSUMPTION"
    PROJECT_STANDARD = "PROJECT STANDARD"


class Scope(str, Enum):
    CASE = "the case: found by screening, no urinary signs"
    CLINICAL = "indirect: dogs diagnosed on clinical signs (later stage)"
    PROSTATE = "indirect: the prostatic presentation in dogs"
    OTHER_DOG = "indirect: dogs with another condition, or healthy dogs"
    HUMAN = "indirect: the human disease"
    LAB = "indirect: cell line, organoid or mouse graft"
    RULE = "a rule, not an observation"


@dataclass(frozen=True)
class Source:
    cite: str
    pmid: str | None = None
    doi: str | None = None
    url: str | None = None
    found_in: str = "English (PubMed)"

    def pointer(self) -> str:
        parts = [self.cite]
        if self.pmid:
            parts.append(f"PMID {self.pmid}")
        if self.doi:
            parts.append(f"doi:{self.doi}")
        if self.url and not self.doi:
            parts.append(self.url)
        return ", ".join(parts)


def _s(cite, pmid=None, doi=None, url=None, found_in="English (PubMed)"):
    return Source(cite, pmid, doi, url, found_in)


SOURCES: dict[str, Source] = {
    # --- the case, natural history, sites -------------------------------------------------------
    "dhawan2022": _s("Dhawan 2022, Front Oncol 12:1011969", "36439482", "10.3389/fonc.2022.1011969"),
    "dhawan2026": _s("Dhawan 2026, J Am Vet Med Assoc", "42716084", "10.2460/javma.26.06.0508"),
    "knapp2024": _s("Knapp 2024, Vet J", "38000695", "10.1016/j.tvjl.2023.106044"),
    "heng2022": _s("Heng 2022, Vet Radiol Ultrasound", "34989093", "10.1111/vru.13051"),
    "knapp2020": _s("Knapp 2020, Front Oncol 9:1493 (indexed 2019)", "32039002", "10.3389/fonc.2019.01493"),
    "mckenna2024": _s("McKenna 2024, J Vet Intern Med", "38317542", "10.1111/jvim.16994"),
    "chu2025": _s("Chu 2025, Front Vet Sci", "40351774", "10.3389/fvets.2025.1486786"),
    "charney2017": _s("Charney 2017, Vet Pathol", "27879443", "10.1177/0300985816677152"),
    "reed2013": _s("Reed 2013, Vet Pathol", "23136183", "10.1177/0300985812465326"),
    "sugiuchi2026": _s("Sugiuchi 2026, Res Vet Sci", "42636554", "10.1016/j.rvsc.2026.106374"),
    "colledge2013": _s("Colledge 2013, Vet Clin Pathol", "23614784", "10.1111/vcp.12045"),
    "hosoya2013": _s("Hosoya 2013, J Am Anim Hosp Assoc", "23690494", "10.5326/JAAHA-MS-5865"),
    "higuchi2013": _s("Higuchi 2013, J Am Vet Med Assoc", "23363282", "10.2460/javma.242.4.499"),
    "budreckis2015": _s("Budreckis 2015, J Vet Intern Med", "25940672", "10.1111/jvim.12578"),
    "debrot2022": _s("de Brot 2022, Vet Comp Oncol", "33963663", "10.1111/vco.12704"),
    "corbett2026": _s("Corbett 2026, Vet Pathol", "41879030", "10.1177/03009858261428496"),
    "delmonte2009": _s("Del Monte 2009, Cell Cycle", "19176997", "10.4161/cc.8.3.7608"),
    # --- standard care and chemotherapy ---------------------------------------------------------
    "knapp1994": _s("Knapp 1994, J Vet Intern Med", "7983623",
                    "10.1111/j.1939-1676.1994.tb03232.x"),
    "allstadt2015": _s("Allstadt 2015, J Vet Intern Med", "25619518", "10.1111/jvim.12533"),
    "knapp2000": _s("Knapp 2000, Cancer Chemother Pharmacol", "11021739", "10.1007/s002800000147"),
    "chun1996": _s("Chun 1996, J Am Vet Med Assoc", "8899023"),
    "mcmillan2011": _s("McMillan 2011, J Am Vet Med Assoc", "21985349",
                       "10.2460/javma.239.8.1084"),
    "arnold2011": _s("Arnold 2011, J Vet Intern Med", "22092632",
                     "10.1111/j.1939-1676.2011.00796.x"),
    "knapp2016": _s("Knapp 2016", "27376143", "10.3233/BLC-150044"),
    "schrempp2013": _s("Schrempp 2013, J Am Vet Med Assoc", "23683018",
                       "10.2460/javma.242.11.1534"),
    "gedon2022": _s("Gedon 2022, Vet Comp Oncol", "34878687", "10.1111/vco.12790"),
    "marconato2011": _s("Marconato 2011, J Am Vet Med Assoc", "21492043",
                        "10.2460/javma.238.8.1004"),
    "greene2007": _s("Greene 2007, J Am Vet Med Assoc", "17916030", "10.2460/javma.231.7.1056"),
    "robat2013": _s("Robat 2013, J Small Anim Pract", "23286739", "10.1111/jsap.12009"),
    "knapp1995": _s("Knapp 1995, Am J Vet Res 56:801", "7653891"),
    # --- targeted agents and the driver ---------------------------------------------------------
    "rossman2021": _s("Rossman 2021, Mol Cancer Ther", "34433660",
                      "10.1158/1535-7163.MCT-20-0893"),
    "maeda2022lap": _s("Maeda 2022, Sci Rep 12", "35027594", "10.1038/s41598-021-04229-0"),
    "maeda2026sor": _s("Maeda 2026, Sci Rep 16", "42680778", "10.1038/s41598-026-64955-1",
                       found_in="Chinese (secondary report), then confirmed on PubMed"),
    "gustafson2019": _s("Gustafson 2019, J Am Anim Hosp Assoc", "31433219",
                        "10.5326/JAAHA-MS-6905"),
    "korec2021": _s("Korec 2021, BMC Vet Res", "34600548", "10.1186/s12917-021-03027-0"),
    "thomas2023": _s("Thomas 2023, PLoS Genet", "37079639", "10.1371/journal.pgen.1010575"),
    "mochizuki2015": _s("Mochizuki 2015, PLoS One", "26053201", "10.1371/journal.pone.0129534"),
    "grassinger2019": _s("Grassinger 2019, Vet Sci", "30893857", "10.3390/vetsci6010031",
                         found_in="English (PubMed); German laboratory"),
    "bartel2024": _s("Bartel 2024, Vet Sci", "39591358", "10.3390/vetsci11110584",
                       found_in="English (PubMed); German laboratory"),
    "kitnitchee2026": _s("Kitnitchee 2026, Vet Res Commun", "41915130",
                         "10.1007/s11259-026-11177-5"),
    "tagawa2020": _s("Tagawa 2020, PLoS One", "32330187", "10.1371/journal.pone.0232365"),
    "cronise2019": _s("Cronise 2019, Mol Pharmacol", "31048548", "10.1124/mol.119.115808"),
    "elbadawy2021": _s("Elbadawy 2021, Cancer Biol Ther", "34034619",
                       "10.1080/15384047.2021.1919004"),
    "takada2024": _s("Takada 2024, Vet Comp Oncol", "38889903", "10.1111/vco.12989"),
    "vaidhyanathan2014": _s("Vaidhyanathan 2014, Drug Metab Dispos", "24875464", "10.1124/dmd.114.058339"),
    "wong2023": _s("Wong 2023, Genome Biol", "37635261", "10.1186/s13059-023-03026-4"),
    "sommer2021": _s("Sommer 2021", "38993617", "10.3233/BLC-201523"),
    "dhawan2018": _s("Dhawan 2018, PLoS Genet", "30089113", "10.1371/journal.pgen.1007571"),
    "tsuboi2019": _s("Tsuboi 2019, Vet Pathol", "30612533", "10.1177/0300985818817024"),
    "millanta2018": _s("Millanta 2018, Vet Comp Oncol", "28871659", "10.1111/vco.12345"),
    "sakai2020": _s("Sakai 2020, Vet Pathol 57:56-65", "31640537", "10.1177/0300985819879445",
                    found_in="English (PubMed); Japanese group, Univ of Tokyo"),
    "dasilva2026": _s("da Silva 2026, J Comp Pathol 231:41-48", "43085016",
                      "10.1016/j.jcpa.2026.11.005",
                      found_in="English (PubMed); Brazilian group, Sao Paulo State Univ"),
    "yu2024": _s("Yu 2024, J Vet Med Sci", "38281758", "10.1292/jvms.23-0448"),
    # --- immune agents and the microenvironment -------------------------------------------------
    "maeda2019": _s("Maeda 2019, Cancer Immunol Res", "31160277",
                    "10.1158/2326-6066.CIR-18-0751"),
    "maeda2023rev": _s("Maeda 2023, J Vet Med Sci 85:790", "37380433", "10.1292/jvms.23-0204"),
    "hicks2024": _s("Hicks 2024, Vet Comp Oncol 22:245", "38622074", "10.1111/vco.12972"),
    "morikawa2015": _s("Morikawa 2015, Neuro Oncol 17:289", "25015089", "10.1093/neuonc/nou141"),
    "elbadawy2019": _s("Elbadawy 2019, Cancer Sci 110:2806", "31254429", "10.1111/cas.14118"),
    "fouladi2013": _s("Fouladi 2013, J Neurooncol 114:173", "23836190", "10.1007/s11060-013-1166-7"),
    "joly2009": _s("Joly 2009, Vet Radiol Ultrasound 50:279", "19507391",
                   "10.1111/j.1740-8261.2009.01534.x"),
    "wouda2018": _s("Wouda 2018, Vet Comp Oncol 16:E52", "28799187", "10.1111/vco.12332"),
    "maeda2022jitc": _s("Maeda 2022, J Immunother Cancer", "35131860",
                        "10.1136/jitc-2021-003731"),
    "maeda2021": _s("Maeda 2021, Vet Pathol", "33205710", "10.1177/0300985820967449"),
    "kato2025": _s("Kato 2025, PLoS One", "40966256", "10.1371/journal.pone.0332825"),
    "maekawa2023": _s("Maekawa 2023, PLoS One", "37792729", "10.1371/journal.pone.0291727"),
    "murakami2022": _s("Murakami 2022, Vet Immunol Immunopathol", "36327941",
                       "10.1016/j.vetimm.2022.110505"),
    "muscatello2025": _s("Muscatello 2025, BMC Vet Res", "41286885",
                         "10.1186/s12917-025-05045-8"),
    "yamamoto2022": _s("Yamamoto 2022, J Anim Clin Med 31(2):67-70 (Japanese)", None, None,
                       "https://www.jstage.jst.go.jp/browse/dobutsurinshoigaku/31/2/_contents",
                       found_in="Japanese (J-STAGE)"),
    # --- delivery, constructs, local procedures -------------------------------------------------
    "abbo2010": _s("Abbo 2010, J Vet Intern Med", "20695986",
                   "10.1111/j.1939-1676.2010.0569.x"),
    "wientjes1991": _s("Wientjes 1991, Cancer Res", "1907883"),
    "wientjes1993": _s("Wientjes 1993, Cancer Res", "8324743"),
    "culp2015": _s("Culp 2015, J Vet Intern Med", "25900646", "10.1111/jvim.12594"),
    "jeon2026": _s("Jeon 2026, Vet Q", "42216429", "10.1080/01652176.2026.2679557",
                   found_in="English (PubMed); Korean referral hospital"),
    "rangel2023": _s("Rangel 2023, Sci Rep 13", "38030630", "10.1038/s41598-023-45433-4"),
    "dosanjos2020": _s("Dos Anjos 2020, Vet Res Forum", "33133468",
                       "10.30466/vrf.2020.113009.2688"),
    "dhawan2013": _s("Dhawan 2013, Cancer Res", "23204225", "10.1158/0008-5472.CAN-12-2101"),
    "szigetvari2018": _s("Szigetvari 2018, Oncotarget", "30651934", "10.18632/oncotarget.26455"),
    "hahn2012": _s("Hahn 2012, J Urol", "22099988", "10.1016/j.juro.2011.09.010"),
    "jack2020": _s("Jack 2020, Int J Cancer", "31584195", "10.1002/ijc.32719"),
    "sakai2024": _s("Sakai 2024, Vet Comp Oncol", "38502572", "10.1111/vco.12970"),
    "iizuka2020": _s("Iizuka 2020, Res Vet Sci", "33183781", "10.1016/j.rvsc.2020.10.016"),
    "cerf2012": _s("Cerf 2012, J Am Vet Med Assoc", "22171755", "10.2460/javma.240.1.51"),
    "go2026": _s("Go 2026, J Vet Intern Med", "43257719", "10.1093/jvimsj/aalag332",
                 found_in="English (PubMed); Korean university hospital"),
    "blackburn2013": _s("Blackburn 2013, J Am Vet Med Assoc", "23234283",
                        "10.2460/javma.242.1.59"),
    "mcmillan2012": _s("McMillan 2012, J Am Vet Med Assoc", "23216038",
                       "10.2460/javma.241.12.1627"),
    "berent2011": _s("Berent 2011, J Am Vet Med Assoc", "21492045", "10.2460/javma.238.8.1017"),
    "lucroy2003": _s("Lucroy 2003, Vet Comp Oncol", "19379319",
                     "10.1046/j.1476-5829.2003.00010.x"),
    "culp2021": _s("Culp 2021, J Am Vet Med Assoc", "34727073", "10.2460/javma.20.06.0324"),
    # --- radiation -------------------------------------------------------------------------------
    "gutti2026": _s("Gutti 2026, Vet Radiol Ultrasound", "42216724", "10.1111/vru.70196"),
    "malfassi2021": _s("Malfassi 2021, J Vet Med Sci", "32963177", "10.1292/jvms.19-0662"),
    "ahrens2024": _s("Ahrens 2024, Vet Comp Oncol", "38544415", "10.1111/vco.12973"),
    "clercrenaud2021": _s("Clerc-Renaud 2021, J Vet Intern Med", "33634516",
                          "10.1111/jvim.16078"),
    "walz2020": _s("Walz 2020, Vet Comp Oncol", "31811693", "10.1111/vco.12561"),
    "choy2016": _s("Choy 2016, Vet Radiol Ultrasound", "26841125", "10.1111/vru.12339"),
    "burtz2026": _s("Burtz 2026, J Vet Intern Med", "41742557", "10.1093/jvimsj/aalaf093"),
    "long2026": _s("Long 2026, AAPS J", "41851390", "10.1208/s12248-026-01214-1"),
    "gibbs2025": _s("Gibbs 2025, Am J Vet Res", "40294640", "10.2460/ajvr.24.12.0391"),
    "thudi2008": _s("Thudi 2008, Prostate", "18461562", "10.1002/pros.20776"),
    "singh2026": _s("Singh 2026, Sci Adv", "42341116", "10.1126/sciadv.aef0121"),
    "karkare2019": _s("Karkare 2019, Sci Rep", "31391495", "10.1038/s41598-019-47808-y"),
    "svatek2026": _s("Svatek 2026, JAMA", "43185215", "10.1001/jama.2026.23329"),
    "grkovski2023": _s("Grkovski 2023, J Nucl Med 64:1779-1787", "37652541",
                       "10.2967/jnumed.123.265763"),
    "nautiyal2022": _s("Nautiyal 2022, Nucl Med Commun 43:369-377", "35045551",
                       "10.1097/MNM.0000000000001535"),
    "ells2024": _s("Ells 2024, J Nucl Med 65:1264-1271", "38960712",
                   "10.2967/jnumed.124.267452"),
    "canter2017": _s("Canter 2017, J Immunother Cancer 5:98", "29254507",
                     "10.1186/s40425-017-0305-7"),
    "razmara2024": _s("Razmara 2024, J Immunother Cancer 12(4)", "38631708",
                      "10.1136/jitc-2023-007963"),
    "judge2020": _s("Judge 2020, PLoS One 15:e0224775", "32084139",
                    "10.1371/journal.pone.0224775"),
    "conti2026": _s("Conti 2026, Vet J 319:106787", "42526683", "10.1016/j.tvjl.2026.106787"),
    "weiskopf2016": _s("Weiskopf 2016, Cancer Immunol Res 4:1072-1087", "27856424",
                       "10.1158/2326-6066.CIR-16-0105"),
    "fuertes2021": _s("Fuertes 2021, Front Immunol 12:713158", "34394116",
                      "10.3389/fimmu.2021.713158"),
    "teng2022": _s("Teng 2022, Sci Rep 12:6415", "35484374", "10.1038/s41598-022-10341-6"),
    "allen2014": _s("Allen 2014, Cancer Res 74:896-907", "24285724",
                    "10.1158/0008-5472.CAN-13-1702"),
    "chan2020": _s("Chan 2020, Theranostics 10:11775-11793", "33052246", "10.7150/thno.51655"),
    "wells2013": _s("Wells 2013, PLoS One 8:e54464", "23365669", "10.1371/journal.pone.0054464"),
    "beddowes2017": _s("Beddowes 2017, J Clin Oncol 35:1778-1785", "28388291",
                       "10.1200/JCO.2016.71.3230"),
    "chanpy2022": _s("Chan 2022, Pigment Cell Melanoma Res 35:461-470", "35466524",
                     "10.1111/pcmr.13042"),
    # --- surgery ---------------------------------------------------------------------------------
    "takahashi2025": _s("Takahashi 2025, Can Vet J 66:318", "40070938"),
    "aoki2021": _s("Aoki 2021, J Jpn Vet Med Assoc 74:433-438 (Japanese)", None, None,
                   "https://jvma-vet.jp/mag/07407/c1.pdf", found_in="Japanese (JVMA)"),
    "marvel2017": _s("Marvel 2017, Vet Comp Oncol", "28217972", "10.1111/vco.12286"),
    "goraya2026": _s("Goraya 2026, J Am Vet Med Assoc", "41831399", "10.2460/javma.25.11.0721"),
    "bennett2018": _s("Bennett 2018, Vet Surg", "29400404", "10.1111/vsu.12768"),
    # --- other species and other dogs -----------------------------------------------------------
    "brodbelt2008": _s("Brodbelt 2008, Vet Anaesth Analg", "18466167",
                       "10.1111/j.1467-2995.2008.00397.x"),
    "james2012": _s("James 2012, N Engl J Med", "22512481", "10.1056/NEJMoa1106106"),
    "powles2024": _s("Powles 2024, N Engl J Med", "38446675", "10.1056/NEJMoa2312117"),
    "odonnell2023": _s("O'Donnell 2023, J Clin Oncol", "37369081", "10.1200/JCO.22.02887"),
    "hoimes2023": _s("Hoimes 2023, J Clin Oncol", "36041086", "10.1200/JCO.22.01643"),
    "sheng2024": _s("Sheng 2024, J Clin Oncol", "37988648", "10.1200/JCO.22.02912"),
    "zhou2025": _s("Zhou 2025, Ann Oncol", "39662628", "10.1016/j.annonc.2024.12.002"),
    "balar2017": _s("Balar 2017, Lancet Oncol", "28967485", "10.1016/S1470-2045(17)30616-2"),
    "mason2025": _s("Mason 2025, Mol Ther", "39955616", "10.1016/j.ymthe.2025.02.023"),
    "doyle2021": _s("Doyle 2021, Transl Oncol", "34419682", "10.1016/j.tranon.2021.101205"),
    # --- rules -----------------------------------------------------------------------------------
    "owner": _s("the owner's standing rules for every line (project instructions, CLAUDE.md)",
                found_in="not a literature source"),
    "this_ledger": _s("computed in this package from entries of this ledger",
                      found_in="not a literature source"),
}


@dataclass(frozen=True)
class Fact:
    key: str
    value: object
    unit: str
    kind: Kind
    source: str | tuple[str, ...]
    scope: Scope
    n: int | None = None
    direction: str | None = None
    note: str = ""

    def sources(self) -> tuple[str, ...]:
        return (self.source,) if isinstance(self.source, str) else tuple(self.source)

    def pointer(self) -> str:
        return "; ".join(SOURCES[s].pointer() for s in self.sources())

    def share(self) -> float:
        """For a (count, of) entry, the proportion."""
        k, of = self.value  # type: ignore[misc]
        return k / of


FACTS: dict[str, Fact] = {}


def _f(key, value, unit, kind, source, scope, n=None, direction=None, note=""):
    if key in FACTS:
        raise KeyError(f"duplicate ledger key {key!r}")
    FACTS[key] = Fact(key, value, unit, kind, source, scope, n, direction, note)


M, D, T, CA, PS = (Kind.MEASURED, Kind.DERIVED, Kind.TRANSFERRED, Kind.CLASS_ASSUMPTION,
                   Kind.PROJECT_STANDARD)
CASE, CLIN, PROS, DOG, HUM, LAB, RULE = (Scope.CASE, Scope.CLINICAL, Scope.PROSTATE,
                                         Scope.OTHER_DOG, Scope.HUMAN, Scope.LAB, Scope.RULE)

# ---------------------------------------------------------------------------------------------
# The case under analysis: the tumour found by screening (120 dogs of a predisposed breed, every
# six months for three years).
# ---------------------------------------------------------------------------------------------
_f("case.detected", (32, 120), "dogs with a biopsy-confirmed tumour and no urinary signs", M,
   "dhawan2022", CASE, 120)
_f("case.invasive", (29, 32), "tumours invasive at detection", M, "dhawan2022", CASE, 32)
_f("case.volume_cm3", 1.1, "cm3, median (range 0.04 to 10.2)", M, "dhawan2022", CASE, 32)
_f("case.muscle_or_deeper", (29, 32), "stage T2 (27) or T3 (2); T1 in 3", M, "dhawan2022", CASE, 32)
_f("case.node_or_distant_on_imaging", (0, 32), "dogs", M, "dhawan2022", CASE, 32,
   note="Every dog was N0M0 at detection. Imaging-negative is not cell-negative; see "
        "case.distant_at_death.")
_f("case.trigone", (22, 32), "tumours involving the trigone", M, "dhawan2022", CASE, 32)
_f("case.multifocal", (14, 32), "dogs with more than one site in the bladder", M, "dhawan2022",
   CASE, 32)
_f("case.distant_at_death", 0.26, "share of dogs with distant spread at death", M, "dhawan2022",
   CASE, None, note="The source gives the share; the count was not in the text read.")
_f("case.survival_days", 615, "days, median overall survival on a COX inhibitor alone "
   "(range 109 to 1,739)", M, "dhawan2022", CASE, 24)
_f("case.progression_free_days", 304, "days, median (range 87 to 1,659)", M, "dhawan2022", CASE, 24)
# THE SAME TWO NUMBERS, DECLARED AS FIGURES. They were already here, inside the unit STRING of the
# fact above, where no guard and no computation could reach them -- and the survival layer that
# needed them was getting its curve SHAPE from a different cohort instead. The first and last event
# of 24 dogs are order statistics, so they pin the shape of the comparator's own curve.
_f("case.survival_range_days", (109.0, 1739.0), "days, first and last survival time among the 24 "
   "dogs of the comparator arm", M, "dhawan2022", CASE, 24,
   direction="the LAST time may be censored (the paper censors dogs alive and progression-free at "
             "the end of the study), so the tail point is a lower bound on survival there and the "
             "FIRST time carries the weight")
_f("case.luminal", (10, 16), "tumours of the luminal subtype (6 basal)", M, "dhawan2022", CASE, 16)
_f("field.mutant_urine_without_tumour", (33, 80), "dogs with the driver mutation in urine and "
   "neither dysplasia nor tumour", M, "dhawan2022", CASE, 80)
_f("field.mutant_urine_without_tumour_followup", (12, 66), "tumour-free dogs, extended follow-up",
   M, "dhawan2026", CASE, 66)
_f("field.incidence_three_years", (32, 120), "screened dogs aged 6 or more developing a tumour in "
   "3 years", M, "knapp2024", CASE, 120)
_f("field.incidence_extended", (41, 120), "screened dogs with a tumour on extended follow-up", M,
   "dhawan2026", CASE, 120)
_f("field.new_site_after_benign_nodule", (3, 8), "dogs with a benign apex nodule that later grew a "
   "tumour elsewhere in the bladder, 8 to 53 months on", M, "heng2022", CASE, 8)

# ---------------------------------------------------------------------------------------------
# Where the disease is found at the end of standard care (necropsy of 137 dogs diagnosed on
# clinical signs). Indirect for the case, and a CEILING on what is occupied at detection.
# ---------------------------------------------------------------------------------------------
_NECROPSY = {
    "any_spread": 0.67, "node_any": 0.42, "node_regional": 0.29, "node_thoracic": 0.12,
    "node_other": 0.01, "distant_any": 0.58, "lung": 0.50, "bone": 0.11, "liver": 0.07,
    "kidney": 0.07, "adrenal": 0.06, "skin": 0.06, "spleen": 0.04, "heart": 0.04, "gut": 0.02,
    "brain": 0.015,
}
for _k, _v in _NECROPSY.items():
    _f(f"necropsy.{_k}", _v, "share of 137 dogs at necropsy", M, "knapp2020", CLIN, 137,
       direction="ceiling for occupancy at detection: these dogs died of the disease")
_f("site.urethra_extension", 0.50, "share with urethral extension (the source says 'over half')",
   M, "knapp2020", CLIN, None)
_f("site.prostate_in_males", 0.29, "share of male dogs with prostatic involvement", M, "knapp2020",
   CLIN, None)
_f("site.prostatic_duct_extension", (17, 39), "male dogs with spread along the prostatic ducts", M,
   "debrot2022", CLIN, 39)
_f("site.location_series", {"neck or trigone": 41, "apex": 26, "prostate": 10, "urethra": 7},
   "dogs by primary location", M, "chu2025", CLIN, 84)
_f("site.spread_at_diagnosis", (10, 84), "dogs with spread at diagnosis (4 peripheral nodes, "
   "4 lung, 2 lumbar spine)", M, "chu2025", CLIN, 84)
_f("site.nodes_at_enrolment", (24, 86), "dogs with nodal spread at trial entry", M, "maeda2022lap",
   CLIN, 86)
_f("site.lung_at_enrolment", (5, 86), "dogs with lung spread at trial entry", M, "maeda2022lap",
   CLIN, 86)
_f("site.bone_confirmed", (17, 188), "dogs with histologically confirmed skeletal spread, mainly "
   "vertebrae", M, "charney2017", CLIN, 188)
_f("site.bone_ct_plus_necropsy", (3, 21), "dogs, whole-body CT at euthanasia plus necropsy", M,
   "charney2017", CLIN, 21)
_f("site.skin_course", 90, "days, median survival once skin spread is found; no remission in 12 "
   "dogs", M, "reed2013", CLIN, 12)
_f("site.eye_case", (1, 1), "dog with corneal spread among 14 sites at necropsy", M,
   "sugiuchi2026", CLIN, 1)
_f("site.joint_case", (1, 1), "dog with spread to several joints", M, "colledge2013", CLIN, 1)
_f("site.upper_tract_obstruction", (22, 53), "dogs with a dilated ureter and kidney at the time of "
   "bladder removal", M, "aoki2021", CLIN, 53)
_f("site.wall_seeding_after_cystotomy", (18, 177), "dogs developing abdominal wall tumour after a "
   "cystotomy", M, "higuchi2013", CLIN, 177)
_f("site.wall_seeding_without_cystotomy", (6, 367), "dogs developing abdominal wall tumour with no "
   "cystotomy", M, "higuchi2013", CLIN, 367)
_f("site.wall_seeding_course", 57, "days, median survival once abdominal wall tumour is found; no "
   "remission in 18 treated dogs", M, "higuchi2013", CLIN, 18)
_f("site.needle_tract_seeding_case", (1, 1), "dog seeded at both kidney puncture sites two weeks "
   "after antegrade ureteral stenting", M, "hosoya2013", CLIN, 1)
_f("site.infection_during_treatment", (47, 85), "dogs with at least one positive urine culture "
   "during treatment", M, "budreckis2015", CLIN, 85)

# ---------------------------------------------------------------------------------------------
# What kills the dog under standard care (59 treated dogs).
# ---------------------------------------------------------------------------------------------
_f("death.tumour", (50, 59), "dogs euthanised or dead because of the tumour", M, "mckenna2024",
   CLIN, 59)
_f("death.local_progression", (31, 50), "tumour deaths caused by local progression", M,
   "mckenna2024", CLIN, 50)
_f("death.obstruction", (24, 31), "local-progression deaths with complete or partial urinary "
   "obstruction", M, "mckenna2024", CLIN, 31)
_f("death.metastasis", (19, 50), "tumour deaths caused by distant spread", M, "mckenna2024",
   CLIN, 50)
_f("death.survival_clinical_days", 339, "days, median overall survival (interquartile range 112 "
   "to 505)", M, "mckenna2024", CLIN, 59)
_f("death.survival_clinical_iqr", (112, 505), "days", M, "mckenna2024", CLIN, 59)

_f("obstruction.stent_relief", (41, 42), "dogs whose urethral obstruction resolved with a stent", M,
   "blackburn2013", CLIN, 42)
_f("obstruction.stent_severe_incontinence", (11, 42), "dogs severely incontinent after a urethral "
   "stent", M, "blackburn2013", CLIN, 42)
_f("obstruction.stent_survival_days", 78, "days, median survival after a urethral stent (range 7 "
   "to 536)", M, "blackburn2013", CLIN, 42)
_f("obstruction.stent_early_death", (1, 19), "dogs euthanised within two days of stent placement, "
   "before discharge", M, "mcmillan2012", CLIN, 19)
_f("obstruction.ureteral_stent_survival_days", 57, "days, median survival after a ureteral stent "
   "(range 7 to 337); all 12 dogs discharged", M, "berent2011", CLIN, 12)
_f("obstruction.radiation_relief", (15, 25), "obstructed dogs relieved by radiation, temporarily "
   "in about a quarter of them", M, "burtz2026", CLIN, 25)
_f("obstruction.upper_tract_survival_days", (161, 301), "days, median survival with and without a "
   "dilated ureter and kidney at bladder removal", M, "aoki2021", CLIN, 53)
_f("infection.kidney_after_diversion", (11, 20), "dogs with kidney infection in the long term "
   "after whole-bladder removal and diversion", M, "takahashi2025", CLIN, 20)
_f("kidney.failure_after_diversion", (5, 20), "dogs with chronic kidney disease in the long term "
   "after whole-bladder removal", M, "takahashi2025", CLIN, 20)
_f("surgery.whole_bladder_death", (1, 21), "dogs dying around whole-bladder removal (kidney "
   "injury)", M, "takahashi2025", CLIN, 21)
_f("surgery.whole_bladder_tumour_deaths", (11, 16), "deaths after whole-bladder removal that were "
   "still caused by the tumour", M, "takahashi2025", CLIN, 16)
_f("surgery.whole_bladder_survival_days", 205, "days, median survival after whole-bladder removal "
   "in the largest series (range 5 to 3,089)", M, "aoki2021", CLIN, 64)
_f("radiation.permanent_incontinence", (16, 51), "dogs permanently incontinent after 57 Gy in 20 "
   "fractions with chemotherapy, at a median of 70 days", M, "clercrenaud2021", CLIN, 51)
_f("kidney.cisplatin_toxicosis", (5, 14), "dogs with moderate to severe kidney toxicosis on "
   "cisplatin with a COX inhibitor", M, "greene2007", CLIN, 14)

_f("obstruction.laser_improved", (25, 27), "dogs clinically improved after holmium laser removal of "
   "obstructing tissue, with no major complication of the procedure", M, "go2026", CLIN, 27)
_f("obstruction.laser_survival_days", 380, "days, median survival after diode laser removal in dogs "
   "with obstruction or impending obstruction (range 11 to 1,906); tumour spread within the "
   "tract and to the urethrostomy site among the complications", M, "cerf2012", CLIN, 38)
_f("incontinence.after_prostate_removal", (8, 23), "dogs permanently incontinent after removal of "
   "the whole prostate; none of 25 died around the operation", M, "bennett2018", PROS, 23)
_f("bone.antiresorptive_is_not_a_kill", "zoledronate cut bone destruction but not the number or "
   "size of bone deposits", "", T, "thudi2008", LAB,
   direction="canine prostate tumour cells in a mouse; transferred as a MITIGATION of the skeletal "
             "event only. It cannot be credited as a kill, which is the direction the study itself "
             "shows.")
_f("anaesthesia.death_healthy", (0.0005, 0.0133), "share of dogs dying within 48 hours of "
   "anaesthesia: healthy (ASA 1 to 2) and sick (ASA 3 to 5)", M, "brodbelt2008", DOG, 98036)

# ---------------------------------------------------------------------------------------------
# Escape-route prevalences and rates.
# ---------------------------------------------------------------------------------------------
_DRIVER_SERIES = {  # (dogs with the V595E driver mutation, tumours tested)
    "mochizuki2015": (30, 45), "gedon2022": (51, 79), "maeda2022lap": (63, 86),
    "grassinger2019": (29, 65), "kitnitchee2026": (11, 23), "bartel2024": (17, 22),
    "maeda2026sor": (27, 43), "tagawa2020": (11, 15),
}
for _src, (_k, _n) in _DRIVER_SERIES.items():
    _f(f"driver.present.{_src}", (_k, _n), "tumours carrying the driver mutation", M, _src,
       CLIN, _n)
_f("driver.terriers", (11, 15), "terrier tumours carrying the driver mutation (18 of 50 in "
   "other breeds)", M, "grassinger2019", CLIN, 15,
   note="The case is a predisposed terrier breed, so this is the nearest series to it.")
_f("driver.alternative_lesion_in_negative", (13, 28), "driver-negative tumours carrying a short "
   "deletion in the same pathway instead (7 in the same gene, 6 one step downstream)", M,
   "thomas2023", CLIN, 28)
_f("driver.raf_inhibitor_response", (9, 24), "dogs in partial remission on a RAF inhibitor, all "
   "driver-positive; none complete", M, "rossman2021", CLIN, 24)
_f("driver.raf_inhibitor_pfi_days", 181, "days, median progression-free interval", M,
   "rossman2021", CLIN, 24)
_f("driver.raf_inhibitor_new_skin_tumours", 0.18, "share of dogs growing new squamous skin tumours "
   "or papillomas on the RAF inhibitor", M, "rossman2021", CLIN, None)
_f("her2.positive.trial", (29, 44), "tumours overexpressing HER2 (12 amplified)", M,
   "maeda2022lap", CLIN, 44)
_f("her2.positive.tsuboi", (14, 23), "tumours scoring 2+ or 3+", M, "tsuboi2019", CLIN, 23)
_f("her2.positive.millanta", (13, 23), "tumours positive", M, "millanta2018", CLIN, 23)
_f("cox.progression_as_best_response", (20, 76), "dogs progressing as best response on a COX "
   "inhibitor alone (Tokyo 10 of 42, Purdue 10 of 34)", M, ("maeda2022lap", "knapp1994"), CLIN, 76)
_f("immune.hot", (15, 33), "tumours with an immune-infiltrated signature", M, "knapp2020", CLIN, 33)
_f("immune.phenotype", {"inflamed": 40, "excluded": 7, "desert": 2}, "tumours by infiltrate "
   "pattern", M, "muscatello2025", CLIN, 49)
_f("immune.pdl1_positive", (11, 49), "tumours positive for PD-L1", M, "muscatello2025", CLIN, 49)
_f("immune.b7h4_high", (18, 50), "tumours with medium or high B7-H4", M, "knapp2020", CLIN, 50)
_f("immune.luminal", (29, 56), "luminal tumours (27 basal); luminal is the non-infiltrated "
   "subtype and the commoner one in high-risk breeds", M, "sommer2021", CLIN, 56)
_f("lineage.divergent", (16, 31), "tumours with divergent differentiation (8 glandular, "
   "4 sarcomatoid, 2 squamous, 2 other)", M, "corbett2026", CLIN, 31)
_f("lineage.sarcomatoid", (4, 31), "sarcomatoid tumours", M, "corbett2026", CLIN, 31)
_f("vinca.response", (10, 28), "dogs in partial remission on vinblastine alone, mostly pretreated "
   "(4 progressing as best response)", M, "arnold2011", CLIN, 28)
_f("platinum.response", (3, 24), "dogs in remission on cisplatin alone (0 of 8 and 3 of 16)", M,
   ("knapp2000", "chun1996"), CLIN, 24)
_f("platinum.progression", (13, 24), "dogs progressing by day 42 on cisplatin alone", M,
   ("knapp2000", "chun1996"), CLIN, 24)
_f("anthracenedione.response", (2, 26), "dogs in remission on mitoxantrone with a COX inhibitor, "
   "randomised arm (6 progressing)", M, "allstadt2015", CLIN, 26)
_f("radiation.sensitivity_spread", (0.55, 7.6), "Gy, range across dogs of the single dose halving "
   "organoid viability", M, "long2026", LAB, None,
   direction="organoids of canine tumours; the spread, about 14-fold, is the measured quantity")
_f("depth.halving_distance_um", 500, "micrometres over which intravesical mitomycin halves in the "
   "dog bladder wall, between 50 and 2,000 micrometres deep", M, "wientjes1991", DOG, 24,
   note="The measured proxy for 'reaches the muscle layer' (rule 14): thin slices cut parallel to "
        "the lining after a clinical instillation.")
_f("depth.surface_ug_per_g", 24, "ug/g just under the lining, median (range 2 to 275)", M,
   "wientjes1991", DOG, 24)
_f("depth.at_2000um_ug_per_g", 1, "ug/g at 2,000 micrometres, median", M, "wientjes1991", DOG, 24)
_f("margin.positive", (31, 57), "bladders removed whole with tumour at the cut edge", M,
   "aoki2021", CLIN, 57)
_f("margin.recurrence_after_partial", (12, 30), "animals with local recurrence after partial "
   "bladder removal (20 dogs, 10 cats)", M, "goraya2026", CLIN, 30)
_f("resistance.lapatinib_pfs_days", 193, "days, median progression-free survival", M,
   "maeda2022lap", CLIN, 44)
_f("resistance.sorafenib_pfs_days", 175, "days, median progression-free survival", M,
   "maeda2026sor", CLIN, 43)
_f("resistance.anti_ccr4_pfs_days", 228, "days, median progression-free survival", M,
   "maeda2023rev", CLIN, 32)
_f("resistance.mek_rebound_hours", 24, "hours by which pathway signalling rebounds after a MEK or "
   "RAF inhibitor in canine lines", M, "cronise2019", LAB, None)

_f("resistance.late_progression_days", 1659, "days, the longest progression-free interval on a COX "
   "inhibitor alone before the tumour grew again", M, "dhawan2022", CASE, 24,
   note="Regrowth after four and a half years of control is what sleeping cells look like.")
_f("resistance.mek_arrest", "arrests the cell cycle with little cell death in organoids grown from "
   "dogs' tumours, and pushes basal cells toward the luminal type", "qualitative finding", M,
   "elbadawy2021", LAB)
_f("resistance.mek_any_driver_status", "every canine line tested, with or without the driver "
   "mutation, is sensitive to MEK inhibition below 7 nM, while driver-positive lines are "
   "insensitive to a type I RAF inhibitor above 5 uM", "qualitative finding", M, "cronise2019", LAB)
_f("resistance.erbb_bypass", "ErbB receptors and ligands are raised, and a pan-ErbB inhibitor "
   "synergises with RAF and with MEK inhibition, including in the driver-negative line",
   "qualitative finding", M, "cronise2019", LAB)
_f("immune.failure_at_progression", "T cells enter the tumour in the first month on the RAF "
   "inhibitor and the immune signature is lost at progression", "qualitative finding", M,
   "rossman2021", CLIN)
_f("immune.low_mutation_burden", "lower mutation rate than the human disease and no APOBEC "
   "signature; mismatch-repair loss (both copies of MSH2) in a subset", "qualitative finding", M,
   "wong2023", CLIN, 87)
_f("immune.tp53_driver", "TP53 is among the recurrently mutated driver genes", "qualitative "
   "finding", M, "wong2023", CLIN, 87)
_f("immune.lactate_shield", "a HER2 to AKT to glycolysis axis exports lactate through MCT4, which "
   "drives regulatory T cells and suppresses interferon; MCT4 level tracks regulatory T-cell "
   "infiltration", "qualitative finding", M, "kato2025", LAB)
_f("immune.excluded", (7, 49), "tumours with T cells held at the edge (immune-excluded)", M,
   "muscatello2025", CLIN, 49)
_f("immune.driver_recruits_tregs", "the driver mutation raises tumour CCL17, which recruits "
   "regulatory T cells through CCR4", "qualitative finding", M, "maeda2021", CLIN)
_f("immune.cx3cl1_hazard_ratio", 0.39, "hazard ratio for death with high tumour CX3CL1 on "
   "sorafenib (the chemokine that draws in myeloid suppressor cells)", M, "maeda2026sor", CLIN, 43)
_f("vascular.hypertension_hazard_ratio", 0.41, "hazard ratio for death in dogs whose blood "
   "pressure rose on sorafenib", M, "maeda2026sor", CLIN, 43,
   note="The benefit follows an on-target vascular effect and not the driver mutation.")
_f("vascular.driver_not_predictive", "the driver mutation (27 of 43 dogs) was not associated with "
   "response or progression-free survival on sorafenib, nor with any outcome on lapatinib",
   "qualitative finding", M, ("maeda2026sor", "maeda2022lap"), CLIN)
_f("radiation.low_oxygen_marker_not_raised", (10, 10), "tumours compared with ten normal bladders: "
   "the low-oxygen marker HIF-1 alpha was not differentially expressed", M, "gibbs2025", CLIN, 10)
_f("radiation.obstruction_without_regrowth", (2, 14), "dogs euthanised for urethral obstruction "
   "with no tumour progression after chemoradiation", M, "ahrens2024", CLIN, 14)
_f("reach.arterial_bladder_volume_fell", (29, 29), "dogs whose bladder or urethral tumour shrank "
   "four weeks after embolisation with carboplatin", M, "jeon2026", CLIN, 29)
_f("reach.arterial_prostate_volume_fell", (20, 20), "dogs whose prostate shrank 30 days after "
   "arterial embolisation", M, "culp2021", PROS, 20)
_f("reach.folate_conjugate_in_deposits", "scintigraphy showed conjugate uptake in the primary and "
   "in nodal and lung deposits", "qualitative finding", M, "dhawan2013", CLIN)
# THE BRAIN ROW, ANSWERED BY ITS PROXY RATHER THAN LEFT AS AN ABSENCE (rule 14). "Can the drug
# reach the brain" has an operational form someone has already assayed: a concentration measured in
# RESECTED brain tumour tissue, and a target-engagement readout in the same tissue. Both exist, for
# an agent in the reported programme, and both run AGAINST the programme.
_f("reach.lapatinib_in_resected_brain_deposit", (1.0, 6.5), "micromolar, median range measured by "
   "mass spectrometry in surgically resected brain deposits, dosed 2 to 5 days before surgery; "
   "tumour-to-serum ratio varied 0.19 to 9.8", M, "morikawa2015", HUM, 4)
_f("reach.lapatinib_tumour_to_plasma_behind_an_intact_barrier", (0.10, 0.20), "fraction of plasma "
   "reached in PRIMARY central nervous system tumours, which unlike a metastasis are not a leaky "
   "deposit", M, "fouladi2013", HUM, 8)
_f("reach.lapatinib_target_engagement_in_brain_tumour", (0, 8), "patients with any detectable "
   "inhibition of the target pathway in resected tumour, by western blot on fresh tissue. A "
   "NEGATIVE in the compartment at issue is evidence about that compartment, not a missing number",
   M, "fouladi2013", HUM, 8)
_f("reach.mek_inhibitor_brain", 5, "fold rise in brain-to-plasma ratio of the MEK inhibitor when "
   "both efflux pumps are deleted in mice", M, "vaidhyanathan2014", LAB,
   direction="shows the drug is pumped out of the normal brain; a floor on the barrier, not a level")

# ---------------------------------------------------------------------------------------------
# Project standards (rules, not observations).
# ---------------------------------------------------------------------------------------------
_f("alpha.complete_elimination", (0.40, 0.80), "share of animals with the tumour eliminated, and "
   "share surviving, under a folate-addressed alpha-particle therapy", T, "singh2026", LAB,
   direction="a mouse xenograft of another tumour: transferred for the MECHANISM (double-strand "
             "breaks, which do not require a cell to divide) and NOT for the rate, which is swept")
_f("alpha.kills_without_division", "double-stranded DNA damage in the tumour and no obvious "
   "toxicity in normal tissue", "", T, "singh2026", LAB,
   direction="the property being transferred is that the kill does not need the cell to divide, "
             "which is what the sleeping-cell route turns on")
_f("radioconjugate.canine_target_and_safety", "an antibody-delivered radionuclide slowed canine-"
   "relevant tumours with no local or systemic toxicity, and the target was present on randomly "
   "selected canine tumours", "", T, "karkare2019", DOG,
   direction="another canine tumour: transferred as evidence that the DELIVERY is feasible in a "
             "dog, not as a kill rate for this disease")
_f("vaccine.bcg_human_randomised", (104, 327), "patients with recurrence or death on intravesical "
   "BCG at a median of 4.6 years, in a 1,000-patient randomised trial", M, "svatek2026", HUM, 984,
   note="NON-muscle-invasive disease only: a different state from the case under analysis.")

# --- what an addressed radionuclide actually deposits in a deposit (the deciding number) -------
# Rule 14: the measurable proxy for "how hard can an addressed radionuclide hit a distant deposit"
# is the ABSORBED DOSE MEASURED IN A LESION, and it has been measured, lesion by lesion, in people.
# Rule 15, the written comparison, carried on every one of these three figures:
#   address      PSMA on a prostate deposit vs the folate receptor on these deposits. Uptake per
#                gram is not shown equal, so the figures are transferred as a RANGE, never a floor.
#   particle     beta (the measured agent) vs alpha (the candidate). Per Gy an alpha does 3-5x the
#                biological damage, which pushes the transferred quantity UP; but an alpha travels
#                a few cell diameters, so a deposit whose receptor is patchy is dosed less evenly,
#                which pushes it DOWN. Both directions are carried, and the sweep uses the LOW end
#                of the alpha advantage.
#   species      a dog's neutrophils carry the folate receptor and a person's prostate-antigen
#                agent does not touch marrow the same way, so the MARROW figure below is a FLOOR
#                for the dog, not an estimate -- it is the limiting organ and the direction is
#                against the candidate.
#   lesion size  the measured lesions were 0.4-1.7 cm3, which is the size class of the deposits at
#                issue here, so this one property IS matched rather than transferred.
_f("alpha.lesion_dose_per_cycle_gy", (8.3, 58.2), "Gy absorbed by a tumour deposit from ONE cycle "
   "of an addressed radionuclide, measured lesion by lesion (median 27.7)", T, "grkovski2023", HUM,
   9, direction="people, a beta emitter, a different address: transferred as the RANGE an addressed "
                "radionuclide can deposit in a small deposit, which is the quantity the open route "
                "turns on. Neither end is tuned and the low end is used for the verdict.")
_f("alpha.lesion_dose_per_gbq", (2.71, 10.94), "Gy per GBq delivered to a tumour lesion, median "
   "across 17 dosimetry studies", T, "nautiyal2022", HUM,
   direction="the same transfer as above, from a systematic review rather than one cohort: it "
             "widens the range rather than narrowing it, so it is carried as the wider bound")
_f("alpha.pooled_lesion_dose_per_gbq", 4.19, "Gy per GBq, pooled soft-tissue lesion dose across 29 "
   "studies and 535 patients", T, "ells2024", HUM, 535,
   direction="the central value of the same quantity; used to check that the swept range contains "
             "the pooled estimate, not to replace the range")
_f("alpha.marrow_dose_per_gbq", 0.24, "Gy per GBq to the marrow, pooled across 12 studies", T,
   "ells2024", HUM, 183,
   direction="a FLOOR for a folate-addressed agent in a dog, because canine neutrophils carry the "
             "folate receptor and the prostate antigen is not on human marrow: the limiting organ "
             "is worse in the dog than this figure, never better")

# --- the two killing mechanisms the escape ledger had no route against -----------------------
# Found by auditing the route list against the list of ways a tumour cell can be KILLED, rather
# than against the list of ways a treatment fails. Both of these kill a cell that is NOT dividing
# and that shows no antigen a T cell can read, which is why their absence mattered.
_f("nk.killing_after_radiation", 0.80, "share of canine tumour cells killed by expanded dog natural "
   "killer cells at ten killers per target, after radiation, rising with radiation dose", T,
   "canter2017", LAB,
   direction="canine cells but another tumour and a dish: transferred for the MECHANISM, that the "
             "killing needs neither an antigen nor a dividing target, and NOT as a rate in a dog")
_f("nk.killing_cik_at_ten_to_one", 0.615, "share of canine tumour cells killed by cytokine-induced "
   "killer cells at ten per target, mean over seven lines", T, "conti2026", LAB,
   direction="a second canine measurement of the same mechanism in another tumour; it is LOWER "
             "than the first, and the lower figure is the one carried")
_f("nk.metastasis_free_at_6_months", (5, 10), "dogs free of metastasis six months after focal "
   "radiation with transfer of their own natural killer cells into the tumour (one lived 17.9 "
   "months)", M, "canter2017", DOG, 10,
   note="The OUTCOME anchor for this mechanism in a live dog. Another tumour, and given WITH "
        "radiation, which this line's programme also contains.")
_f("nk.first_in_dog_safety", "no serious adverse events in first-in-dog trials of expanded natural "
   "killer cells, given both from the dog itself and from another dog", "qualitative finding", M,
   "razmara2024", DOG,
   note="Two independent groups have now dosed this in live dogs, which is what puts the mechanism "
        "in the exists-today tier rather than the near-future one.")
_f("nk.activating_receptor_low", "low absolute expression of the activating receptor NKG2D, and of "
   "CD3 and CD8, in untreated canine tumour tissue", "qualitative finding", M, "judge2020", DOG, 10,
   note="The ESCAPE against this mechanism, measured in canine tumour tissue: the killer arrives "
        "and finds little to trigger it. Another tumour, so indirect for this case.")
_f("phagocytosis.cd47_axis_conserved", "the canine CD47/SIRP-alpha 'do not eat me' axis is "
   "conserved biochemically and functionally, and high-affinity SIRP-alpha variants antagonise "
   "canine CD47 and stimulate eating of canine cancer cells", "qualitative finding", M,
   "weiskopf2016", DOG,
   note="The escape AND its antagonist, both shown on canine material. This is why eating by "
        "macrophages is now a kill mechanism in the audit with a route against it.")
_f("phagocytosis.cd47_with_antibody", (12, 12), "mice bearing canine tumour cured by blocking the "
   "'do not eat me' signal together with a canine antibody against the tumour (100%); the blockade "
   "worked alone as well", T, "weiskopf2016", LAB, 12,
   direction="a mouse carrying canine cells: transferred for the MECHANISM and for the synergy "
             "with an antibody, never as a cure rate in a dog. The denominator is the reported "
             "100% of a mouse cohort and is NOT used as a kill rate anywhere.")

_f("nk.ligand_shedding_decoy", "the flags that switch a natural killer cell on are shed from the "
   "cell surface as soluble forms, which both strips the surface and blunts the receptor",
   "qualitative finding", T, "fuertes2021", HUM,
   direction="human tumours, reviewed: transferred as a MECHANISM that would reduce the killer "
             "cell's effect, so it counts AGAINST the programme and is carried for that reason. "
             "Not measured in this tumour in any species.")

_f("standard.horizon_days", 3650, "days: 'looking for 10+ years of durability'", PS, "owner", RULE)
_f("standard.organ_budget", 0.33, "probability of one or more serious events in an organ over the "
   "WHOLE course", PS, "owner", RULE,
   note="The project's one-in-three serious-event budget, a hard gate over the whole course.")
# BETWEEN-DOG SENSITIVITY TO THE DRUGS IS MEASURED TO EXIST, which is the drug analogue of the
# tenfold radiosensitivity spread this line already carries. Organoids grown from the urine of
# individual affected dogs were tested against four agents this catalogue holds, and the response was
# "markedly different in each" organoid.
_f("standard.drug_sensitivity_varies_between_dogs", True, "organoids from individual affected dogs "
   "responded markedly differently to cisplatin, vinblastine, gemcitabine and a COX inhibitor in a "
   "cell-viability assay", M, "elbadawy2019", LAB, 4,
   direction="the EXISTENCE of the spread is measured; its SIZE is not transferable to this "
             "model's rates -- see assay.viability_readout_days and "
             "what_a_three_day_assay_can_resolve(), which show the assay has no power at any rate "
             "in this catalogue")
# THE PER-ORGANOID COUNTS, read off the paper's own text rather than its figures. Four organoids,
# each from one affected dog, each agent at the concentrations given. These are COUNTS OF DOGS in
# whom an agent or a pair did something, which is the quantity a per-dog cut needs.
_f("assay.organoids_responding", {"piroxicam": (0, 4), "gemcitabine": (1, 4), "cisplatin": (4, 4),
                                  "vinblastine": (4, 4)}, "organoids of four with any effect on "
   "viability at the tested concentrations (piroxicam 0.1-10 uM, gemcitabine 1-100 nM, cisplatin "
   "0.1-100 uM, vinblastine 0.01-10 nM)", M, "elbadawy2019", LAB, 4,
   direction="cisplatin and vinblastine fell dose-dependently in all four; gemcitabine in one; "
             "piroxicam in none")
_f("assay.organoids_gaining_from_a_pair", {"gemcitabine+cisplatin": (3, 4),
                                           "piroxicam+cisplatin": (2, 4),
                                           "gemcitabine+vinblastine": (3, 4),
                                           "piroxicam+vinblastine": (1, 4)},
   "organoids of four in which the pair beat the single agent significantly", M, "elbadawy2019",
   LAB, 4,
   note="One organoid (the fourth) gained from NONE of the four pairs. That dog is the "
        "unfavourable end of the per-dog spread, and it is a count, not an extrapolation.")
_f("assay.viability_readout_days", 3.0, "days of drug exposure before viability is read", M,
   "elbadawy2019", LAB, 4,
   direction="this is what bounds the transfer: a rate of 0.0095/day moves viability by 2.8% over "
             "three days, inside the assay's own error, so a NEGATIVE in this assay is not "
             "evidence against a rate this model uses")
# HER2 IS THE ONE TARGET IN THIS CATALOGUE WHOSE PREVALENCE AND RESPONSE ASSOCIATION ARE BOTH
# MEASURED IN THIS DISEASE, IN DOGS, IN THE CLINIC. That is what makes a per-dog cut derivable for a
# drug: the arm's pooled response is a population average over a known mix of target-positive and
# target-negative dogs, and the trial reports which side the responses fell on.
_f("her2.amplified.sakai_tissue", (12, 36), "tumours with an ErbB2 copy-number aberration on "
   "digital PCR of bladder tissue; 0 of 39 normal bladders and 2 of 8 polypoid cystitis", M,
   "sakai2020", CLIN, 36,
   direction="amplification is a SUBSET of overexpression (about a third against about three "
             "fifths), so a copy-number test understates how many dogs carry the target")
_f("her2.amplified.sakai_urine", (19, 54), "tumours with an ErbB2 copy-number aberration detected "
   "in urinary sediment; specificity 100% against non-neoplastic and normal", M, "sakai2020", CLIN,
   54, note="A urine test for the target, which matters because the case is found by screening.")
_f("her2.response_is_associated", True, "HER2 overexpression was associated with response and with "
   "survival among the dogs given lapatinib", M, "maeda2022lap", CLIN, 44,
   direction="this is what lets the arm's pooled response be split between the dogs that carry the "
             "target and those that do not; without it the split would be an assumption")
_f("her2.labelling_in_the_cell_line", "low or absent", "immunolabelling of HER2 and EGFR in a "
   "canine line of this disease, against strong VEGFR-2 and PDGFR-beta, while lapatinib and "
   "sorafenib were still the most cytotoxic agents tested", M, "dasilva2026", LAB, None,
   direction="a TENSION with the clinical series, not a correction of them: the clinical quantity "
             "is protein in a tumour (three series, 56 of 90) and this is protein in a cultured "
             "line. It is recorded because it bounds a FAVOURABLE move -- it would let lapatinib "
             "claim kill on axes the escape list does not charge it for, and this line does not "
             "widen an agent's axes on a cell-line result")
_f("assay.three_d_is_less_sensitive_than_two_d", True, "the same agents against the same lines in "
   "three-dimensional against two-dimensional culture: viability was HIGHER in three dimensions "
   "for several agents", M, "dasilva2026", LAB, None,
   direction="the direction this line needs: every organoid-derived number it carries (the "
             "radiation sensitivity spread, the per-dog drug counts) is measured in the LESS "
             "flattering of the two cultures")
_f("standard.nodule_detection_mm", 3.0, "mm, the diameter below which a lung deposit is not reliably seen; nodule size under or over 3 mm did not change detection on narrow-collimation canine CT, so 3 mm is where the measurement stops being a measurement", M, "joly2009", HUM, 2)
_f("standard.cells_per_cm3", (1e8, 1e9), "tumour cells per cm3, range", T, "delmonte2009", HUM,
   direction="general tumour biology; the upper end is the conservative one (more cells to clear)")


def fact(key: str) -> Fact:
    try:
        return FACTS[key]
    except KeyError:
        raise KeyError(f"{key!r} is not in the bladder evidence ledger; add it with a source "
                       f"rather than using a bare number") from None


def value(key: str):
    return fact(key).value


def pooled(prefix: str) -> tuple[int, int]:
    """Pool every (count, of) entry under a prefix. Used for prevalences reported by several series."""
    ks = [f for k, f in FACTS.items() if k.startswith(prefix) and isinstance(f.value, tuple)]
    if not ks:
        raise KeyError(f"no ledger entries under {prefix!r}")
    return sum(f.value[0] for f in ks), sum(f.value[1] for f in ks)


def validate() -> dict:
    """Every entry has a known source; every source can be found; every transfer states a direction."""
    problems = []
    for f in FACTS.values():
        for s in f.sources():
            if s not in SOURCES:
                problems.append(f"{f.key}: unknown source {s!r}")
        if f.kind in (Kind.TRANSFERRED, Kind.CLASS_ASSUMPTION) and not f.direction:
            problems.append(f"{f.key}: a {f.kind.value} entry must state its direction")
        if f.kind is Kind.MEASURED and f.scope is Scope.RULE:
            problems.append(f"{f.key}: a rule cannot be MEASURED")
    for key, s in SOURCES.items():
        if not (s.pmid or s.doi or s.url) and "not a literature source" not in s.found_in:
            problems.append(f"source {key}: no PMID, DOI or address")
    if problems:
        raise ValueError("bladder evidence ledger is inconsistent:\n  " + "\n  ".join(problems))
    counts = {k.name.lower(): sum(f.kind is k for f in FACTS.values()) for k in Kind}
    if sum(counts.values()) != len(FACTS):
        raise ValueError("the kind breakdown does not add up to the number of facts")
    return {"facts": len(FACTS), "sources": len(SOURCES), **counts}

# ============================================================ the metabolic dependency: arginine
# A metabolic dependency is categorically different from every other axis here, and the difference
# is the one another line in this project named: a building block the cell cannot make means THE TREATMENT
# NEVER HAS TO ARRIVE AT THE SITE. The drug works on the blood; a deposit in a lung sits in blood
# that no longer carries arginine. That is why it is the right shape of answer to this line's
# problem, which is a log-kill shortfall at distant deposits where both access and depth are
# transfers. It also kills a cell that is not dividing, which is route B5.
_f("metabolic.ass1_negative_share", 0.40, "of bladder tumours are negative for the enzyme that "
   "lets a cell make its own arginine, by immunohistochemistry; loss is by epigenetic silencing "
   "and carries worse disease-specific and metastasis-free survival", M, "allen2014", HUM, 478,
   note="183 Caucasian and 295 Asian patients. THE MEASURABLE PROXY for this dependency, and the "
        "reason it covers a stratum rather than the disease.")
_f("metabolic.synthetic_lethal_in_bladder", "arginine depletion with pegylated arginine deiminase "
   "is synthetically lethal in bladder cells whose enzyme is silenced; intracellular thymidine "
   "collapses because both uptake and new synthesis are shut off, and an antifolate potentiates it",
   "mechanism, in this tumour type", M, "allen2014", HUM,
   note="The potentiation matters here: this catalogue already carries folate-addressed agents, so "
        "the antifolate half of the combination is not a new class to this line.")
_f("metabolic.deprivation_sensitises_ass1_deficient", "arginine-deprivation treatment is sensitised "
   "in enzyme-deficient cells of this tumour type, in cohorts of 340 upper-tract and 295 bladder "
   "tumours", "independent confirmation in the same tumour type", M, "chan2020", HUM, 635)
_f("metabolic.canine_lines_unrecoverable", (4, 9), "canine tumour cell lines that could not recover "
   "after six days without arginine; EVERY remaining line died once arginase was added",
   M, "wells2013", DOG, 9,
   direction="canine, but lymphoid and bone tumours, not this one: INDIRECT for the kill here and "
             "carried for the mechanism and the species, never as a rate in this disease")
_f("metabolic.canine_marrow_survives", (0, 1), "healthy adult marrow progenitor cells from a dog "
   "recovered fully after NINE DAYS in arginase", M, "wells2013", DOG, 1,
   direction="the therapeutic window measured in this budget's LIMITING organ, in the dog. One "
             "donor, so it is an existence proof of the window and not a rate.")
_f("metabolic.adi_grade3_thoracic", (0, 9), "patients with no dose-limiting toxicity on weekly "
   "pegylated arginine deiminase with cisplatin and pemetrexed; 9 of 38 adverse events were "
   "attributed to it and ALL were grade 1 or 2", M, "beddowes2017", HUM, 9)
_f("metabolic.adi_response_thoracic", (7, 9), "patients with a partial response on that triplet, "
   "including sarcomatoid and biphasic disease; arginine stayed depleted for 18 weeks",
   M, "beddowes2017", HUM, 9,
   direction="a RESPONSE rate on a THREE-DRUG combination with no arginine-free control arm, so it "
             "is a calibration target and not this agent's kill. The mast cell line's lesson.")
_f("metabolic.adi_grade3_uveal", (1, 10), "patients with a grade 3 or worse event on the same "
   "triplet (one febrile neutropenia)", M, "chanpy2022", HUM, 10)
_f("metabolic.adi_outcome_uveal", 91.0, "days, median progression-free survival on that triplet in "
   "enzyme-negative metastatic disease (overall survival 345 days); 7 of 10 had stable disease and "
   "none a response", M, "chanpy2022", HUM, 10,
   direction="THE CONSERVATIVE ARM, and the divergence from the thoracic arm is NAMED rather than "
             "averaged: 7 of 9 responding against 7 of 10 merely stable is a two-arm spread, and "
             "this line sweeps between them rather than picking one")
_f("metabolic.ass1_reexpression_escape", "the tumour re-expresses the silenced enzyme and escapes; "
   "measured in rebiopsies taken at progression", "escape mechanism, measured", M, "chanpy2022", HUM,
   10, note="Expected rather than surprising, because the silencing is epigenetic and therefore "
            "reversible. Entered as a route of its own.")
_f("metabolic.why_arginase_covers_more", "arginine deiminase makes citrulline, which a cell with the "
   "one missing enzyme can turn back into arginine; arginase makes ornithine, whose rescue needs the "
   "whole urea cycle. So the two agents are NOT interchangeable and arginase covers the broader set",
   "chemistry of the two agents, with a direction", T, "wells2013", DOG,
   direction="A FLOOR on coverage for arginase and a CEILING for the deiminase: this is why the "
             "canine lines that recovered from plain deprivation still died to arginase. Transfer "
             "is of the REQUIRED RESCUE PATHWAY, not of any potency figure, and no number is moved "
             "between the two agents.")


# ======================================================== the horizon the verdict is read at
# Raised by another line in this project, which reads its own curve to five years because a dog of
# its disease's typical age is expected to live about 3.28 more years. The same question has to be
# answered here, out loud, because a durability horizon longer than the dog's remaining life is not
# a harder test -- it is a different question.
_f("horizon.breed_life_expectancy_years", 12.72, "years, life expectancy at birth of the terrier "
   "breed predisposed to this tumour -- the LONGEST of any breed in the study", M, "teng2022", DOG,
   30563, note="From UK life tables over 30,563 dogs that died 2016-2020; the all-breed figure is "
               "11.23 years. This breed is the long-lived end, so the horizon below is the most "
               "generous one any predisposed dog gets.")
_f("horizon.ten_years_means_this_age", 16.0, "years of age or more, which is what a ten-year durable "
   "response means for a dog whose tumour is found at six or later", T, "teng2022", DOG,
   direction="DERIVED from the screened cohort's own entry criterion (dogs aged six or more) and "
             "the breed's life expectancy. It is stated rather than used as a constraint: the "
             "owner's criterion is ten years and this line does not substitute a shorter one. What "
             "it does is say what the criterion asks for, so that a clearance shortfall is not "
             "mistaken for the only thing standing between this dog and ten more years.")
