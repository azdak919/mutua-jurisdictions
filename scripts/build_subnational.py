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
import collections, html as htmllib, json, os, re, subprocess, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
import board_roles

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
        for S in L.get("parts", []):
            if not S.get("fetch"):
                continue
            dest = CACHE / f"{S['key']}.{S['kind']}"
            if dest.exists():
                continue
            req = urllib.request.Request(S["fetch"], headers={"User-Agent": "mutua-jurisdictions"})
            with urllib.request.urlopen(req, timeout=180) as r:
                dest.write_bytes(r.read())
            if S["kind"] == "pdf":
                subprocess.run(["pdftotext", "-layout", str(dest), str(CACHE / f"{S['key']}.txt")], check=True)
        if "parts" in L:
            continue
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


HEAD = re.compile(r"^\s{0,14}(\d{1,3}[A-Z]{0,3})\.?\s{1,14}(\S.*?)\s*$")
def toc_entries(lines):
    ents, k = [], 0
    while k < len(lines):
        m = HEAD.match(lines[k])
        if m:
            title = m.group(2); j = k
            pg = re.search(r"(?:\s*\.{2,}\s*|\s{2,})(\d{1,4})$", title)
            while not pg and j + 1 < len(lines) and j - k < 2:
                nx = lines[j + 1]
                ind = lambda x: len(x) - len(x.lstrip())
                if not nx.strip() or (HEAD.match(nx) and ind(nx) <= ind(lines[k]) + 4): break
                j += 1; title += " " + nx.strip()
                pg = re.search(r"(?:\s*\.{2,}\s*|\s{2,})(\d{1,4})$", title)
            if pg:
                t = title[:pg.start()].strip().rstrip(".").strip()
                if t and t[0].isupper():
                    ents.append((m.group(1), " ".join(t.split()), j)); k = j + 1; continue
        k += 1
    return ents
def toc_nopage(lines):
    """Table sans numéros de page (annexe NSW de la loi victorienne) : « N  Titre » + suites indentées."""
    ents, k = [], 0
    while k < len(lines):
        m = re.match(r"^\s+(\d{1,3}[A-Z]?)\s{2,}(\S.*)$", lines[k])
        if m:
            t, j = m.group(2).strip(), k
            while j + 1 < len(lines) and re.match(r"^\s{12,}[a-zA-Z(]", lines[j + 1]) and not re.match(r"^\s+\d", lines[j + 1]):
                j += 1
                t += " " + lines[j].strip()
            if ents and int(re.match(r"\d+", m.group(1)).group()) < int(re.match(r"\d+", ents[-1][0]).group()):
                break  # fin de la table de la loi locale
            ents.append((m.group(1), " ".join(t.split()), j))
            k = j + 1
            continue
        k += 1
    return ents


