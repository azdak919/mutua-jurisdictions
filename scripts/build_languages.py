#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Écrit <feuille>/languages.json : langues officielles et langue par défaut.

Table curée (sources officielles) pour les cas bilingues ou multilingues ;
ailleurs, la langue est celle du texte de loi de la feuille (registre).
Relancer après l'ajout d'une feuille :  python3 scripts/build_languages.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "registry" / "registry.json"

def src(title, url):
    return {"title": title, "url": url}

CAN = src("Charte canadienne des droits et libertés, art. 16", "https://laws-lois.justice.gc.ca/fra/const/page-12.html")
OVR = {
    "ca-fed": (["fr", "en"], "fr", "user", "constitution", CAN, "Fédéral bilingue : la personne choisit le français ou l'anglais."),
    "ca-nb": (["fr", "en"], "fr", "user", "constitution", CAN, "Nouveau-Brunswick bilingue (art. 16(2) de la Charte)."),
    "ca-qc": (["fr"], "fr", "fixed", "statute", src("Charte de la langue française, art. 1", "https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-11"), "Le français est la langue officielle du Québec."),
    "ca-on": (["en"], "en", "fixed", "language_of_the_law", None, "Lois adoptées en anglais et en français ; texte de la feuille en anglais."),
    "ca-nt": (["en", "fr"], "en", "user", "statute", src("Official Languages Act (NWT)", "https://www.justice.gov.nt.ca/en/files/legislation/official-languages/official-languages.a.pdf"), "Lois publiées en anglais et en français ; langues autochtones officielles hors champ des documents."),
    "ca-nu": (["en", "fr"], "en", "user", "statute", src("Official Languages Act (Nunavut)", "https://www.nunavutlegislation.ca/"), "Lois publiées en anglais et en français ; inuktut hors champ des documents."),
    "ca-yt": (["en", "fr"], "en", "user", "statute", src("Languages Act (Yukon)", "https://laws.yukon.ca/"), "Lois publiées en anglais et en français."),
    "be": (["fr", "nl", "de"], "fr", "user", "constitution", src("Constitution belge, art. 4", "https://www.ejustice.just.fgov.be/"), "Trois langues officielles ; la personne choisit."),
    "ch": (["de", "fr", "it"], "de", "user", "constitution", src("Constitution fédérale, art. 70", "https://www.fedlex.admin.ch/eli/cc/1999/404/fr"), "Code des obligations publié en allemand, français et italien ; feuille en allemand."),
    "lu": (["fr", "de", "lb"], "fr", "user", "statute", src("Loi du 24 février 1984 sur le régime des langues", "https://legilux.public.lu/eli/etat/leg/loi/1984/02/24/n1/jo"), "Les lois sont rédigées en français."),
    "fi": (["fi", "sv"], "fi", "user", "constitution", src("Perustuslaki 17 §", "https://www.finlex.fi/fi/laki/ajantasa/1999/19990731"), "Finnois et suédois officiels."),
    "ie": (["ga", "en"], "en", "user", "constitution", src("Bunreacht na hÉireann, art. 8", "https://www.irishstatutebook.ie/eli/cons/en/html"), "Loi adoptée en anglais."),
    "mt": (["mt", "en"], "mt", "user", "constitution", src("Constitution of Malta, art. 5 and 74", "https://legislation.mt/eli/const/eng"), "Le maltais prévaut en cas de conflit."),
    "za": (["en", "af", "zu", "xh", "st", "tn", "nso", "ts", "ss", "ve", "nr"], "en", "user", "constitution", src("Constitution of South Africa, s. 6", "https://www.gov.za/documents/constitution/chapter-1-founding-provisions"), "Douze langues officielles ; loi signée en anglais."),
    "in-mh": (["mr", "en"], "en", "user", "constitution", src("Constitution of India, art. 348", "https://legislative.gov.in/constitution-of-india/"), "Le texte faisant foi des lois est en anglais."),
    "in-multi": (["hi", "en"], "en", "user", "constitution", src("Constitution of India, art. 348", "https://legislative.gov.in/constitution-of-india/"), "Le texte faisant foi des lois est en anglais."),
    "ph": (["fil", "en"], "en", "user", "constitution", src("1987 Constitution, art. XIV s. 7", "https://www.officialgazette.gov.ph/constitutions/1987-constitution/"), "Loi coopérative publiée en anglais."),
    "gb-sct": (["en", "gd"], "en", "user", "statute", src("Gaelic Language (Scotland) Act 2005", "https://www.legislation.gov.uk/asp/2005/7"), "Loi applicable adoptée en anglais."),
    "gb-ews": (["en", "cy"], "en", "user", "statute", src("Welsh Language (Wales) Measure 2011", "https://www.legislation.gov.uk/mwa/2011/1"), "Loi applicable adoptée en anglais."),
    "cy": (["el", "tr"], "el", "user", "constitution", src("Constitution of Cyprus, art. 3", "https://www.presidency.gov.cy/"), "Lois publiées en grec."),
    "no": (["nn", "nb"], "nn", "user", "statute", src("Lov om samvirkeforetak (Lovdata)", "https://lovdata.no/dokument/NL/lov/2007-06-29-81"), "La loi sur les coopératives est rédigée en nynorsk."),
    "ma": (["ar", "zgh"], "ar", "user", "constitution", src("Constitution du Maroc, art. 5", "https://www.sgg.gov.ma/"), "Arabe et amazighe officiels."),
    "eu-sce": (["bg", "cs", "da", "de", "el", "en", "es", "et", "fi", "fr", "ga", "hr", "hu", "it", "lt", "lv", "mt", "nl", "pl", "pt", "ro", "sk", "sl", "sv"], "fr", "user", "statute", src("Règlement n° 1 (1958), langues de l'Union", "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:31958R0001"), "Règlement publié dans les 24 langues de l'Union."),
    "us-hi": (["en", "haw"], "en", "user", "constitution", src("Hawaii Constitution, art. XV s. 4", "https://lrb.hawaii.gov/constitution"), "Loi publiée en anglais."),
    "es-ct": (["ca", "es"], "ca", "user", "statute", src("Estatut d'autonomia de Catalunya, art. 6", "https://portaljuridic.gencat.cat/eli/es-ct/lo/2006/07/19/6"), "Le catalan est la langue propre de la Catalogne (Estatut, art. 6) ; texte consolidé de la loi publié en catalan au Portal Jurídic."),
    "es-pv": (["es", "eu"], "es", "user", "statute", src("Estatuto de Autonomía del País Vasco, art. 6", "https://www.boe.es/buscar/act.php?id=BOE-A-1979-30177"), "Deux langues officielles ; texte de loi archivé en espagnol (BOE)."),
    "es-vc": (["es", "ca"], "es", "user", "statute", src("Estatut d'Autonomia de la Comunitat Valenciana, art. 6", "https://www.boe.es/buscar/act.php?id=BOE-A-1982-17235"), "Deux langues officielles ; texte de loi archivé en espagnol (BOE)."),
    "es-ga": (["es", "gl"], "es", "user", "statute", src("Estatuto de Autonomía de Galicia, art. 5", "https://www.boe.es/buscar/act.php?id=BOE-A-1981-9564"), "Deux langues officielles ; texte de loi archivé en espagnol (BOE)."),
    "es-ib": (["es", "ca"], "es", "user", "statute", src("Estatut d'Autonomia de les Illes Balears, art. 4", "https://www.boe.es/buscar/act.php?id=BOE-A-2007-4233"), "Deux langues officielles ; texte de loi archivé en espagnol (BOE)."),
    "us-fed": (["en"], "en", "fixed", "statute", src("Executive Order 14224 (2025)", "https://www.federalregister.gov/documents/2025/03/06/2025-03824/designating-english-as-the-official-language-of-the-united-states"), "Anglais langue officielle."),
}

