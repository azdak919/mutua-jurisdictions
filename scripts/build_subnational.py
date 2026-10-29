#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Feuilles de sous-juridictions (lois coopératives infranationales) depuis les textes officiels.

Recensement : scripts/subnational/census.json → docs/SUBNATIONAL.md.
Feuilles : scripts/subnational/laws.json (minimums vérifiés à la main, article cité).

Usage :
  python3 scripts/build_subnational.py --fetch   # télécharge les sources dans $MUTUA_SUBNAT_CACHE (défaut /tmp/mutua-subnat)
  python3 scripts/build_subnational.py           # (ré)écrit les feuilles et docs/SUBNATIONAL.md
  python3 scripts/build_subnational.py --census  # docs/SUBNATIONAL.md seulement (sans cache)
"""
import json, os, re, subprocess, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "scripts" / "subnational"
CACHE = Path(os.environ.get("MUTUA_SUBNAT_CACHE", "/tmp/mutua-subnat"))
LAWS = json.loads((DATA / "laws.json").read_text())
LEG = "{http://www.legislation.gov.uk/namespaces/legislation}"
LANG_LABEL = {"en": "English", "fr": "Français", "es": "Español", "hi": "हिन्दी", "ur": "اردو", "zh": "中文"}


def write(p, s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s if s.endswith("\n") else s + "\n")


def fetch():
    CACHE.mkdir(parents=True, exist_ok=True)
    for L in LAWS:
        ext = {"legislation_gov_uk": "xml", "hklm_zip": "zip"}.get(L["parser"], "pdf")
        dest = CACHE / f"{L['id']}.{ext}"
        req = urllib.request.Request(L["fetch"], headers={"User-Agent": "mutua-jurisdictions"})
        with urllib.request.urlopen(req, timeout=120) as r:
            dest.write_bytes(r.read())
        if ext == "zip":
            import zipfile
            z = zipfile.ZipFile(dest)
            name = next(n for n in z.namelist() if re.search(L["member"], n))
            (CACHE / f"{L['id']}.xml").write_bytes(z.read(name))
            dest.unlink()
        if ext == "pdf":
            subprocess.run(["pdftotext", "-layout", str(dest), str(CACHE / f"{L['id']}.txt")], check=True)


def flat(e):
    return " ".join("".join(e.itertext()).split())


def legislation_gov_uk(L):
    r = ET.parse(CACHE / f"{L['id']}.xml").getroot()
    out = []
    for g in r.iter(LEG + "P1group"):
        t = g.find(LEG + "Title")
        title = flat(t) if t is not None else ""
        for p in g.findall(LEG + "P1"):
            n = flat(p.find(LEG + "Pnumber"))
            paras = []
            for sub in p:
                if sub.tag == LEG + "Pnumber":
                    continue
                kids = [k for k in sub if k.tag in (LEG + "P2", LEG + "P3")]
                if sub.tag == LEG + "P1para" and kids is not None:
                    for k in sub:
                        s = flat(k)
                        if s:
                            paras.append(s)
                else:
                    s = flat(sub)
                    if s:
                        paras.append(s)
            if not paras:
                paras = ["[No text in the revised version: repealed or not in force.]"]
            out.append({"num": n, "title": f"Section {n}. {title}".strip(), "head": title, "text": paras})
    return out


HKLM = "{http://www.xml.gov.hk/schemas/hklm/1.0}"


def hklm_zip(L):
    r = ET.parse(CACHE / f"{L['id']}.xml").getroot()
    out = []
    for sec in r.iter(HKLM + "section"):
        n = (sec.get("name") or "").lstrip("s")
        h = sec.find(HKLM + "heading")
        head = flat(h) if h is not None else ""
        paras = []
        for k in sec:
            if k.tag in (HKLM + "num", HKLM + "heading", HKLM + "sourceNote"):
                continue
            t = flat(k)
            if t:
                paras.append(t)
        out.append({"num": n, "title": f"Section {n}. {head}", "head": head, "text": paras or ["[No text.]"]})
    return out


def pr_ogp_pdf(L):
    lines = (CACHE / f"{L['id']}.txt").read_text().split("\n")
    out, cur, i = [], None, 0
    start = next(k for k, s in enumerate(lines) if re.match(r"\s*Artículo 1\.0\.", s) and k > 100)
    for s in lines[start:]:
        st = s.strip()
        m = re.match(r"Artículo (\d+[A-Z]?(?:\. ?\d+[A-Z]?)?)\.? — (.*)", st) or \
            re.match(r"Artículo (\d+[A-Z]?\.\d+[A-Z]?)\. ([A-ZÁÉÍÓÚ][^.]*\(\d+ L\.P\.R\.A\..*)", st)
        if m:
            num = m.group(1).replace(" ", "")
            head = re.sub(r"\s*\(\d+ L\.P\.R\.A\..*$", "", m.group(2)).strip().rstrip(".")
            cur = {"num": num, "title": f"Artículo {num}. {head}", "head": head, "text": []}
            out.append(cur)
            continue
        if not cur or not st or re.fullmatch(r"(PARTE|CAPITULO|CAPÍTULO) .*", st) or re.fullmatch(r"\d{1,3}", st) \
                or st.startswith("Rev.") or "www.ogp.pr.gov" in st or st.startswith("{Ir a"):
            continue
        if not cur["text"] and re.match(r"^[A-Z0-9.\s§]*\)$", st):  # fin de la cote L.P.R.A. sur deux lignes
            continue
        if cur["text"] and not re.match(r"^([a-z0-9]{1,3}[.)]|\(\w+\))\s", st) and not cur["text"][-1].endswith((".", ":", ";")):
            cur["text"][-1] += " " + st
        else:
            cur["text"].append(st)
    return out


INTENTS = [
    ("Co-operative basis / principles", r"principle|objet|objetivo|autonom|societies which may|meaning of|principio"),
    ("Name", r"\bname\b|nombre|razón social"),
    ("Founding", r"registration of society|number of persons|personas requeridas|asamblea constitutiva|incorporaci|formation"),
    ("Articles (statutes)", r"\brules\b|cláusulas|reglamento"),
    ("Membership and admission", r"member|socio|admisi"),
    ("Withdrawal / exclusion", r"withdraw|expulsion|separaci|retiro|baja"),
    ("General meeting", r"meeting|asamblea|convocatori|quórum"),
    ("Voting", r"vot"),
    ("Board / management", r"committee|director|junta"),
    ("Supervisory body / audit", r"audit|supervisi|fiscaliz"),
    ("Surplus / reserves", r"surplus|profit|reserv|sobrante|economías|excedente"),
    ("Share redemption", r"withdrawable share|redemp|devoluci|reembolso"),
    ("Dissolution and remaining assets", r"dissolution|winding|disoluci|liquidaci"),
]


def concord(arts, prefix):
    rows = []
    for label, pat in INTENTS:
        hits = [a["num"] for a in arts if re.search(pat, a["head"], re.I)]
        if hits:
            shown = hits[:8]
            rows.append((label, prefix + ", ".join(shown) + (" …" if len(hits) > 8 else "")))
    return rows


def header(L):
    return "\n".join([f"# {L['name_en']} — {L['law']}", "", f"- **Citation:** {L['citation']}",
                      f"- **Official source:** <{L['source_url']}>", f"- **Registry:** {L['registry']}", ""])


def mins_text(L):
    mi, out = L["minimums"], []
    if mi.get("founding_members_min"):
        out.append(f"at least {mi['founding_members_min']['value']} founding members ({mi['founding_members_min']['article']})")
    if mi.get("general_meeting_notice_days"):
        out.append(f"general meeting called at least {mi['general_meeting_notice_days']['value']} days ahead ({mi['general_meeting_notice_days']['article']})")
    if mi.get("board_min_seats"):
        out.append(f"board of at least {mi['board_min_seats']['value']} members ({mi['board_min_seats']['article']})")
    return out


def build_leaf(L):
    leaf = ROOT / L["path"]
    arts = globals()[L["parser"]](L)
    prefix = "s. " if L["parser"] in ("legislation_gov_uk", "hklm_zip") else "Art. "
    rows = concord(arts, prefix)
    ref = dict(rows)
    body = [header(L), "> Article-by-article archive prepared by Mutua from the official text linked below, for navigation. The official text prevails.", "",
            f"Text source: <{L['fetch']}>.", ""]
    for a in arts:
        body += [f"### {a['title']}", "", "```text"] + a["text"] + ["```", ""]
    write(leaf / "ARCHIVE_LOI.md", "\n".join(body))
    mins = mins_text(L)
    write(leaf / "CONCORDANCE.md", "\n".join([header(L), "## Mutua intent → provision of the law", "", "| Mutua intent | Provision(s) |", "|---|---|"]
          + [f"| {a} | {b} |" for a, b in rows]
          + ["", "Provisions are listed under the intent named in their official heading; see [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md).", "",
             "## Legal minimums used by the Studio", ""] + ([f"- {x[0].upper() + x[1:]}." for x in mins] or ["- None set by the law."])
          + ["", "Values not listed here use the Mutua defaults."]))
    r = lambda k: f" ({ref[k]})" if k in ref else ""
    fm = L["minimums"].get("founding_members_min")
    write(leaf / "STATUTS_TYPE.md", "\n".join([
        f"# Articles template — co-operative ({L['name_en']})", "", f"Under the {L['law']} ({L['citation']}){r('Articles (statutes)')}.", "",
        f"1. **Name:** [NAME], with the words required by the law{r('Name')}.", f"2. **Registered office:** [ADDRESS], {L['name']}.",
        "3. **Objects:** [OBJECTS].", "4. **Capital:** [amount per share]; members subscribe at least one share.",
        "5. **Liability:** limited to the contributions subscribed.",
        "6. **Founders:** [NAMES]; " + (f"at least {fm['value']} members ({fm['article']})." if fm else "the minimum number set by the law."),
        "7. **First board:** [NAMES AND ADDRESSES].", "", f"Official source: <{L['source_url']}>"]))
    write(leaf / "REGLEMENT_REGIE_INTERNE.md", "\n".join([
        f"# By-laws template — co-operative ({L['name_en']})", "", f"Under the {L['law']} ({L['citation']}).", "",
        f"1. **Membership**{r('Membership and admission')}: admission by the board on written application.",
        f"2. **Withdrawal and exclusion**{r('Withdrawal / exclusion')}.", f"3. **General meeting**{r('General meeting')}: annual meeting; notice as set out here.",
        f"4. **Voting**{r('Voting')}: one member, one vote.", f"5. **Board**{r('Board / management')}: [NUMBER] members, [TERM]-year terms.",
        f"6. **Audit**{r('Supervisory body / audit')}.", f"7. **Surplus and reserves**{r('Surplus / reserves')}.",
        f"8. **Dissolution**{r('Dissolution and remaining assets')}.", "", f"Official source: <{L['source_url']}>"]))
    imap = [("Democratic control", "Voting"), ("Open, voluntary membership", "Membership and admission"), ("Member economic participation", "Surplus / reserves"),
            ("Autonomy and governance", "Board / management"), ("Transparency", "Supervisory body / audit"), ("Founding", "Founding")]
    write(leaf / "INTENT_MAP.md", "\n".join([f"# Intent map — {L['name_en']}", "", f"| Core intent | Local anchor ({L['law']}) |", "|---|---|"]
          + [f"| {a} | {ref[b]} |" for a, b in imap if b in ref]))
    write(leaf / "README.md", "\n".join([header(L).rstrip(), f"- **Path:** `{L['path']}`", "", "## Files", "",
        "- [`CONCORDANCE.md`](./CONCORDANCE.md) — Mutua intents mapped to the provisions of the law.",
        "- [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md) — article-by-article archive of the law, with the official link.",
        "- [`STATUTS_TYPE.md`](./STATUTS_TYPE.md) / [`REGLEMENT_REGIE_INTERNE.md`](./REGLEMENT_REGIE_INTERNE.md) — templates under this law.",
        "- [`INTENT_MAP.md`](./INTENT_MAP.md), [`form_options.json`](./form_options.json), [`REF/BLUEPRINT.json`](./REF/BLUEPRINT.json).", "",
        f"> Scope: {L['scope_note']}", "", "## Get support", "", f"[{L['support'][0]}]({L['support'][1]})"]))
    fo = json.loads((ROOT / L["base"] / "form_options.json").read_text())
    for k in ("legal_minimums", "sector_classification", "defaults"):
        fo.pop(k, None)
    fo["jurisdiction"] = L["path"]
    fo["ui"] = {"language": L["default"]}
    langs = list(dict.fromkeys([L["default"]] + L["official"] + ["en", "fr"]))
    fo["language_options"] = [{"value": l, "label": LANG_LABEL.get(l, l)} for l in langs]
    fo["defaults"] = {"document_language": L["doc_lang"]}
    fo["legal_minimums"] = dict({"_source": {"title": L["law"], "url": L["source_url"]}}, **L["minimums"])
    write(leaf / "form_options.json", json.dumps(fo, ensure_ascii=False, indent=2))
    lj = {"schema_version": "1.0", "jurisdiction": L["id"], "official": L["official"], "default": L["default"],
          "choice": "user" if len(L["official"]) > 1 else "fixed", "basis": "statute", "source": L["lang_source"], "default_reason": L["lang_reason"]}
    write(leaf / "languages.json", json.dumps(lj, ensure_ascii=False, indent=2))
    bp = {"schema_version": "1.0", "jurisdiction": L["path"], "name": L["name"], "name_en": L["name_en"], "name_fr": L["name_fr"],
          "status": "scaffold", "primary_language": L["default"], "country": L["country"], "country_name": L["country_name"],
          "country_name_en": L["country_name_en"], "tier": "subnational", "legal_system": L["legal_system"], "cooperative_type": L["cooperative_type"],
          "maintained_by": "Unassigned — official source verified 2026-10-29", "latest_release": None,
          "monitored_laws": [{"id": "cooperative_law", "name": L["law"], "citation": L["citation"], "source_url": L["source_url"],
                              "bot_config": None, "governance_doc": "CONCORDANCE.md", "monitored": False}],
          "notes": L["scope_note"],
          "governance_documents": [
              {"file": "CONCORDANCE.md", "title": f"Concordance — Mutua to {L['law']}", "language": "en", "bot_counterpart": None},
              {"file": "ARCHIVE_LOI.md", "title": f"Article-by-article archive — {L['law']}", "language": "en", "bot_counterpart": None},
              {"file": "STATUTS_TYPE.md", "title": f"Articles template ({L['name_en']})", "language": "en", "bot_counterpart": None},
              {"file": "REGLEMENT_REGIE_INTERNE.md", "title": f"By-laws template ({L['name_en']})", "language": "en", "bot_counterpart": None}]}
    write(leaf / "REF" / "BLUEPRINT.json", json.dumps(bp, ensure_ascii=False, indent=2))
    print(L["id"], len(arts), "provisions,", len(rows), "intents")


# Question de portée sur la fiche parente : où la coop est-elle enregistrée ?
SCOPES = json.loads((DATA / "scopes.json").read_text())


def build_scopes():
    for S in SCOPES:
        scope = {"source": S["source"], "stay": list(S["stay"]), "redirects": [{"option": o, "jur": j} for o, j in S["redirects"].items()], "text": {}}
        for lang, t in S["text"].items():
            names = {o: S["names"][o].get(lang) or S["names"][o]["en"] for o in S["redirects"]}
            scope["text"][lang] = {"label": t["label"], "redirect": t["redirect"], "go": t["go"],
                                   "options": dict(t["stay"], **{o: t["region"].format(name=n) for o, n in names.items()}), "names": names}
        write(ROOT / S["leaf"] / "orientation_scope.json", json.dumps(scope, ensure_ascii=False, indent=2))


def census_md():
    C = json.loads((DATA / "census.json").read_text())
    have = {p.parent.parent.relative_to(ROOT).as_posix().lower().replace("/", "-") for p in ROOT.glob("*/*/REF/BLUEPRINT.json")}
    have |= {p.parent.parent.relative_to(ROOT).as_posix().lower() for p in ROOT.glob("*/REF/BLUEPRINT.json")}
    lab = {"national": "National", "subnational": "Infranational", "mixed": "Mixte", "unexamined": "Non examiné"}
    rows, n = [], {"subnational": 0, "mixed": 0, "national": 0, "unexamined": 0}
    miss, added = 0, 0
    for c in C["countries"]:
        n[c["model"]] += 1
        units = c.get("units", [])
        cells = []
        for u in units:
            st = "fiche" if u.get("leaf") and u["leaf"] in have else {"source_missing": "source manquante", "national_rules": "sans fiche (règles de constitution nationales)"}.get(u.get("status"), "à intégrer")
            if st == "source manquante":
                miss += 1
            cells.append(f"{u['name']} — {u['law']}" + (f" ([source]({u['url']}))" if u.get("url") else "") + f" · **{st}**" + (f" `{u['leaf']}`" if st == "fiche" else ""))
        src = f"[{c['source'][0]}]({c['source'][1]})" if c.get("source") else "—"
        rows.append(f"| {c['country']} | {lab[c['model']]} | {c['national']} | {'<br>'.join(cells) or '—'} | {src} | {c.get('note', '')} |")
    head = ["# Sous-juridictions coopératives — recensement", "",
            "Pour chaque pays : la loi coopérative est-elle nationale, infranationale (États, provinces, régions) ou mixte ?",
            "Sources : textes officiels (lien par ligne) et littérature comparée (ICA Legal Framework Analyses, Cooperatives Europe, OIT, SGECOL).",
            "Aucune donnée inventée : une unité sans texte officiel accessible en ligne est marquée **source manquante**.", "",
            f"- Pays examinés : {len(C['countries']) - n['unexamined']} — loi infranationale : {n['subnational']}, mixte : {n['mixed']}, nationale : {n['national']}.",
            f"- Unités infranationales recensées : {sum(len(c.get('units', [])) for c in C['countries'])} ; avec fiche Mutua : "
            f"{sum(1 for c in C['countries'] for u in c.get('units', []) if u.get('leaf') in have)} ; source manquante : {miss}.", "",
            "Généré par `python3 scripts/build_subnational.py --census` depuis `scripts/subnational/census.json`.", "",
            "| Pays | Modèle | Loi nationale | Unités infranationales (loi · état) | Source | Note |", "|---|---|---|---|---|---|"]
    write(ROOT / "docs" / "SUBNATIONAL.md", "\n".join(head + rows))


if __name__ == "__main__":
    if "--census" not in sys.argv:
        if "--fetch" in sys.argv:
            fetch()
        for L in LAWS:
            build_leaf(L)
        build_scopes()
    census_md()