def au_pdf_text(path, start_after=None, stop_pat=None, seg_labels=None, lines_range=None, blk=None):
    done = set()
    raw = open(path, errors="ignore").read().split("\n")
    if lines_range:
        raw = raw[lines_range[0] - 1:lines_range[1]]
    # En-têtes et pieds de page : lignes répétées situées près d'un saut de page (\f), jamais dans le corps.
    zone, nonblank = set(), [k for k, x in enumerate(raw) if x.strip()]
    starts = [i for i, k in enumerate(nonblank) if raw[k].startswith("\f")]
    for i in starts:
        zone.update(nonblank[max(0, i - 4):i] + nonblank[i:i + 4])
    lines = [x.lstrip("\f") for x in raw]
    ents = toc_entries(lines) or toc_nopage(lines)
    pos = ents[-1][2] + 1
    if start_after:
        pos = max(pos, next(k for k, s in enumerate(lines) if re.match(start_after, s)))
    cnt = collections.Counter(" ".join(lines[k].split()) for k in zone)
    rep = {k for k, v in cnt.items() if v >= 5}
    hdr = lambda k, st: k in zone and (" ".join(st.split()) in rep or re.search(r"(Act|Law|Regulations?)( \([A-Za-z ]+\))? (Act )?\d{4}\s+\d{1,4}$|^\d{1,4}\s+\S.*(Act|Law) \d{4}", " ".join(st.split())))
    found = []
    for num, title, _ in ents:
        w = re.escape(" ".join(title.split()[:3]))
        w = w.replace(r"\ ", r"\s+")
        pat = re.compile(r"^(?:S\. ?[\w()]+\s+)?\s{0,26}" + re.escape(num) + r"\.?\s+" + w)
        for k in range(pos, len(lines)):
            if pat.match(lines[k]):
                found.append((num, title, k)); pos = k + 1; break
    end = len(lines)
    if stop_pat:
        end = next((k for k in range(found[-1][2] if found else 0, len(lines)) if re.match(stop_pat, lines[k].strip())), len(lines))
    out, seg, prevn = [], 0, 0
    for i, (num, title, k) in enumerate(found):
        n = int(re.match(r"\d+", num).group())
        if n < prevn:
            seg += 1
        prevn = n
        lab = (seg_labels[seg] if seg_labels and seg < len(seg_labels) else (f"Sch {seg} cl " if seg else ""))
        stop = found[i + 1][2] if i + 1 < len(found) else end
        # sauter les lignes de titre (titre sur 1-3 lignes)
        body, consumed, tl = [], 0, len(title)
        acc = re.match(r"^(?:S\. ?[\w()]+\s+)?\s*\d+[A-Z]*\.?\s+(.*)$", lines[k]).group(1)
        k2 = k + 1
        while len(" ".join(acc.split())) < tl and k2 < stop and lines[k2].strip() and not re.match(r"^\s*\(", lines[k2]):
            acc += " " + lines[k2].strip(); k2 += 1
        tail = False  # titre de partie/division entre deux sections : tout le reste jusqu'à la section suivante
        for kk in range(k2, stop):
            s = lines[kk]
            st = re.sub(r"\s{3,}S\. ?\d+[A-Z]*\s*$", "", s).strip()
            if tail or (st and hdr(kk, st)):
                continue
            if re.match(r"^(PART|DIVISION|SUBDIVISION|CHAPTER|Part|Division|Subdivision|Chapter)\s+\d+[A-Z.\d]*\b", st) and (not body or body[-1].endswith((".", ";", ":", "]", "—"))):
                if kk not in zone:
                    tail = True
                continue
            if blk and any(re.match(b["at"], st) for b in blk if b["num"] not in done):
                b = next(b for b in blk if b["num"] not in done and re.match(b["at"], st))
                done.add(b["num"])
                out.append({"seg": seg, "num": lab + num, "head": title, "text": body or ["[No text.]"]})
                num, title, lab, body = b["num"], b["head"], "", []
                continue
            if not st or re.fullmatch(r"(page )?\d{1,4}", st, re.I) or re.match(r"^(Authorised|Page \d|\[PCO|As at \d|Published on|Effective:|Republication|R\d+\s*$|Official Version|Compilation No|s{1,2}\. ?\d+[A-Z]*(-\d+[A-Z]*)?$|S\. ?\d+[A-Z]*$|page \d+\b|.*Official Version|.*\s{3,}(Part|Division|Subdivision|Schedule|Chapter)\s+\d+[A-Z]?$|Endnotes$|Annexure$|R\d+\s{3,}|\d\d/\d\d/\d\d\s|Section \d+[A-Z]*$|Modification \[[\w.]+\]$|.*Effective: \d\d/)", st):
                continue
            st = " ".join(st.split())
            if re.fullmatch(r"(cl|r|s)\. ?\d+[A-Z]*", st):
                continue
            if body and not re.match(r"^(\(\w{1,5}\)|Note|Penalty|Example|\[)", st) and not body[-1].endswith((".", ":", ";", "—", "]")):
                body[-1] += ("" if re.search(r"\w-$", body[-1]) and not body[-1].endswith(("co-", "Co-")) else " ") + st
            else:
                body.append(st)
        out.append({"seg": seg, "num": lab + num, "head": title, "text": body or ["[No text.]"]})
    return out


# --- Australie : textes des offices de rédaction des États (HTML « PCO » et PDF autorisés) ---
HEADING_LINE = re.compile(r"^(CHAPTER|PART|DIVISION|SUBDIVISION|Chapter|Part|Division|Subdivision)\s+\d+[A-Z]*\b")


def pco_text(frag):
    frag = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", "", frag)
    frag = re.sub(r'(?i)<span class="ListNumber">([^<]*)</span>', r"\1 ", frag)
    frag = re.sub(r"(?i)<(blockquote|p|div|tr|li|br)[^>]*>", "\n", frag)
    t = htmllib.unescape(re.sub(r"<[^>]+>", "", frag))
    out = [" ".join(x.split()) for x in t.split("\n") if x.strip() and not HEADING_LINE.match(x.strip())]
    return [x for x in out if not x.startswith("<")]