def check():
    reg = json.loads(REG.read_text())
    bad = []
    for e in reg["jurisdictions"]:
        f = ROOT / e["leaf_path"] / "languages.json"
        if not (ROOT / e["leaf_path"]).is_dir():
            continue
        if not f.exists():
            bad.append(f"{e['id']}: languages.json absent"); continue
        x = json.loads(f.read_text())
        if x.get("default") not in (x.get("official") or []):
            bad.append(f"{e['id']}: langue par défaut hors des langues officielles")
        if x.get("choice") not in ("fixed", "user"):
            bad.append(f"{e['id']}: choice invalide")
        if not str((x.get("source") or {}).get("url", "")).startswith(("https://", "http://")):
            bad.append(f"{e['id']}: source officielle absente")
    for b in bad:
        print("✗", b)
    print(f"{'OK' if not bad else 'ÉCHEC'} — tables des langues")
    return 1 if bad else 0

OHADA_TR = src("Traité OHADA révisé (Québec, 2008), art. 42 : langues de travail français, anglais, espagnol, portugais", "https://www.ohada.org/traite-portant-revision-du-traite-relatif-a-lharmonisation-du-droit-des-affaires-en-afrique/")
OVR_OHADA = {
    "gw": (["pt"], "pt", "fixed", "statute", OHADA_TR, "Portugais, langue officielle et langue de travail OHADA (art. 42) ; l'Acte uniforme est cité en français, version qui fait foi."),
    "gq": (["es"], "es", "fixed", "statute", OHADA_TR, "Espagnol, langue officielle et langue de travail OHADA (art. 42) ; l'Acte uniforme est cité en français, version qui fait foi."),
}

def main():
    import sys
    if "--check" in sys.argv:
        raise SystemExit(check())
    reg = json.loads(REG.read_text())
    n = 0
    for e in reg["jurisdictions"]:
        leaf = ROOT / e["leaf_path"]
        if not leaf.is_dir():
            continue
        lang = (e.get("ui_languages") or e.get("deposit_languages") or ["en"])[0]
        if e["id"] in OVR_OHADA:
            off, dft, choice, basis, source, why = OVR_OHADA[e["id"]]
        elif e["id"] in OVR:
            off, dft, choice, basis, source, why = OVR[e["id"]]
        else:
            off, dft, choice, basis, source, why = [lang], lang, "fixed", "language_of_the_law", None, "Langue du texte de loi de la feuille."
        source = source or {"title": e.get("law_name") or "", "url": e.get("source_url") or ""}
        out = {"schema_version": "1.0", "jurisdiction": e["id"], "official": off, "default": dft,
               "choice": choice, "basis": basis, "source": source, "default_reason": why}
        (leaf / "languages.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
        n += 1
    print(f"{n} languages.json")

if __name__ == "__main__":
    main()
