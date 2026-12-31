"""Every source the Mast cell line reads, in one place, with how it was checked.

A number in this line is not allowed to exist without one of these keys beside it (`evidence.fact`
refuses an unknown key). Each entry says what KIND of study it is and how it was verified, because two
lines were caught with a citation that pointed at an unrelated paper while the number it carried was
right, and a reference pass that only asks "does the source exist" cannot see that.

`checked` is one of:
    "abstract"   the PubMed record was fetched and the figure used here is in its abstract
    "full text"  the PubMed Central full text was read for the figure
    "report"     a grant report or thesis read through a machine summary: a LEAD, never a rate
    "title"      only the record's existence and title are known; nothing numeric may rest on it

Languages are recorded because the project requires the search to say which were used.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Source:
    key: str
    cite: str
    pmid: str = ""
    doi: str = ""
    kind: str = ""
    checked: str = "abstract"
    language: str = "English"
    country: str = ""
    url: str = ""

    def link(self) -> str:
        if self.doi:
            return "https://doi.org/" + self.doi
        if self.pmid:
            return "https://pubmed.ncbi.nlm.nih.gov/%s/" % self.pmid
        return self.url

    def label(self) -> str:
        ident = ("PMID " + self.pmid) if self.pmid else self.kind
        return "%s (%s)" % (self.cite, ident)


SOURCES: dict = {}


def _s(key, cite, pmid="", doi="", kind="", checked="abstract", language="English", country="", url=""):
    if key in SOURCES:
        raise KeyError("source key used twice: %s" % key)
    SOURCES[key] = Source(key, cite, pmid, doi, kind, checked, language, country, url)


# --- grade, stage and outcome under standard care ---------------------------------------------------------------
_s("kiupel2011", "Kiupel 2011", "21062911", "10.1177/0300985810386469", "pathology series, 95 dogs")
_s("sabattini2015", "Sabattini 2015", "24513799", "10.1177/0300985814521638", "pathology series, 137 tumours", country="Italy")
_s("stefanello2015", "Stefanello 2015", "25794126", "10.2460/javma.246.7.765", "staging series, 386 dogs", country="Italy")
_s("romansik2007", "Romansik 2007", "17491075", "10.1354/vp.44-3-335", "pathology series, 148 dogs")
_s("moore2020", "Moore 2020", "31916687", "10.1111/vco.12565", "outcome series, 49 dogs, high grade stage I")
_s("warland2014", "Warland 2014", "23240829", "10.1111/vco.12012", "staging series, 220 dogs", country="United Kingdom")
_s("stefanello2009", "Stefanello 2009", "19656285", "10.1111/j.1939-1676.2009.0354.x", "staging series, 52 dogs", country="Italy")
_s("brown2022", "Brown 2022", "35793488", "10.5326/JAAHA-MS-7006", "staging series, 205 dogs")
_s("endicott2007", "Endicott 2007", "19754799", "10.1111/j.1476-5829.2006.00115.x", "marrow series, 157 dogs")
_s("okeefe1987", "O'Keefe 1987", "3506091", "10.1111/j.1939-1676.1987.tb01990.x", "systemic disease, 16 dogs, necropsy")
_s("pizzoni2018", "Pizzoni 2018", "28233400", "10.1111/vco.12306", "prospective, 45 dogs, stage IV", country="Italy")
_s("stefanello2024", "Stefanello 2024", "38426589", "10.1111/jvim.16997", "sentinel node series, 94 dogs", country="Italy")
_s("weishaar2014", "Weishaar 2014", "25172053", "10.1016/j.jcpa.2014.07.004", "node classification, 41 cases")
_s("chalfon2022", "Chalfon 2022", "35733233", "10.1111/jsap.13525", "outcome series, 49 dogs, high grade with nodal spread", country="Italy")
_s("guerra2022", "Guerra 2022", "35195937", "10.1111/vco.12806", "outcome series, 60 dogs, overt nodal spread", country="Italy")
_s("marconato2018", "Marconato 2018", "30047226", "10.1111/vco.12425", "outcome series, 152 dogs, stage II", country="Italy")
_s("marconato2020", "Marconato 2020", "31930651", "10.1111/vco.12566", "outcome series, 73 dogs, low grade with early nodal spread", country="Italy")
_s("mendez2020", "Mendez 2020", "31509648", "10.1111/vco.12541", "outcome series, 42 dogs, high grade, irradiated")
_s("fox1990", "Fox 1990", "2124627", "10.1111/j.1939-1676.1990.tb03116.x", "plasma histamine and gastrin, 17 dogs")

# --- where it starts and where it goes -----------------------------------------------------------------------------
_s("elliott2016", "Elliott 2016", "24215587", "10.1111/vco.12071", "oral mucosal series, 33 dogs", country="United Kingdom")
_s("chalfon2023", "Chalfon 2023", "36907653", "10.1111/vco.12893", "pinna series, 39 dogs", country="Italy")
_s("ahrens2026", "Ahrens 2026", "42583882", "10.1111/vco.70104", "perivulvar series, 64 dogs")
_s("fife2011", "Fife 2011", "21521438", "10.1111/j.1463-5224.2010.00857.x", "conjunctival series, 32 dogs")
_s("mu2021", "Mu 2021", "", "10.13881/j.cnki.hljxmsy.2021.03.0079", "case report, eyelid, one dog", checked="report",
   language="Chinese", country="China")
_s("thompson2011", "Thompson 2011", "21160022", "10.1177/0300985810390716", "subcutaneous form, case-control, 60 dogs")
_s("chen2022", "Chen 2022", "36136708", "10.3390/vetsci9090493", "subcutaneous form, 216 tumours")
_s("tyrrell2001", "Tyrrell 2001", "11256278", "10.1111/j.1751-0813.2001.tb10711.x", "case report, spinal cord, necropsy")
_s("cooper2009", "Cooper 2009", "19335472", "10.1111/j.1751-0813.2009.00397.x", "case report, extradural spinal")
_s("kingsbury2024", "Kingsbury 2024", "38450948", "10.1002/vms3.1402", "case report, intracranial by direct invasion")
_s("beltran2010", "Beltran 2010", "20500719", "10.1111/j.1463-5224.2010.00776.x", "case report, sphenoid bone, necropsy")
_s("takahashi2000", "Takahashi 2000", "10649758", "10.2460/javma.2000.216.222", "visceral form without skin tumour, 10 dogs",
   country="Japan")
_s("ozaki2002", "Ozaki 2002", "12243465", "10.1354/vp.39-5-557", "gastrointestinal form, 39 dogs", country="Japan")
_s("mastocytosis2024", "Multicentre case series 2024", "38243867", "", "infiltrative skin disease, a separate entity",
   checked="title")

# --- local control --------------------------------------------------------------------------------------------------
_s("donnelly2015", "Donnelly 2015", "23451809", "10.1111/vco.12021", "margin series, 90 dogs, complete excision")
_s("seguin2006", "Seguin 2006", "16955819", "10.1892/0891-6640(2006)20[933:rrcoac]2.0.co;2",
   "incomplete excision without further treatment, 28 dogs")
_s("poirier2006", "Poirier 2006", "17088389", "10.5326/0420430", "irradiated bed after incomplete excision, 45 dogs")
_s("deridder2021", "De Ridder 2021", "32542733", "10.1111/jvim.15806", "randomised trial, intratumoural tigilanol tiglate, 123 dogs")
_s("jones2021", "Jones 2021", "33350511", "10.1111/jvim.16018", "12-month follow-up of the tigilanol trial")
_s("musser2024", "Musser 2024", "39417411", "10.1111/jvim.17211", "field use of tigilanol, 149 dogs")
_s("reddell2021", "Reddell 2021", "33438258", "10.1111/jvim.16009", "wound course after tigilanol, 117 dogs")
_s("ojeda2026", "Ojeda 2026", "41742563", "10.1093/jvimsj/aalaf081", "electrochemotherapy alone, 29 dogs", country="Chile")
_s("lowe2017", "Lowe 2017", "27001443", "10.1111/vco.12217", "electrochemotherapy, 51 dogs")
_s("salvadori2017", "Salvadori 2017", "28959165", "10.1515/raon-2017-0035",
   "electrochemotherapy with interleukin-12 gene transfer, 11 dogs", country="Italy and Slovenia")
_s("carlsten2012", "Carlsten 2012", "22176473", "10.1111/j.1939-1676.2011.00851.x",
   "coarse-fraction radiation with toceranib, 17 dogs")
_s("iodence2021", "Iodence 2021", "34914619", "10.2460/javma.20.09.0488", "wound complications, 218 dogs")
_s("maeda2016", "Maeda 2016", "27257868", "10.1371/journal.pone.0156689", "radiosensitivity of 27 canine tumour lines")
_s("makii2020", "Makii 2020", "33129329", "10.1186/s12917-020-02638-3", "clonogenic survival after radiation, canine line")

# --- systemic agents -----------------------------------------------------------------------------------------------
_s("thamm1999", "Thamm 1999", "10499735", "10.1892/0891-6640(1999)013<0491:pavcfc>2.3.co;2",
   "prednisone and vinblastine, 41 dogs")
_s("thamm2006", "Thamm 2006", "16820715", "10.1292/jvms.68.581", "adjuvant prednisone and vinblastine, 61 dogs")
_s("vickery2008", "Vickery 2008", "19178670", "10.1111/j.1476-5829.2007.00147.x", "vinblastine dose escalation, 24 dogs")
_s("rassnick1999", "Rassnick 1999", "10587263", "10.1892/0891-6640(1999)013<0601:tocmct>2.3.co;2", "lomustine, 23 dogs")
_s("rassnick2010", "Rassnick 2010", "20579327", "10.1111/j.1476-5829.2010.00217.x",
   "lomustine alternating with vinblastine, 52 dogs")
_s("kristal2004", "Kristal 2004", "14765735", "10.1892/0891-6640(2004)18<75:hawclc>2.0.co;2",
   "liver injury after lomustine, 179 dogs with any tumour")
_s("london2009", "London 2009", "19470739", "10.1158/1078-0432.CCR-08-1860", "randomised trial, toceranib, 145 treated dogs")
_s("bernabe2013", "Bernabe 2013", "24079884", "10.1186/1746-6148-9-190", "toceranib below label dose, 40 dogs with other tumours",
   checked="full text")
_s("robat2012", "Robat 2012", "22235914", "10.1111/j.1476-5829.2011.00261.x", "vinblastine with toceranib, dose finding")
_s("weishaar2018", "Weishaar 2018", "29194765", "10.1111/jvim.14889", "randomised trial, toceranib against vinblastine, 88 dogs")
_s("hahn2008", "Hahn 2008", "18823406", "10.1111/j.1939-1676.2008.0190.x", "randomised trial, masitinib, 202 dogs")
_s("hahn2010", "Hahn 2010", "21034327", "10.2460/ajvr.71.11.1354", "long-term follow-up of the masitinib trial, 132 dogs")
_s("isotani2008", "Isotani 2008", "18564222", "10.1111/j.1939-1676.2008.00132.x", "imatinib, 21 dogs", country="Japan")
_s("macedo2022", "Macedo 2022", "35159380", "10.3390/cells11030571", "imatinib against vinblastine, 24 dogs", country="Brazil")
_s("matsuda2011", "Matsuda 2011", "21908058", "10.1016/j.vetimm.2011.08.013", "prednisolone before surgery, 15 dogs",
   country="Japan")
_s("chon2026", "Chon 2026", "42247661", "10.1093/jvimsj/aalag098", "caninised anti-PD-1 antibody, 26 dogs with this disease")
_s("martin2026", "Martin 2026", "42680555", "10.1111/vco.70110", "radiation with the anti-PD-1 antibody, 18 dogs")
_s("zimmermann2025", "Zimmermann 2025", "40342421", "10.3389/fimmu.2025.1544949",
   "corticosteroid effect on canine immunotherapy response", country="Switzerland")
_s("london2017", "London 2017", "27815356", "10.1158/1078-0432.CCR-16-2152", "anti-KIT antibody, 13 dogs")
_s("keller2018", "Keller 2018", "28397975", "10.1111/vco.12311",
   "JAK2/STAT5 below KIT: two canine lines, primary cells from 3 dogs, tumours from 9", country="Austria")
_s("london2011", "London 2011", "22073242", "10.1371/journal.pone.0027018", "HSP90 inhibitor prodrug, 25 dogs with any tumour")
_s("lehmen2026", "Lehmen 2026", "43230532", "10.1177/10406387261514024", "HSP90 staining, 27 tumours", country="Brazil")
_s("ilyinskaya2018", "Ilyinskaya 2018", "29915788", "10.3389/fvets.2018.00116", "oncolytic Sendai virus, 6 dogs",
   country="Russia")
_s("hwang2013", "Hwang 2013", "24073198", "10.1371/journal.pone.0073555", "oncolytic reovirus, canine lines and grafts",
   country="Japan")
_s("takeuchi2011", "Takeuchi 2011", "21646751", "10.1292/jvms.11-0093", "95 kinase inhibitors on three canine lines",
   country="Japan")

# --- escape mechanisms ----------------------------------------------------------------------------------------------
_s("letard2008", "Letard 2008", "18644978", "10.1158/1541-7786.MCR-08-0067", "KIT sequencing, 191 dogs", country="France")
_s("downing2002", "Downing 2002", "12492288", "10.2460/ajvr.2002.63.1718", "KIT duplications by grade, 157 tumours")
_s("marconato2014", "Marconato 2014", "24372836", "10.1111/jvim.12266", "KIT status in primary and metastasis, 21 dogs",
   country="Italy")
_s("halsey2014", "Halsey 2014", "24885200", "10.1186/1746-6148-10-105", "toceranib-resistant sublines")
_s("kurita2019", "Kurita 2019", "31553064", "10.1111/jvp.12816", "toceranib-resistant sublines", country="Japan")
_s("kobayashi2015", "Kobayashi 2015", "25684098", "10.1111/ejh.12526", "imatinib-resistant sublines", country="Japan")
_s("kobayashi2017", "Kobayashi 2017", "28765927", "10.3892/or.2017.5865", "KIT overexpression under imatinib", country="Japan")
_s("nakano2017", "Nakano 2017", "28615132", "10.1016/j.vetimm.2017.05.004", "case report, gatekeeper mutation in a dog",
   country="Japan")
_s("gentilini2020", "Gentilini 2020", "32075643", "10.1186/s12917-020-02284-9", "case report, secondary mutation in a dog",
   country="Italy and Japan")
_s("kakenhi19h03131", "Bonkobara, grant report 19H03131", "", "", "grant report, deep sequencing of about 160 untreated tumours",
   checked="report", language="Japanese", country="Japan",
   url="https://kaken.nii.ac.jp/ja/grant/KAKENHI-PROJECT-19H03131")
_s("kakenhi15h04601", "Bonkobara, grant report 15H04601", "", "", "grant report, imatinib resistance mechanisms",
   checked="report", language="Japanese", country="Japan",
   url="https://kaken.nii.ac.jp/ja/grant/KAKENHI-PROJECT-15H04601")
_s("amagai2014", "Amagai 2014", "24269079", "10.1016/j.rvsc.2013.10.014", "stem cell factor expression, 7 tumours",
   country="Japan")
_s("vozdova2020", "Vozdova 2020", "31999054", "10.1111/vco.12572", "exome sequencing", country="Czech Republic")
_s("miyoshi2002", "Miyoshi 2002", "12130841", "10.1292/jvms.64.531", "efflux pump staining, 54 tumours", country="Japan")
_s("nakaichi2007", "Nakaichi 2007", "17339753", "10.1292/jvms.69.111", "efflux pump function, three canine lines",
   country="Japan")
_s("kiupel2004", "Kiupel 2004", "15232137", "10.1354/vp.41-4-371", "KIT staining pattern, 100 dogs")
_s("costa2022", "Costa 2022", "35490489", "10.1016/j.rvsc.2022.04.005", "immune cells in 50 tumours")
_s("talavera2023", "Talavera Guillen 2023", "37370399", "10.3390/ani13121888", "checkpoint proteins, 10 dogs", country="Brazil")
_s("matsuda2021", "Matsuda 2021", "33984619", "10.1016/j.rvsc.2021.04.030", "tryptophan catabolism, three canine lines",
   country="Japan")
_s("tani2024", "Tani 2024", "39177283", "10.1002/vms3.70003", "case report in a cat", country="Japan")

# --- harm -----------------------------------------------------------------------------------------------------------
_s("brodbelt2008", "Brodbelt 2008", "18466167", "10.1111/j.1467-2995.2008.00397.x",
   "anaesthetic deaths, 98,036 dogs", country="United Kingdom")
_s("schmidtrondon2018", "Schmidt-Rondon 2018", "29111148", "10.1016/j.taap.2017.10.017",
   "drugs that degranulate canine skin mast cells")
_s("howard1969", "Howard 1969", "4981040", "10.1177/030098586900600205", "gastroduodenal ulcers with this disease",
   checked="title")

# --- added with the site table and the second site search -------------------------------------------------------------
_s("gieger2003", "Gieger 2003", "14529136", "10.1111/j.1939-1676.2003.tb02501.x", "muzzle primary, 24 dogs")
_s("cahalane2004", "Cahalane 2004", "15328716", "10.2460/javma.2004.225.401", "groin and perineal primary, 68 dogs")
_s("sfiligoi2005", "Sfiligoi 2005", "15844431", "10.2460/javma.2005.226.1368",
   "groin or perineal primary against other skin, 124 dogs")
_s("trappler2014", "Trappler 2014", "24381341", "", "scrotal tumours, 676 pathology cases",
   url="https://pmc.ncbi.nlm.nih.gov/articles/PMC3866854/")
_s("thompson2016", "Thompson 2016", "26459517", "10.1177/0300985815610388", "receptor kinase activation, 27 tumours",
   country="Canada")
_s("shiomitsu2016", "Shiomitsu 2016", "23763774", "10.1111/vco.12046", "radiosensitiser in three canine lines")
_s("boostrom2014", "Boostrom 2014", "23578200", "10.1111/vop.12041", "case report, tumour cells inside the eye")
_s("vonbabo2011", "von Babo 2011", "22143666", "", "case report, tumour of the iris", checked="title",
   language="German", country="Germany")
_s("yale2020", "Yale 2020", "33222871", "10.1016/j.jcpa.2020.08.006",
   "case report with necropsy, heart and pericardium", country="United Kingdom")
_s("desouza2001", "de Souza 2001", "11213512", "10.1159/000327194", "case report, abdominal fluid", country="Brazil")
_s("ramdass2021", "Ramdass 2021", "34859469", "10.1111/vcp.13050", "case report, fluid in chest and abdomen")
_s("wiley2023", "Wiley 2023", "37269789", "10.1016/j.jvc.2023.05.005", "case report, primary in the heart")
_s("souza2025", "Souza 2025", "40874194", "10.29374/2527-2179.bjvm000525", "case report, primary in the windpipe",
   country="Brazil")
_s("naganobu2000", "Naganobu 2000", "11039600", "10.1292/jvms.62.1009", "case report, primary in the nasal cavity",
   country="Japan")
_s("lamprehttratar2026", "Lampreht Tratar 2026", "42137774", "10.3389/fvets.2026.1813360",
   "case report, nose, electric-pulse chemotherapy with interleukin-12 gene transfer", country="Slovenia")

# --- treatment effect and harm, added in the same pass -----------------------------------------------------------------
_s("smrkovski2015", "Smrkovski 2015", "23845124", "10.1111/vco.12053", "masitinib, 26 dogs")
_s("grant2016", "Grant 2016", "27136424", "10.1111/jsap.12480", "masitinib, 39 dogs with measurable tumour",
   country="United Kingdom")
_s("scase2006", "Scase 2006", "16496935", "10.1892/0891-6640(2006)20[151:cmctco]2.0.co;2",
   "proliferation markers, 121 tumours", country="United Kingdom")
_s("ladue1998", "LaDue 1998", "9491519", "10.1111/j.1740-8261.1998.tb00326.x", "radiation, 56 dogs")
_s("mason2021", "Mason 2021", "34672378", "10.1111/jvim.16264", "radiation after surgery, 300 dogs, four centres",
   country="United Kingdom")
_s("hahn2004", "Hahn 2004", "14710881", "10.2460/javma.2004.224.79", "radiation alone after surgery, 31 highest-grade dogs")
_s("whittemore2019", "Whittemore 2019", "31593364", "10.1111/jvim.15630",
   "randomised trial of prednisone in 24 healthy dogs with endoscopy")
_s("taylor2009", "Taylor 2009", "19527421", "10.1111/j.1748-5827.2009.00732.x", "chlorambucil and prednisolone, 21 dogs",
   country="United Kingdom")
_s("vail2012", "Vail 2012", "22390318", "10.1111/j.1939-1676.2012.00897.x",
   "blinded randomised trial, paclitaxel against lomustine, 252 dogs")
_s("ciammaichella2025", "Ciammaichella 2025", "40826511", "10.1111/vsu.70003",
   "node removal complications, 127 dogs with skin cancers", country="Italy")
_s("huerta2022", "Huerta 2022", "36060485", "", "deep pelvic node removal for another tumour, 136 dogs",
   url="https://pmc.ncbi.nlm.nih.gov/articles/PMC9377189/")

# --- added with the harm and growth sections ----------------------------------------------------------------------
_s("kuijlaars2021", "Kuijlaars 2021", "33634470", "10.1111/jsap.13305",
   "masitinib and protein loss in the urine, 28 tumour-bearing dogs", country="United Kingdom")
_s("panizza2019", "Panizza 2019", "31810818", "10.1016/j.ebiom.2019.11.037",
   "first-in-human dose escalation of the injected agent, 22 patients", country="Australia")
_s("rangel2023", "Rangel 2023", "38030630", "10.1038/s41598-023-45433-4",
   "electric-pulse chemotherapy for bladder cancer, 21 dogs", country="Brazil")
_s("vanlelyveld2015", "van Lelyveld 2015", "25728289", "10.1111/jsap.12320",
   "mitotic count against proliferation index, 162 dogs", country="United Kingdom")

_s("moore2017spine", "Moore TW, Bentley RT, Moore SA, Provencher M, Warry EE, Kohnken R, Heng HG. Spinal mast cell "
                     "tumors in dogs: imaging features and clinical outcome of four cases. Vet Radiol Ultrasound "
                     "2017;58(1):44-52.", pmid="27723239", doi="10.1111/vru.12429", kind="case series",
    checked="abstract", language="English", country="United States")
_s("lemetayer2015", "Lemetayer JD, Dowling PM, Taylor SM, Papich MG. Pharmacokinetics and distribution of "
                    "voriconazole in body fluids of dogs after repeated oral dosing. J Vet Pharmacol Ther "
                    "2015;38(5):451-6.", pmid="25691353", doi="10.1111/jvp.12208", kind="pharmacokinetic study",
    checked="abstract", language="English", country="Canada")

_s("roberts1987", "Roberts SM, Lavach JD, Severin GA, Withrow SJ, Gillette EL. Ophthalmic complications following "
                  "megavoltage irradiation of the nasal and paranasal cavities in dogs. J Am Vet Med Assoc "
                  "1987;190(1):43-7.", pmid="3102420", kind="case series", checked="abstract",
    language="English", country="United States")
_s("meier2019", "Meier V, Besserer J, Roos M, Rohrer Bley C. A complication probability study for a "
                "definitive-intent, moderately hypofractionated image-guided intensity-modulated radiotherapy "
                "protocol for anal sac adenocarcinoma in dogs. Vet Comp Oncol 2019;17(1):21-31.",
    pmid="30136336", doi="10.1111/vco.12441", kind="dose-volume modelling study", checked="abstract",
    language="English", country="Switzerland")

_s("hindriks2026", "Hindriks E, Lozano-Andres E, Roos A, Zandvliet MMJM, Sijts EJAM, Broere F. A 16-colour spectral "
                   "flow cytometry panel to characterise T cell immunophenotypes in canine oral melanoma. Dev Comp "
                   "Immunol 2026;185:105760.", pmid="42977135", doi="10.1016/j.dci.2026.105760",
    kind="immunophenotyping study", checked="abstract", language="English", country="Netherlands")
_s("canter2017", "Canter RJ, Grossenbacher SK, Foltz JA, et al. Radiotherapy enhances natural killer cell "
                 "cytotoxicity and localization in pre-clinical canine sarcomas and first-in-dog clinical trial. "
                 "J Immunother Cancer 2017;5(1):98.", pmid="29254507", doi="10.1186/s40425-017-0305-7",
    kind="first-in-dog clinical trial", checked="abstract", language="English", country="United States")
_s("judge2020", "Judge SJ, Yanagisawa M, Sturgill IR, et al. Blood and tissue biomarker analysis in dogs with "
                "osteosarcoma treated with palliative radiation and intra-tumoral autologous natural killer cell "
                "transfer. PLoS One 2020;15(2):e0224775.", pmid="32084139", doi="10.1371/journal.pone.0224775",
    kind="correlative analysis of a clinical trial", checked="abstract", language="English",
    country="United States")

_s("weiskopf2016", "Weiskopf K, Anderson KL, Ito D, et al. Eradication of canine diffuse large B-cell lymphoma in "
                   "a murine xenograft model with CD47 blockade and anti-CD20. Cancer Immunol Res "
                   "2016;4(12):1072-87.", pmid="27856424", doi="10.1158/2326-6066.CIR-16-0105",
    kind="xenograft study with canine-specific reagents", checked="abstract", language="English",
    country="United States")
_s("peter2014", "Peter B, Cerny-Reiterer S, Hadzijusufovic E, et al. The pan-Bcl-2 blocker obatoclax promotes the "
                "expression of Puma, Noxa and Bim mRNA and induces apoptosis in neoplastic mast cells. J Leukoc "
                "Biol 2014;95(1):95-104.", pmid="24052572", doi="10.1189/jlb.1112609", kind="cell-line study",
    checked="abstract", language="English", country="Austria")
_s("deangelo2021", "DeAngelo DJ, Radia DH, George TI, et al. Safety and efficacy of avapritinib in advanced "
                   "systemic mastocytosis: the phase 1 EXPLORER trial. Nat Med 2021;27(12):2183-91.",
    pmid="34873347", doi="10.1038/s41591-021-01538-9", kind="phase 1 clinical trial", checked="abstract",
    language="English", country="United States")
_s("barnard2007", "Barnard 2007", "17571994", "10.2460/javma.230.12.1877",
   "samarium for canine primary bone tumours, 35 dogs, citing a 162-dog amputation-alone comparator",
   checked="abstract", language="English", country="Australia")

# --- the deacetylase class (searched 2026-12-31) ---------------------------------------------------------------
_s("kisseberth2008", "Kisseberth 2008", "18593248", "10.2460/ajvr.69.7.938",
   "9 canine tumour cell lines screened against two deacetylase inhibitors", country="United States")
_s("lin2010", "Lin 2010", "20233974", "10.1182/blood-2009-07-231985",
   "canine and mouse mast cell lines with various KIT mutations, normal canine mast cells, and primary canine "
   "malignant mast cells", country="United States")
_s("collier2021", "Collier 2021", "33492438", "10.1007/s00280-020-04229-3",
   "phase one of AR-42 in 17 people with solid tumours, with pharmacokinetics", country="United States")
_s("welling2021", "Welling 2021", "34667843", "10.1002/lio2.643",
   "phase zero surgical study: AR-42 for three weeks before resection, drug measured in the removed tumour",
   country="United States")

# --- the metabolic class (searched 2026-12-31) -----------------------------------------------------------------
_s("griffin2018", "Griffin 2018", "29570234", "10.1111/vru.12612",
   "FDG-PET/CT in 9 dogs with mast cell tumours of various grades", country="United States")
_s("nishimura2020", "Nishimura 2020", "32101568", "10.1371/journal.pone.0229744",
   "polyamine depletion by eflornithine in bone marrow derived mast cells", country="Japan")
_s("acostaandrade2016", "Acosta-Andrade 2016", "27084713", "10.1007/s00726-016-2230-3",
   "antizyme inhibitor 2 hypomorphic bone marrow derived mast cells", country="Spain")

# --- the remaining classes (searched 2026-12-31) ---------------------------------------------------------------
_s("gotlib2022", "Gotlib 2022", "35877999", "10.1182/blood.2021014612",
   "review of avapritinib's licensure for advanced systemic mastocytosis", checked="abstract",
   country="United States")
_s("kluinnelemans2003", "Kluin-Nelemans 2003", "12933573", "10.1182/blood-2003-05-1699",
   "cladribine in 10 people with severe systemic mastocytosis", country="Netherlands")
_s("helbig2020", "Helbig 2020", "33093752", "10.1007/s12288-020-01279-8",
   "cladribine in 9 people with advanced systemic mastocytosis", country="Poland")

_s("tamlin2022", "Tamlin 2022", "35505524", "10.1002/vms3.812",
   "220 Australian dogs with cutaneous or subcutaneous mast cell tumour, outcome at 6, 12 and 24 months",
   checked="full text", country="Australia")