def pco_html(S):
    s = (CACHE / f"{S['key']}.html").read_text(errors="ignore")
    pa = re.compile(r'<P class="HeadingParagraph"><a name="(?:sch\.(\d+)-)?sec\.([\w.]+)"></a><B class="HeadingStyle">[^<]*</B><span class="HeadingName">(.*?)</span></P>', re.I | re.S)
    pb = re.compile(r'<a name="GS([\w.]+)@EN"></a><B class="HeadingStyle">[^<]*</B>(?:&nbsp;|\s)*<B class="HeadingStyle">(.*?)</B>', re.I | re.S)
    ms = [(m, m.group(1), m.group(2), m.group(3)) for m in pa.finditer(s)] or [(m, None, m.group(1), m.group(2)) for m in pb.finditer(s)]
    out = []
    for k, (m, sch, num, head) in enumerate(ms):
        body = s[m.end():ms[k + 1][0].start() if k + 1 < len(ms) else len(s)]
        body = re.split(r'<div class="(?:Chapter|Part|Division|Schedule)HeadingParagraph"|<div class="footer|id="footer|<footer|<a name="(?:Gs|Sc|JS)|class="PartHeadingParagraph"', body)[0]
        body = re.sub(r"<[^>]*$", "", body)
        head = " ".join(htmllib.unescape(re.sub("<[^>]+>", "", head)).split())
        out.append({"num": f"Sch {sch} cl {num}" if sch else num, "head": head, "text": pco_text(body) or ["[No text.]"]})
    js = s.find('<a name="JS1@EN">')
    if js > 0:  # annexes (variante Tasmanie) : un seul bloc, en texte
        out.append({"num": "Schedules", "head": "Schedules 1–4", "text": pco_text(re.split(r"<footer|id=\"footer", s[js:])[0])})
    return out


def au_pdf(S):
    o = S.get("opts", {})
    arts = au_pdf_text(CACHE / f"{S['key']}.txt", o.get("start_after"), o.get("stop"), o.get("segments"), o.get("lines"), o.get("blocks"))
    keep = o.get("keep_segments")
    return [a for a in arts if a["seg"] not in o.get("drop_segments", []) and (keep is None or a["seg"] in keep)]


def margin_strip(x, head):
    """Retire la note marginale (titre de la section, parfois coupé sur plusieurs lignes) en fin de ligne."""
    hw = head.lower().replace("‟", "'").split()
    if x.rstrip(".").lower().endswith(" " + " ".join(hw)):
        return x[:len(x.rstrip(".")) - len(" ".join(hw))].rstrip()
    w = x.split()
    for n in range(min(len(hw), len(w) - 3), 1, -1):  # note marginale collée (un seul espace), au moins deux mots
        frag = [t.lower().replace("‟", "'").rstrip(".") for t in w[-n:]]
        if any([h.rstrip(".") for h in hw[i:i + n]] == frag for i in range(len(hw) - n + 1)):
            return x[:x.rstrip().rfind(w[-n])].rstrip()
    m = re.search(r"^(.*\S)\s{2,}(\S.*)$", x)
    if m:
        frag = m.group(2).lower().replace("‟", "'").rstrip(".").split()
        if frag and any(hw[i:i + len(frag)] == frag for i in range(len(hw))):
            return m.group(1)
    elif x.strip() and len(x) - len(x.lstrip()) > 40:
        frag = x.strip().lower().rstrip(".").split()
        if any(hw[i:i + len(frag)] == frag for i in range(len(hw))):
            return ""
    return x


