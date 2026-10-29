#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Feuilles des communautés autonomes espagnoles (ES/<CODE>) depuis les textes officiels.

Sources : API de données ouvertes du BOE (législation consolidée, texte et
métadonnées) ; pour la Catalogne, texte catalan consolidé du Portal Jurídic de
Catalunya (PDF DOGC), complété par la version consolidée du BOE pour les articles
modifiés après la consolidation catalane.

Usage :
  python3 scripts/build_es_ccaa.py --fetch   # télécharge les sources dans $MUTUA_ES_CACHE (défaut /tmp/mutua-es-ccaa)
  python3 scripts/build_es_ccaa.py           # (ré)écrit les feuilles ES/<CODE>
Paramètres vérifiés à la main, article par article : scripts/es_ccaa/laws.json.
"""
import json, os, re, subprocess, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
import board_roles

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "scripts" / "es_ccaa"
CACHE = Path(os.environ.get("MUTUA_ES_CACHE", "/tmp/mutua-es-ccaa"))
LAWS = json.loads((DATA / "laws.json").read_text())
API = "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/{}/{}"
CT_ELI = "https://portaljuridic.gencat.cat/eli/es-ct/l/2015/07/09/12/con/20170609/cat/pdf"
CT_PORTAL = "https://portaljuridic.gencat.cat/eli/es-ct/l/2015/07/09/12"


def get(url, dest):
    req = urllib.request.Request(url, headers={"Accept": "application/xml", "User-Agent": "mutua-jurisdictions"})
    with urllib.request.urlopen(req, timeout=60) as r:
        dest.write_bytes(r.read())


def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    for L in LAWS:
        get(API.format(L["boe"], "texto"), CACHE / f"{L['boe']}.xml")
        get(API.format(L["boe"], "metadatos"), CACHE / f"{L['boe']}.meta.xml")
    get(CT_ELI, CACHE / "CT-dogc.pdf")
    subprocess.run(["pdftotext", "-layout", str(CACHE / "CT-dogc.pdf"), str(CACHE / "CT-dogc.txt")], check=True)


def meta(boe):
    s = (CACHE / f"{boe}.meta.xml").read_text()
    f = lambda t: (re.search(rf"<{t}[^>]*>([^<]*)<", s) or [None, ""])[1]
    num = re.findall(r"<diario[^>]*>([^<]*)<", s)
    return {"diary": num[0] if num else "", "number": num[1] if len(num) > 1 else "",
            "published": f("fecha_publicacion"), "updated": f("fecha_actualizacion")[:8],
            "eli": f("url_eli"), "url": f("url_html_consolidada") or f"https://www.boe.es/buscar/act.php?id={boe}"}


def boe_articles(boe):
    r = ET.parse(CACHE / f"{boe}.xml").getroot()
    out = []
    for b in r.iter("bloque"):
        if b.get("tipo") != "precepto":
            continue
        vs = b.findall("version")
        if not vs:
            continue
        v, head, paras = vs[-1], None, []
        for p in v:
            t = " ".join("".join(p.itertext()).split())
            if not t:
                continue
            if head is None and (p.get("class") or "") == "articulo":
                head = t
                continue
            paras.append(t)
        title = (head or b.get("titulo", "")).replace("\xa0", " ")
        out.append({"id": b.get("id"), "title": title, "text": paras, "version": v.get("fecha_vigencia"), "by": v.get("id_norma")})
    return out


ORD = r"(Primera|Segona|Tercera|Quarta|Cinquena|Sisena|Setena|Vuitena|Novena|Desena|Onzena|Dotzena|Tretzena|Catorzena|Quinzena|Setzena|Dissetena|Divuitena|Dinovena|Vintena|Única)"


def dogc_articles():
    clean = [l.strip() for l in (CACHE / "CT-dogc.txt").read_text().split("\n")]
    clean = [s for s in clean if s != "Portal Jurídic de Catalunya" and not re.fullmatch(r"\d{1,3}", s)]
    for i, s in enumerate(clean):
        if s.startswith("Afectacions passives"):
            clean = clean[:i]
            break
    out, cur, section, started, i = [], None, "", False, 0
    while i < len(clean):
        s = clean[i]
        if re.fullmatch(r"(TÍTOL|CAPÍTOL|SECCIÓ|Secció) [IVXLC\d]+.*", s) or re.fullmatch(r"Secció (primera|segona|tercera|quarta|cinquena|sisena|setena|vuitena)", s):
            j = i + 1
            while j < len(clean) and not clean[j]:
                j += 1
            i = j + 1
            continue
        if s.startswith("DISPOSICI"):
            section = s.title()
            i += 1
            continue
        m = re.fullmatch(r"Article (\d+(?: bis| ter)?)\.?", s)
        m2 = re.fullmatch(ORD, s) if section else None
        if m or (m2 and started):
            started = True
            j = i + 1
            while j < len(clean) and not clean[j]:
                j += 1
            head = clean[j] if j < len(clean) else ""
            if m:
                title = f"Article {m.group(1)}. {head}"
            else:
                sec = section.replace("Disposicions", "Disposició").replace("Addicionals", "addicional").replace("Transitòries", "transitòria").replace("Finals", "final")
                title = f"{sec} {s.lower()}. {head}"
            cur = {"title": title, "text": []}
            out.append(cur)
            i = j + 1
            continue
        if s.startswith("Disposició derogatòria") or s == "DISPOSICIÓ DEROGARÒRIA":
            i += 1
            continue
        if cur is not None and s:
            if cur["text"] and not re.match(r"^(\d+\.|[a-z]\)|»|«)", s) and not cur["text"][-1].endswith((".", ":", ";")):
                cur["text"][-1] += " " + s
            else:
                cur["text"].append(s)
        i += 1
    return out


def num_of(title):
    m = re.match(r"(?:Artículo|Article) (\d+)", title)
    return int(m.group(1)) if m else None


# Intention Mutua → mots des intitulés officiels (espagnol, catalan).
INTENTS = [
    ("Co-operative basis / principles", r"concepto|principio|objeto|concepte|principis|objecte"),
    ("Name", r"denominaci"),
    ("Founding", r"constituci|n[úu]mero m[íi]nimo|nombre m[íi]nim|primer grado|primer grau|promotor"),
    ("Articles (statutes)", r"estatutos|estatuts"),
    ("Membership and admission", r"admisi|admissi|personas socias|^socios|condici[óo]n de soci|clases de soci|classes de soci"),
    ("Withdrawal / exclusion", r"\bbaja|baixa|expulsi"),
    ("General meeting", r"asamblea|assemble|convoca"),
    ("Voting", r"\bvoto|\bvot\b|adopci[óo]n de acuerdos|adopci[óo] d.acords|acords"),
    ("Board / management", r"consejo rector|consell rector|administrador|[óo]rgano de administraci"),
    ("Supervisory body / audit", r"intervenci|auditor"),
    ("Surplus / reserves", r"fondo|fons|excedente|excedent|reserva|resultado"),
    ("Share redemption", r"reembolso|reemborsament"),
    ("Dissolution and remaining assets", r"disoluci|dissoluci|liquidaci|adjudicaci"),
]


def ranges(nums):
    nums = sorted(set(nums))
    out, a = [], None
    for n in nums:
        if a is None:
            a = b = n
        elif n == b + 1:
            b = n
        else:
            out.append((a, b)); a = b = n
    if a is not None:
        out.append((a, b))
    return ", ".join(f"{x}" if x == y else f"{x}–{y}" for x, y in out)


def concord(arts):
    rows = []
    for label, pat in INTENTS:
        ns = [num_of(a["title"]) for a in arts if num_of(a["title"]) and re.search(pat, a["title"].split(".", 1)[-1], re.I)]
        ns = sorted(set(ns))
        groups = []
        for n in ns:  # groupes d'articles voisins ; on garde le plus fourni (partie générale)
            if groups and n - groups[-1][-1] <= 8:
                groups[-1].append(n)
            else:
                groups.append([n])
        ns = (groups[0] if label.startswith("Co-operative basis") else max(groups, key=len)) if groups else []
        if ns:
            rows.append((label, "Art. " + ranges(ns)))
    return rows


def md_archive(L, m, arts, note):
    h = header(L, m)
    body = [h, "> Article-by-article archive prepared by Mutua from the text linked below, for navigation. The official text prevails.", "", note, ""]
    for a in arts:
        body += [f"### {a['title']}", "", "```text"] + a["text"] + ["```", ""]
    return "\n".join(body)


def header(L, m):
    return "\n".join([f"# {L['name_en']} — {L['law']}", "",
                      f"- **Citation:** {citation(L, m)}",
                      f"- **Official source:** <{L.get('source_url') or m['url']}>",
                      f"- **Registry:** {L.get('registry') or 'Registro de Cooperativas of the autonomous community'}", ""])


def citation(L, m):
    if L.get("citation"):
        return L["citation"]
    pub = m["published"]
    d = f"{pub[6:8]}/{pub[4:6]}/{pub[:4]}" if pub else ""
    return f"{m['diary']} núm. {m['number']}, {d} ({L['boe']})".strip()


def mins_text(L):
    mi = L["minimums"]
    out = []
    if mi.get("founding_members_min"):
        out.append(f"at least {mi['founding_members_min']['value']} members for a first-degree co-operative ({mi['founding_members_min']['article']})")
    if mi.get("general_meeting_notice_days"):
        out.append(f"general meeting called at least {mi['general_meeting_notice_days']['value']} days ahead ({mi['general_meeting_notice_days']['article']})")
    if mi.get("board_min_seats"):
        out.append(f"governing board of at least {mi['board_min_seats']['value']} members ({mi['board_min_seats']['article']})")
    if mi.get("single_administrator_max_members"):
        s = mi["single_administrator_max_members"]
        out.append(f"single administrator possible up to {s['value']} members ({s['article']})")
    return out


CNAE = [("A", "Agricultura, ganadería, silvicultura y pesca"), ("B", "Industrias extractivas"), ("C", "Industria manufacturera"),
        ("D", "Suministro de energía eléctrica, gas, vapor y aire acondicionado"),
        ("E", "Suministro de agua, actividades de saneamiento, gestión de residuos y descontaminación"), ("F", "Construcción"),
        ("G", "Comercio al por mayor y al por menor"), ("H", "Transporte y almacenamiento"), ("I", "Hostelería"),
        ("J", "Actividades de edición, radiodifusión y producción y distribución de contenidos"),
        ("K", "Telecomunicaciones, programación informática, consultoría, infraestructura informática y otros servicios de información"),
        ("L", "Actividades financieras y de seguros"), ("M", "Actividades inmobiliarias"), ("N", "Actividades profesionales, científicas y técnicas"),
        ("O", "Actividades administrativas y servicios auxiliares"), ("P", "Administración pública y defensa; Seguridad Social obligatoria"),
        ("Q", "Educación"), ("R", "Actividades sanitarias y de servicios sociales"), ("S", "Actividades artísticas, deportivas y de entretenimiento"),
        ("T", "Otros servicios"), ("U", "Actividades de los hogares como empleadores de personal doméstico y como productores de bienes y servicios para uso propio"),
        ("V", "Organismos extraterritoriales")]
CNAE_SRC = {"name": "CNAE-2025", "title": "Real Decreto 10/2025, de 14 de enero, por el que se aprueba la Clasificación Nacional de Actividades Económicas 2025 (CNAE-2025)",
            "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2025-587"}


def sector_classification():
    return dict(CNAE_SRC, sections=[{"code": c, "label": l} for c, l in CNAE])


LANG_LABEL = {"es": "Español", "ca": "Català", "gl": "Galego", "eu": "Euskara", "en": "English", "fr": "Français"}


def legal_minimums(L, m):
    url = L.get("source_url") or m["url"]
    out = {"_source": {"title": L["law"], "url": url}}
    for k, v in L["minimums"].items():
        if v:
            out[k] = v
    return out


def form_options(L, m, base):
    fo = json.loads(json.dumps(base))
    fo["jurisdiction"] = f"ES/{L['code']}"
    fo["ui"] = {"language": L["default"]}
    langs = list(dict.fromkeys([L["default"]] + L["official"] + ["en"]))
    fo["language_options"] = [{"value": l, "label": LANG_LABEL[l]} for l in langs]
    fo["defaults"] = {"document_language": L["default"]}
    fo["legal_minimums"] = legal_minimums(L, m)
    fo["sector_classification"] = sector_classification()
    return fo


def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s if s.endswith("\n") else s + "\n")


def build():
    base = json.loads((ROOT / "ES" / "form_options.json").read_text())
    base.pop("legal_minimums", None); base.pop("sector_classification", None); base.pop("board_roles", None)
    for L in LAWS:
        code, leaf = L["code"], ROOT / "ES" / L["code"]
        m = meta(L["boe"])
        arts_es = boe_articles(L["boe"])
        if code == "CT":
            arts = dogc_articles()
            by_num = {num_of(a["title"]): a for a in arts_es if num_of(a["title"])}
            later = {n for n, a in by_num.items() if a["version"] and a["version"] > "20170609"}
            fixed = []
            for a in arts:
                n = num_of(a["title"])
                if n in later:
                    b = by_num[n]
                    fixed.append({"title": a["title"], "text": [f"[Current wording after {b['by']}, in force since {b['version'][:4]}-{b['version'][4:6]}-{b['version'][6:]}; official Spanish version published in the BOE.]"] + b["text"]})
                else:
                    fixed.append(a)
            arts = fixed
            note = (f"Text source: Portal Jurídic de Catalunya, consolidated Catalan text in force since 2017-06-09 (<{CT_ELI}>). "
                    f"Articles {', '.join(str(n) for n in sorted(later))} were amended later; for them the archive gives the consolidated wording from the BOE (<{m['url']}>), updated {m['updated'][:4]}-{m['updated'][4:6]}-{m['updated'][6:]}.")
        else:
            arts = arts_es
            note = f"Text source: BOE consolidated legislation (legislación consolidada), version updated {m['updated'][:4]}-{m['updated'][4:6]}-{m['updated'][6:]}, official."
        url = L.get("source_url") or m["url"]
        rows = concord([a for a in arts])
        ref = dict(rows)
        mins = mins_text(L)
        write(leaf / "ARCHIVE_LOI.md", md_archive(L, m, arts, note))
        write(leaf / "CONCORDANCE.md", "\n".join([header(L, m).rstrip(), "", "## Mutua intent → article of the law", "", "| Mutua intent | Article(s) |", "|---|---|"]
              + [f"| {a} | {b} |" for a, b in rows]
              + ["", "Articles are listed under the intent named in their official heading; see [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md).", "",
                 "## Legal minimums used by the Studio", ""]
              + ([f"- {x[0].upper() + x[1:]}." for x in mins] or ["- None recorded yet."])
              + ["", "Values not listed here use the Mutua defaults."]))
        def r(k):
            return f" ({ref[k]})" if k in ref else ""
        fm = L["minimums"].get("founding_members_min")
        write(leaf / "STATUTS_TYPE.md", "\n".join([
            f"# Articles template — co-operative ({L['name_en']})", "",
            f"Under the {L['law']} ({citation(L, m)}){r('Articles (statutes)')}.", "",
            f"1. **Name:** [NAME], with the words required by the law{r('Name')}.",
            f"2. **Registered office:** [ADDRESS], {L.get('name_ca') or L['name_es']}.",
            "3. **Objects:** [OBJECTS].",
            "4. **Capital:** [amount per share]; members subscribe at least one share.",
            "5. **Liability:** limited to the contributions subscribed.",
            f"6. **Founders:** [NAMES]; " + (f"at least {fm['value']} members ({fm['article']})." if fm else "the minimum number set by the law."),
            "7. **First board:** [NAMES AND ADDRESSES].", "", f"Official source: <{url}>"]))
        write(leaf / "REGLEMENT_REGIE_INTERNE.md", "\n".join([
            f"# By-laws template — co-operative ({L['name_en']})", "", f"Under the {L['law']} ({citation(L, m)}).", "",
            f"1. **Membership**{r('Membership and admission')}: admission by the board on written application.",
            f"2. **Withdrawal and exclusion**{r('Withdrawal / exclusion')}.",
            f"3. **General meeting**{r('General meeting')}: annual meeting; notice as set out here.",
            f"4. **Voting**{r('Voting')}: one member, one vote.",
            f"5. **Board**{r('Board / management')}: [NUMBER] members, [TERM]-year terms.",
            f"6. **Audit**{r('Supervisory body / audit')}.",
            f"7. **Surplus and reserves**{r('Surplus / reserves')}.",
            f"8. **Dissolution**{r('Dissolution and remaining assets')}.", "", f"Official source: <{url}>"]))
        imap = [("Democratic control", "Voting"), ("Open, voluntary membership", "Membership and admission"), ("Member economic participation", "Surplus / reserves"),
                ("Autonomy and governance", "Board / management"), ("Transparency", "Supervisory body / audit"), ("Founding", "Founding")]
        write(leaf / "INTENT_MAP.md", "\n".join([f"# Intent map — {L['name_en']}", "", f"| Core intent | Local anchor ({L['law']}) |", "|---|---|"]
              + [f"| {a} | {ref[b]} |" for a, b in imap if b in ref]))
        langs = " and ".join({"ca": "Catalan", "es": "Spanish"}.get(l, l) for l in ([L["default"]] if code == "CT" else ["es"]))
        write(leaf / "README.md", "\n".join([header(L, m).rstrip() + "\n" + f"- **Path:** `ES/{code}` · **Language of the archived text:** {langs}", "",
            "## Files", "",
            "- [`CONCORDANCE.md`](./CONCORDANCE.md) — Mutua intents mapped to the articles of the law.",
            "- [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md) — article-by-article archive of the law, with the official link.",
            "- [`STATUTS_TYPE.md`](./STATUTS_TYPE.md) / [`REGLEMENT_REGIE_INTERNE.md`](./REGLEMENT_REGIE_INTERNE.md) — templates under this law.",
            "- [`INTENT_MAP.md`](./INTENT_MAP.md), [`form_options.json`](./form_options.json), [`REF/BLUEPRINT.json`](./REF/BLUEPRINT.json).", "",
            f"> Scope: co-operatives whose co-operative activity with their members takes place mainly in {L['name_en']}. Co-operatives active in several autonomous communities with none as their main one, and those in Ceuta and Melilla, fall under the State law (leaf `ES`).", "",
            "## Get support", "", "[CEPES](https://www.cepes.es/)"]))
        write(leaf / "form_options.json", json.dumps(board_roles.apply(form_options(L, m, base), "ES/" + code), ensure_ascii=False, indent=2))
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_languages import OVR
        jid = f"es-{code.lower()}"
        if jid in OVR:
            off, dft, choice, basis, source, why = OVR[jid]
        else:
            off, dft, choice, basis, source, why = [L["default"]], L["default"], "fixed", "language_of_the_law", None, "Langue du texte de loi de la feuille."
        lj = {"schema_version": "1.0", "jurisdiction": jid, "official": off, "default": dft, "choice": choice, "basis": basis,
              "source": source or {"title": L["law"], "url": url}, "default_reason": why}
        write(leaf / "languages.json", json.dumps(lj, ensure_ascii=False, indent=2))
        bp = {"schema_version": "1.0", "jurisdiction": f"ES/{code}", "name": L["name_ca"] if code == "CT" else L["name_es"], "name_en": L["name_en"], "name_fr": L["name_fr"],
              "status": "scaffold", "primary_language": L["default"], "country": "ES", "country_name": "España", "country_name_en": "Spain",
              "tier": "subnational", "legal_system": "civil_law", "cooperative_type": "sociedad cooperativa",
              "maintained_by": f"Unassigned — official source verified {m['updated'][:4]}-{m['updated'][4:6]}-{m['updated'][6:]}", "latest_release": None,
              "monitored_laws": [{"id": "cooperative_law", "name": L["law"], "citation": citation(L, m), "source_url": url,
                                  "bot_config": None, "governance_doc": "CONCORDANCE.md", "monitored": False}],
              "notes": f"Autonomous community law. Official text: {url}. Applies to co-operatives whose co-operative activity takes place mainly in {L['name_en']}.",
              "governance_documents": [
                  {"file": "CONCORDANCE.md", "title": f"Concordance — Mutua to {L['law']}", "language": "en", "bot_counterpart": None},
                  {"file": "ARCHIVE_LOI.md", "title": f"Article-by-article archive — {L['law']}", "language": "en", "bot_counterpart": None},
                  {"file": "STATUTS_TYPE.md", "title": f"Articles template ({L['name_en']})", "language": "en", "bot_counterpart": None},
                  {"file": "REGLEMENT_REGIE_INTERNE.md", "title": f"By-laws template ({L['name_en']})", "language": "en", "bot_counterpart": None}]}
        write(leaf / "REF" / "BLUEPRINT.json", json.dumps(bp, ensure_ascii=False, indent=2))
        print(code, len(arts), "articles,", len(rows), "intents")


if __name__ == "__main__":
    if "--fetch" in sys.argv:
        fetch()
    build()


ES_MINIMUMS = {
    "_source": {"title": "Ley 27/1999, de 16 de julio, de Cooperativas", "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1999-15681"},
    "general_meeting_notice_days": {"value": 15, "article": "Art. 24.1"},
    "founding_members_min": {"value": 3, "article": "Art. 8"},
    "board_min_seats": {"value": 3, "article": "Art. 33"},
    "single_administrator_max_members": {"value": 9, "article": "Art. 32.1"},
    "small_coop_board": {"members_max": 3, "seats": 2, "article": "Art. 33"},
}
SCOPE_TEXT = {
    "es": {"label": "¿Dónde se desarrollará sobre todo la actividad de la cooperativa con sus socios?",
           "stay": {"several": "En varias comunidades autónomas, sin que ninguna sea la principal", "ceuta_melilla": "Sobre todo en Ceuta o Melilla"},
           "region": "Sobre todo en {name}", "redirect": "Esta cooperativa se rige por la ley de cooperativas de {name}.", "go": "Abrir la ficha de {name}"},
    "en": {"label": "Where will the co-operative mainly work with its members?",
           "stay": {"several": "In several autonomous communities, none of them the main one", "ceuta_melilla": "Mainly in Ceuta or Melilla"},
           "region": "Mainly in {name}", "redirect": "This co-operative falls under the co-operatives law of {name}.", "go": "Open the {name} sheet"},
    "fr": {"label": "Où la coopérative exercera-t-elle surtout son activité avec ses membres ?",
           "stay": {"several": "Dans plusieurs communautés autonomes, sans qu'aucune soit la principale", "ceuta_melilla": "Surtout à Ceuta ou Melilla"},
           "region": "Surtout en {name}", "redirect": "Cette coopérative relève de la loi sur les coopératives de {name}.", "go": "Ouvrir la fiche {name}"},
}


def build_es_state():
    """Feuille ES (loi de l'État) : minimums légaux, classification CNAE, question de champ d'application."""
    f = ROOT / "ES" / "form_options.json"
    fo = json.loads(f.read_text())
    fo["legal_minimums"] = ES_MINIMUMS
    fo["sector_classification"] = sector_classification()
    write(f, json.dumps(fo, ensure_ascii=False, indent=2))
    regions = sorted(LAWS, key=lambda L: L["name_es"])
    scope = {"source": {"title": "Ley 27/1999, de 16 de julio, de Cooperativas, art. 2", "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1999-15681"},
             "stay": ["several", "ceuta_melilla"],
             "redirects": [{"option": L["code"].lower(), "jur": f"es-{L['code'].lower()}"} for L in regions],
             "text": {}}
    for lang, t in SCOPE_TEXT.items():
        nm = lambda L: L.get(f"name_{lang}") or L["name_es"]
        scope["text"][lang] = {"label": t["label"], "redirect": t["redirect"], "go": t["go"],
                               "options": dict(t["stay"], **{L["code"].lower(): t["region"].format(name=nm(L)) for L in regions}),
                               "names": {L["code"].lower(): nm(L) for L in regions}}
    write(ROOT / "ES" / "orientation_scope.json", json.dumps(scope, ensure_ascii=False, indent=2))
    bp_f = ROOT / "ES" / "REF" / "BLUEPRINT.json"
    bp = json.loads(bp_f.read_text())
    bp["name"] = "España (ley estatal: varias comunidades autónomas, Ceuta y Melilla)"
    bp["name_en"] = "Spain (State law: several autonomous communities, Ceuta and Melilla)"
    bp["name_fr"] = "Espagne (loi de l'État : plusieurs communautés autonomes, Ceuta et Melilla)"
    write(bp_f, json.dumps(bp, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build_es_state()