# --- Pakistan : PDF des codes provinciaux (notes marginales à droite, notes de bas de page numérotées) ---
def margin_pdf(S):
    o = S.get("opts", {})
    lines = (CACHE / f"{S['key']}.txt").read_text(errors="ignore").replace("\f", "\n").split("\n")
    body_at = next(k for k, x in enumerate(lines) if re.match(o["body_start"], x.strip()) and k > 50)
    toc = []
    for x in lines[:body_at]:
        m = re.match(r"^\s{0,12}(\d{1,3}(?:[-.]?[A-Z]{1,2})?)\.\s{2,}(\S.*?)\s*$", x)
        if m:
            toc.append([m.group(1).replace("-", "").replace(".", ""), " ".join(m.group(2).split()).rstrip(".")])
        elif toc and re.match(r"^\s{14,}[a-z(]", x) and not toc[-1][1].endswith("."):
            toc[-1][1] += " " + x.strip()
    out, cur, foot, ti = [], None, False, 0
    FN = r"(Sub|Subs|Added|Ins|Inserted|Section|Substituted|Deleted|Omitted|The (word|Original|words)|Renumbered|Words|Proviso|Clause|Re-numbered|Amended|Rep|Repealed|For)\b"
    rest = lines[body_at:]
    for k, x in enumerate(rest):
        st = x.strip()
        if re.fullmatch(r"\d{1,3}\s*\|\s*P\s*a\s*g\s*e|\d{1,3}\|Page", st):
            foot = False
            continue
        if foot:
            continue
        nxt = next((y.strip() for y in rest[k + 1:k + 3] if y.strip()), "")
        if re.match(r"^\d{1,2}\s+" + FN, st) and not re.match(r"^\s{8,}", x) or \
                re.fullmatch(r"\d{1,2}", st) and not re.match(r"^\s{8,}", x) and re.match(FN, nxt):
            foot = True
            continue
        m = re.match(r"^\s{0,10}\[?(\d{1,3})(?:[-.]?([A-Z]{1,2}))?\.\s", x)
        if m and ti < len(toc) and (m.group(1) + (m.group(2) or "")) == toc[ti][0]:
            cur = {"num": toc[ti][0], "head": toc[ti][1], "text": []}
            out.append(cur); ti += 1
            x = x[m.end():]
        if not cur:
            continue
        x = margin_strip(x.rstrip(), cur["head"])
        st = " ".join(re.sub(r"(?<=\w)\d{1,2}\[", "[", x).split())
        if not st or re.fullmatch(r"\d{1,2}", st):
            continue
        t = cur["text"]
        if t and not re.match(r"^(\(\w{1,5}\)|\[\(|Provided|Explanation)", st) and not t[-1].endswith((".", ":", ";", "]", "—", "–")):
            t[-1] += " " + st
        else:
            t.append(st)
    for a in out:
        a["text"] = a["text"] or ["[No text.]"]
    return out


# --- Pakistan (Sindh) : PDF de l'Assemblée provinciale sans table des matières ; notes marginales en colonne droite ---
def column_pdf(S):
    import pymupdf  # lecture locale du PDF officiel
    o = S.get("opts", {})
    split, foot = o.get("margin_x", 465), o.get("foot_y", 720)
    d = pymupdf.open(CACHE / f"{S['key']}.pdf")
    body, notes = [], []  # (page, y, x, texte)
    for pi, p in enumerate(d):
        rows, marg = collections.defaultdict(list), []
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    t = sp["text"]
                    if not t.strip() or sp["bbox"][1] > foot:
                        continue
                    if sp["bbox"][0] >= split:
                        marg.append((sp["bbox"][1], t.strip()))
                    else:
                        rows[round(sp["bbox"][1] / 3)].append((sp["bbox"][0], t))
        for y in sorted(rows):
            sp = sorted(rows[y])
            body.append((pi, y * 3, sp[0][0], " ".join(" ".join(t for _, t in sp).split())))
        grp = []
        for y, t in sorted(marg):
            if grp and y - grp[-1][0] < 15:
                grp[-1] = (y, grp[-1][1] + " " + t, grp[-1][2])
            else:
                grp.append((y, t, y))
        notes += [(pi, y0, t) for _, t, y0 in grp]
    at = next(k for k, b in enumerate(body) if re.match(o["body_start"], b[3]))
    out, cur, nxt = [], None, 1
    for pi, y, x, t in body[at:]:
        if o.get("stop") and re.match(o["stop"], t):
            break
        m = re.match(r"^\[?(\d{1,3})(?:-?([A-Z]))?\s?\.\s*(?=\(|\S|$)", t)
        if m and int(m.group(1)) in (nxt, nxt - 1) and (int(m.group(1)) == nxt or m.group(2)) and x < 125:
            num = m.group(1) + (m.group(2) or "")
            head = next((n for npi, ny, n in notes if npi == pi and abs(ny - y) < 6), "")
            cur = {"num": num, "head": " ".join(head.split()).rstrip(".").rstrip(" -"), "text": []}
            out.append(cur)
            nxt = int(m.group(1)) + 1
            t = t[m.end():].strip()
            if not t:
                continue
        if not cur or re.fullmatch(r"_+", t) or re.fullmatch(r"CHAPTER[- ]?[IVXL]+|[A-Z][A-Za-z ,’'-]{2,60}", t) and t.istitle() and not t.endswith("."):
            continue
        tt = cur["text"]
        if tt and not re.match(r"^(\(\w{1,5}\)|\[\(|Provided|Explanation)", t) and not tt[-1].endswith((".", ":", ";", "]", "—", "–", ":-")):
            tt[-1] += " " + t
        else:
            tt.append(t)
    for a in out:
        a["text"] = a["text"] or ["[No text.]"]
    return out


# --- Inde (Kerala) : PDF sans table des matières ni corps dominant ; titres de section en gras dans le texte ---
def bold_head_pdf(S):
    import pymupdf  # lecture locale du PDF officiel
    o = S.get("opts", {})
    minsz = o.get("min_size", 11)
    d = pymupdf.open(CACHE / f"{S['key']}.pdf")
    rows = []  # (texte, gras en tête)
    for p in d:
        sp = []
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                if abs(l["dir"][1]) > 0.1:
                    continue  # filigrane
                ym = (l["bbox"][1] + l["bbox"][3]) / 2
                sp += [(ym, s_["bbox"][0], s_["text"], bool(s_["flags"] & 16)) for s_ in l["spans"] if s_["text"].strip() and s_["size"] >= minsz]
        sp.sort()
        grp = []
        for it in sp:
            if grp and it[0] - grp[-1][-1][0] < 5:
                grp[-1].append(it)
            else:
                grp.append([it])
        for g in grp:
            g.sort(key=lambda z: z[1])
            rows.append((" ".join(" ".join(z[2] for z in g).split()), g[0][3] or (g[0][2].strip() == "[" and len(g) > 1 and g[1][3])))
    at = [k for k, (x, _) in enumerate(rows) if re.match(o["body_start"], x)][o.get("body_nth", 0)]
    out, cur, last = [], None, 0
    for k0, (x, bold) in enumerate(rows[at:], at):
        if o.get("stop") and re.match(o["stop"], x):
            break
        m = re.match(r"^\[?\s?(\d{1,3})(?:\s?\.?\s?([A-Z]{1,2})\s?\.|\.([A-Z])(?= [A-Z])|\s?\.)\s*(?!\d)", x) if bold else None
        if m and last <= int(m.group(1)) <= last + o.get("window", 4):
            last = int(m.group(1))
            rest = x[m.end():]
            used = 0
            for y_, b_ in rows[k0 + 1:k0 + 5]:
                if re.search(r"(?:\.\s?[-–—]|\s[-–—]\s|:-)", rest) or not b_:
                    break
                rest = rest + ("" if rest.endswith("-") else " ") + y_
                used += 1
            h = re.match(r"^(.{2,220}?)(?:\s?\.\s?[-–—]|\s[-–—]\s|\s?:-)\s*", rest)
            cur = {"num": m.group(1) + (m.group(2) or m.group(3) or ""), "head": (h.group(1).strip(" .[]") if h else rest.strip(" .-[]")), "text": [], "skip": used}
            out.append(cur)
            x = rest[h.end():] if h else ""
            if x.strip():
                cur["text"].append(x.strip())
            continue
        if cur and cur.get("skip"):
            cur["skip"] -= 1
            continue
        if not cur or re.fullmatch(r"CHAPTER [IVXL]+[A-Z]?|[A-Z][A-Za-z ,’'-]{2,60}", x) and bold:
            continue
        t = cur["text"]
        if t and t[-1].endswith("-") and x[:1].islower():
            t[-1] += x
        elif t and not re.match(r"^\[?\s?(\(\w{1,5}\)|Provided|Explanation)", x) and not t[-1].endswith((".", ":", ";", "]", "—", "–", ":-")):
            t[-1] += " " + x
        else:
            t.append(x)
    for a in out:
        a.pop("skip", None)
        a["text"] = a["text"] or ["[No text.]"]
    return out


# --- Inde : PDF consolidés d'India Code (notes marginales et notes de bas de page en plus petit corps) ---
def fontsize_lines(pdf, toc=False):
    """Lignes du corps du texte : seuls les fragments au corps dominant sont gardés (sans notes marginales,
    notes de bas de page, appels de note en exposant, en-têtes ni filigrane)."""
    import pymupdf  # lecture locale du PDF officiel
    d = pymupdf.open(pdf)
    sz = collections.Counter()
    for p in d:
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    if s["text"].strip():
                        sz[round(s["size"])] += len(s["text"])
    body = sz.most_common(1)[0][0]
    out = []
    for p in d:
        rows = collections.defaultdict(list)
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                if abs(l["dir"][1]) > 0.1:
                    continue
                for s in l["spans"]:
                    if s["text"].strip() and (body - 1 if not toc else 8) <= round(s["size"]) <= body + 2:
                        rows[round(s["bbox"][3] / 3)].append((s["bbox"][0], s["text"]))
        out += [" ".join(" ".join(t for _, t in sorted(rows[y])).split()) for y in sorted(rows)]
    return out


def fontsize_pdf(S):
    o = S.get("opts", {})
    lines = fontsize_lines(CACHE / f"{S['key']}.pdf")
    at = [k for k, x in enumerate(lines) if re.match(o["body_start"], x)][o.get("body_nth", 1)] - o.get("body_back", 0)
    alll = fontsize_lines(CACHE / f"{S['key']}.pdf", toc=True)  # table des matières : parfois en plus petit corps
    at2 = [k for k, x in enumerate(alll) if re.match(o["body_start"], x)][o.get("body_nth", 1)]
    toc = []
    for x in alll[:at2]:
        m = re.match(r"^(\d{1,3})(?:[-.]?([A-Z]{1,2}))?\.\s?(?:([A-Z]{1,2})\s+(?=[A-Z]))?\s*(\S.*?)(?:\s+\d{1,4})?\s*$", x)
        if m:
            n = m.group(1) + (m.group(2) or m.group(3) or "")
            if not toc or n != toc[-1][0]:
                toc.append([n, m.group(4).rstrip(".")])
        elif toc and x[:1].islower() and not toc[-1][1].endswith("."):
            toc[-1][1] += " " + x.rstrip(".")
    out, cur, ti = [], None, 0
    for x in lines[at + 1:]:
        x = re.sub(r"^\*+\s*(?=\[?\d)", "", x)  # astérisques d'amendement devant le numéro
        m = re.match(r"^\[?(\d{1,3})(?:[-.]?\s?([A-Z]{1,2}))?\.\s*(?=\S)", x)
        n = m and m.group(1) + (m.group(2) or "")
        hit = next((j for j in range(ti, min(ti + o.get("window", 5), len(toc))) if toc[j][0] == n), None) if m else None
        if m and hit is None and x.startswith("[") and ti < len(toc) and re.fullmatch(re.escape(n) + r"[A-Z]{1,2}", toc[ti][0]):
            hit = ti  # section insérée : la lettre est en exposant dans le PDF
        if hit is not None:
            ti = hit + 1
            cur = {"num": toc[hit][0], "head": toc[hit][1], "text": []}
            out.append(cur)
            x = ("[" if x.startswith("[") else "") + x[m.end():]
        if not cur:
            continue
        st = x.strip()
        if not st or re.fullmatch(o.get("skip", r"\d{1,4}|\[Act No\..*\]|\d+\s*\[Act No\..*|\[Act No\..*\]\s*\d+"), st):
            continue
        t = cur["text"]
        if t and (st[0].islower() or not t[-1].endswith((".", ":", ";", "]", "—", "–", ":-"))) and not re.match(r"^(\(\w{1,5}\)|\[\(|Provided|Explanation)", st):
            t[-1] += " " + st
        else:
            t.append(st)
    for a in out:
        if a["text"]:  # titre de section en tête du texte (« 2. Definitions :- … »)
            h = re.escape(a["head"].split()[0]) if a["head"] else ""
            a["text"][0] = re.sub(r"^\[?" + h + r"[^:—.]{0,120}?(?:\s?[:.]\s?[-–—]|—|:-|\.-)\s*", lambda mm: "[" if mm.group(0).startswith("[") else "", a["text"][0], count=1) if h else a["text"][0]
        a["text"] = [t for t in a["text"] if t.strip()] or ["[No text.]"]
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


def sec_title(a, short=None):
    n = a["num"]
    if not n[0].isdigit():
        n = n.replace("Sch ", "Schedule ").replace(" cl ", ", clause ")
        return f"{short} {n}. {a['head']}" if short else f"{n}. {a['head']}"
    return f"{short} {n}. {a['head']}" if short else f"Section {n}. {a['head']}"


def build_leaf(L):
    leaf = ROOT / L["path"]
    if "parts" in L:  # loi en plusieurs textes (Australie : loi nationale + loi locale d'application)
        parts = [(P, globals()[P["parser"]](P) if P.get("parser") else None) for P in L["parts"]]
        arts = next(a for P, a in parts if P.get("main"))
        prefix = "s. "
        body = [header(L), "> Section-by-section archive prepared by Mutua from the official texts linked below, for navigation. The official text prevails.", ""]
        for P, pa in parts:
            body += [f"## {P['title']}", "", f"- **Citation:** {P['citation']}", f"- **Official source:** <{P['source_url']}>"]
            body += [f"- **Text source:** <{P['fetch']}>"] if P.get("fetch") else []
            body.append("")
            if P.get("note"):
                body += [f"> {P['note']}", ""]
            if pa is None:
                body += [f"> **Not archived.** {P['missing']}", ""]
                continue
            for a in pa:
                body += [f"### {sec_title(a, None if P.get('main') else P.get('short'))}", "", "```text"] + a["text"] + ["```", ""]
        n_arch = sum(len(pa) for _, pa in parts if pa)
    else:
        arts = globals()[L["parser"]](L)
        prefix = "s. " if L["parser"] in ("legislation_gov_uk", "hklm_zip") else "Art. "
        body = [header(L), "> Article-by-article archive prepared by Mutua from the official text linked below, for navigation. The official text prevails.", "",
                f"Text source: <{L['fetch']}>.", ""]
        for a in arts:
            body += [f"### {a['title']}", "", "```text"] + a["text"] + ["```", ""]
        n_arch = len(arts)
    rows = concord([a for a in arts if a["num"][0].isdigit()], prefix)
    ref = dict(rows)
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
    board_roles.apply(fo, L["path"])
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
    print(L["id"], n_arch, "provisions,", len(rows), "intents")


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


# Fiches parentes « aiguillage » (pays sans loi coopérative fédérale : Australie).
PARENTS = json.loads((DATA / "parents.json").read_text()) if (DATA / "parents.json").exists() else []


def build_parents():
    by_id = {L["id"]: L for L in LAWS}
    for P in PARENTS:
        leaf = ROOT / P["path"]
        kids = [by_id[k] for k in P["children"]]
        hd = "\n".join([f"# {P['name_en']} — {P['law']}", "", f"- **Citation:** {P['citation']}", f"- **Official source:** <{P['source_url']}>", ""])
        rows = [f"| {k['name_en']} | [{k['law']}]({k['source_url']}) | `{k['id']}` |" for k in kids]
        write(leaf / "CONCORDANCE.md", "\n".join([hd, P["note"], "", "## Where is the co-operative registered?", "",
              "| State / Territory | Law | Mutua sheet |", "|---|---|---|"] + rows))
        write(leaf / "README.md", "\n".join([hd.rstrip(), f"- **Path:** `{P['path']}`", "", P["note"], "",
              "This sheet only routes to the State and Territory sheets: the Studio asks where the co-operative will be registered.", "",
              "## Sheets", ""] + [f"- [`{k['path']}`](../{k['path'].split('/', 1)[1]}/README.md) — {k['name_en']}: {k['law']}" for k in kids]))
        fo = json.loads((ROOT / kids[0]["path"] / "form_options.json").read_text())
        fo.pop("legal_minimums", None)
        fo["jurisdiction"] = P["path"]
        write(leaf / "form_options.json", json.dumps(fo, ensure_ascii=False, indent=2))
        lj = {"schema_version": "1.0", "jurisdiction": P["id"], "official": ["en"], "default": "en", "choice": "fixed", "basis": "statute",
              "source": {"title": P["law"], "url": P["source_url"]}, "default_reason": "Lois adoptées et publiées en anglais."}
        write(leaf / "languages.json", json.dumps(lj, ensure_ascii=False, indent=2))
        bp = {"schema_version": "1.0", "jurisdiction": P["path"], "name": P["name_en"], "name_en": P["name_en"], "name_fr": P["name_fr"],
              "status": "scaffold", "primary_language": "en", "country": P["country"], "country_name": P["name_en"], "country_name_en": P["name_en"],
              "tier": "national_router", "legal_system": "common_law", "cooperative_type": "co-operative",
              "maintained_by": "Unassigned — official source verified 2026-10-29", "latest_release": None,
              "monitored_laws": [{"id": "cooperative_law", "name": P["law"], "citation": P["citation"], "source_url": P["source_url"],
                                  "bot_config": None, "governance_doc": "CONCORDANCE.md", "monitored": False}],
              "notes": P["note"], "routes_to": P["children"],
              "governance_documents": [{"file": "CONCORDANCE.md", "title": f"Routing — {P['name_en']}", "language": "en", "bot_counterpart": None}]}
        write(leaf / "REF" / "BLUEPRINT.json", json.dumps(bp, ensure_ascii=False, indent=2))
        print(P["id"], "→", len(kids), "sheets")


def census_md():
    C = json.loads((DATA / "census.json").read_text())
    # Une « fiche » = feuille dont la loi est archivée (ARCHIVE_LOI.md). Une ébauche (BLUEPRINT seul) n'est pas une fiche.
    leaf_id = lambda p: p.parent.relative_to(ROOT).as_posix().lower().replace("/", "-")
    scaf = {leaf_id(p.parent) for p in ROOT.glob("*/*/REF/BLUEPRINT.json")} | {leaf_id(p.parent) for p in ROOT.glob("*/REF/BLUEPRINT.json")}
    have = {leaf_id(p) for p in ROOT.glob("*/*/ARCHIVE_LOI.md")} | {leaf_id(p) for p in ROOT.glob("*/ARCHIVE_LOI.md")}
    scaf -= have
    lab = {"national": "National", "subnational": "Infranational", "mixed": "Mixte", "unexamined": "Non examiné"}
    rows, n = [], {"subnational": 0, "mixed": 0, "national": 0, "unexamined": 0}
    miss, added = 0, 0
    for c in C["countries"]:
        n[c["model"]] += 1
        units = c.get("units", [])
        cells = []
        for u in units:
            st = "fiche" if u.get("leaf") in have else {"source_missing": "source manquante", "national_rules": "sans fiche (règles de constitution nationales)"}.get(
                u.get("status"), "ébauche sans loi archivée" if u.get("leaf") in scaf else "à intégrer")
            if st == "source manquante":
                miss += 1
            cells.append(f"{u['name']} — {u['law']}" + (f" ([source]({u['url']}))" if u.get("url") else "") + f" · **{st}**" + (f" `{u['leaf']}`" if u.get("leaf") in have | scaf else ""))
        src = f"[{c['source'][0]}]({c['source'][1]})" if c.get("source") else "—"
        rows.append(f"| {c['country']} | {lab[c['model']]} | {c['national']} | {'<br>'.join(cells) or '—'} | {src} | {c.get('note', '')} |")
    head = ["# Sous-juridictions coopératives — recensement", "",
            "Pour chaque pays : la loi coopérative est-elle nationale, infranationale (États, provinces, régions) ou mixte ?",
            "Sources : textes officiels (lien par ligne) et littérature comparée (ICA Legal Framework Analyses, Cooperatives Europe, OIT, SGECOL).",
            "Aucune donnée inventée : une unité sans texte officiel accessible en ligne est marquée **source manquante**.", "",
            f"- Pays examinés : {len(C['countries']) - n['unexamined']} — loi infranationale : {n['subnational']}, mixte : {n['mixed']}, nationale : {n['national']}.",
            f"- Unités infranationales recensées : {sum(len(c.get('units', [])) for c in C['countries'])} ; avec fiche Mutua : "
            f"{sum(1 for c in C['countries'] for u in c.get('units', []) if u.get('leaf') in have)} (loi archivée) ; ébauches sans loi archivée : "
            f"{sum(1 for c in C['countries'] for u in c.get('units', []) if u.get('leaf') in scaf and u.get('leaf') not in have and u.get('status') not in ('source_missing', 'national_rules'))} ; source manquante : {miss}.", "",
            "Généré par `python3 scripts/build_subnational.py --census` depuis `scripts/subnational/census.json`.", "",
            "| Pays | Modèle | Loi nationale | Unités infranationales (loi · état) | Source | Note |", "|---|---|---|---|---|---|"]
    write(ROOT / "docs" / "SUBNATIONAL.md", "\n".join(head + rows))


if __name__ == "__main__":
    if "--census" not in sys.argv:
        if "--fetch" in sys.argv:
            fetch()
        for L in LAWS:
            build_leaf(L)
        build_parents()
        build_scopes()
    census_md()
