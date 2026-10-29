#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Lecteurs multilingues des lois coopératives nationales (fr, de, pt, it, nl, da).

Usage : python3 scripts/law_readers.py [be lu at it nl dk pt br ...]
Chaque lecteur relit le texte consolidé sur le site officiel et réécrit <feuille>/ARCHIVE_LOI.md
article par article, avec un lien officiel par article (format de scripts/archive_laws.py).
Le titre, la citation et la source officielle de l'archive existante sont conservés : les documents
du Studio et l'audit PDF citent ce titre et ces numéros d'articles.

Aucun contournement : un site qui refuse (403, captcha) ou ne répond pas fait échouer le lecteur,
l'archive existante reste en place et la routine du lundi réessaie.
France : Légifrance refuse les robots (403) ; l'archive FR reste celle tirée des exports open data LEGI de la DILA.
"""
import html, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
from archive_laws import ROOT, get, write  # noqa: E402


def kept_header(leaf, version, title=None, citation=None, source=None):
    """Titre, citation, source et registre de l'archive en place (ou valeurs données pour une nouvelle)."""
    p = ROOT / leaf / 'ARCHIVE_LOI.md'
    md = p.read_text(encoding='utf-8') if p.exists() else ''
    pick = lambda rx, d: (re.search(rx, md, re.M) or [None, d])[1]
    t = pick(r'^# (.+)$', title)
    c = pick(r'^- \*\*Citation:\*\* (.+)$', citation)
    s = pick(r'^- \*\*Official source:\*\* <(.+)>$', source)
    reg = pick(r'^- \*\*Registry:\*\* (.+)$', None)
    return (t, c, s, version), (f'Registry: {reg}' if reg else None)


def flat(s):
    """HTML → texte : un paragraphe par ligne."""
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)
    s = re.sub(r'(?i)<br\s*/?>|</(p|div|li|tr|h[1-6])>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u200b', '')
    s = re.sub(r'[ \t\u00a0]+', ' ', s)
    return re.sub(r' *\n[ \n]*', '\n', s).strip()


# ---------- da : Danemark, Retsinformation (XML LexDania) ----------
def dk():
    eli = 'https://www.retsinformation.dk/eli/lta/2026/639'
    root = ET.fromstring(get(eli + '/xml'))
    arts = []
    for p in root.iter('Paragraf'):
        n = (p.findtext('Explicatus') or '').strip()
        m = re.match(r'§ (\d+(?: [a-z])?)\.$', n)
        if not m:
            continue
        lines = []
        for st in p.findall('Stk'):
            lab = (st.findtext('Explicatus') or '').strip()

            def walk(e, pre):
                for c in e:
                    if c.tag == 'Indentatio':
                        walk(c, [(c.findtext('Explicatus') or '').strip()])
                    elif c.tag == 'Linea':
                        t = ' '.join(''.join(x.itertext()).strip() for x in c.iter('Char')).strip()
                        if t:
                            lines.append((pre[0] + ' ' + t).strip() if pre[0] else t); pre[0] = ''
                    elif c.tag != 'Explicatus':
                        walk(c, pre)

            def walk_start(e, lab):
                box = [lab]
                for c in e:
                    if c.tag == 'Indentatio':
                        walk(c, [(c.findtext('Explicatus') or '').strip()])
                    elif c.tag != 'Explicatus':
                        walk(c, box)
            walk_start(st, lab)
        arts.append((f'§ {m.group(1)}', '', f"{eli}#{p.get('id')}", '\n'.join(lines)))
    header, note = kept_header('DK', 'Retsinformation, XML officiel (LexDania) de LBK nr 639 af 02/07/2026')
    write('DK', header, arts, note)


# ---------- nl : Pays-Bas, wetten.overheid.nl (dépôt BWB officiel) ----------
def nl():
    bwb = 'BWBR0003045'
    man = get(f'https://repository.officiele-overheidspublicaties.nl/bwb/{bwb}/manifest.xml').decode()
    exps = sorted(re.findall(r'<expression label="(\d{4}-\d\d-\d\d)_(\d+)"', man))
    from datetime import date
    d, v = [e for e in exps if e[0] <= date.today().isoformat()][-1]
    root = ET.fromstring(get(f'https://repository.officiele-overheidspublicaties.nl/bwb/{bwb}/{d}_{v}/xml/{bwb}_{d}_{v}.xml'))

    def lines(e, pre=''):
        out = []
        for c in e:
            if c.tag == 'al':
                t = re.sub(r'\s+', ' ', ''.join(c.itertext())).strip()
                if t:
                    out.append((pre + ' ' + t).strip()); pre = ''
            elif c.tag in ('lid', 'li'):
                nr = (c.findtext('lidnr') or c.findtext('li.nr') or '').strip()
                out += lines(c, nr)
            elif c.tag in ('lijst',):
                out += lines(c)
        return out

    arts = []
    for a in root.iter('artikel'):
        path = a.get('bwb-ng-variabel-deel') or ''
        m = re.match(r'/Boek2/Titeldeel(\d+)/(?:[^/]+/)*Artikel(\w+)$', path)
        if not m or not (m.group(1) == '3' or m.group(2) == '23b'):
            continue
        t, n = m.groups()
        if (a.get('inwerking') or '') > d:
            continue
        arts = [x for x in arts if x[0] != f'Artikel {n}']
        arts.append((f'Artikel {n}', '', f'https://wetten.overheid.nl/jci1.3:c:{bwb}&boek=2&titeldeel={t}&artikel={n}&z={d}&g={d}',
                     '\n'.join(lines(a))))
    arts.sort(key=lambda x: (x[0] != 'Artikel 23b', ))
    header, note = kept_header('NL', f'wetten.overheid.nl, dépôt BWB officiel, version en vigueur au {d}')
    write('NL', header, arts, note)


# ---------- fr : Belgique, Justel (Moniteur belge), CSA livres 6 et 8 ----------
def be():
    url = 'https://www.ejustice.just.fgov.be/eli/loi/2019/03/23/2019A40586/justel'
    s = get(url).decode('latin-1')
    marks = list(re.finditer(r"<A NAME='Art\.(\d+:\d+(?:/\d+)?)'", s))
    arts = []
    for i, m in enumerate(marks):
        n = m.group(1)
        if not re.match(r'(6|8):', n):
            continue
        end = marks[i + 1].start() if i + 1 < len(marks) else len(s)
        chunk = s[m.start():end]
        chunk = re.split(r"<A NAME='LNK\d+'", chunk)[0]
        body = re.sub(r'\n+', ' ', flat(chunk)).strip()
        arts.append((f'Art. {n}', '', f'{url}#Art.{n}', body))
    ver = (re.search(r'mise à jour au (\d\d-\d\d-\d{4})', s) or [None, ''])[1]
    header, note = kept_header('BE', f'Justel (SPF Justice), texte consolidé{" mis à jour au " + ver if ver else ""}, livres 6 et 8')
    write('BE', header, arts, note)


# ---------- fr : Luxembourg, Legilux (texte coordonné), titre VIII ----------
def lu(cons='20240622'):
    eli = f'https://legilux.public.lu/eli/etat/leg/loi/1915/08/10/n1/consolide/{cons}'
    s = get(f'https://data.legilux.public.lu/eli/etat/leg/loi/1915/08/10/n1/consolide/{cons}/fr/html', headers={'Accept': 'text/html'}).decode('utf-8')
    a, b = s.find('id="titre_viii"'), s.find('id="titre_ix"')
    s = s[a:b if b > a else len(s)]
    marks = list(re.finditer(r'<div id="art_([\d-]+)"', s))
    arts = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(s)
        body = flat(s[m.start():end])
        arts.append((f'Art. {m.group(1)}', '', f'{eli}#art_{m.group(1)}', body))
    header, note = kept_header('LU', f'Legilux, version consolidée applicable au {cons[6:]}/{cons[4:6]}/{cons[:4]}')
    write('LU', header, arts, note)


# ---------- de : Autriche, RIS (API OGD du Bundeskanzleramt) ----------
def at():
    from datetime import date
    api = ('https://data.bka.gv.at/ris/api/v2.6/Bundesrecht?Applikation=BrKons&Gesetzesnummer=10001680'
           f'&Fassung.FassungVom={date.today().isoformat()}&DokumenteProSeite=OneHundred')
    docs = json.loads(get(api))['OgdSearchResult']['OgdDocumentResults']['OgdDocumentReference']
    arts = []
    for d in docs:
        md = d['Data']['Metadaten']
        lab = md['Bundesrecht']['BrKons']['ArtikelParagraphAnlage'].strip()
        if lab == '§ 0':
            continue
        urls = d['Data']['Dokumentliste']['ContentReference']['Urls']['ContentUrl']
        h = next(u['Url'] for u in urls if u['DataType'] == 'Html')
        t = flat(get(h).decode('utf-8'))
        t = t[t.find(lab):] if lab in t else t
        t = re.split(r'\n(?:In Kraft seit|Zuletzt aktualisiert am|Gesetzesnummer)\b', t)[0]
        arts.append((lab, '', md['Bundesrecht']['Eli'], t.strip()))
    header, note = kept_header('AT', f'RIS (Rechtsinformationssystem des Bundes), API OGD, Fassung vom {date.today().isoformat()}')
    write('AT', header, arts, note)


# ---------- it : Italie, Normattiva, Codice civile artt. 2511–2548 ----------
def it():
    import http.cookiejar, urllib.request
    base = 'https://www.normattiva.it'
    urn = 'urn:nir:stato:regio.decreto:1942-03-16;262'
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    op.addheaders = [('User-Agent', 'Mutua law archiver (+https://tison.pro)')]
    s = op.open(f'{base}/uri-res/N2Ls?{urn}', timeout=180).read().decode('utf-8', 'replace')
    links = []
    for u, n in re.findall(r"showArticle\('(/atto/caricaArticolo\?[^']*art\.idArticolo=(\d+)&[^']*)'", s):
        if 2511 <= int(n) <= 2548 and 'imUpdate' not in u and u not in links:
            links.append(html.unescape(u))
    arts, seen = [], set()
    for u in links:
        t = flat(op.open(base + u, timeout=120).read().decode('utf-8', 'replace'))
        m = re.search(r'\nArt\. (\d+(?:-[a-z]+)?)\.\s*\n?\s*\(([^)]*)\)\.?\s*', t)
        if not m or m.group(1) in seen:
            continue
        seen.add(m.group(1))
        body = re.split(r'\narticolo (?:precedente|successivo)', t[m.end():])[0].strip()
        n = m.group(1)
        arts.append((f'Art. {n}', m.group(2).strip(), f"{base}/uri-res/N2Ls?{urn}~art{n.replace('-', '')}", body))
    header, note = kept_header('IT', 'Normattiva, testo vigente (un articolo per pagina ufficiale)')
    write('IT', header, arts, note)


# ---------- pt : Portugal, Diário da República (versão consolidada) ----------
def rendered(url, wait=25000):
    """Texte d'une page officielle rendue par JavaScript (Playwright du Studio : MUTUA_STUDIO_ROOT)."""
    studio = Path(os.environ.get('MUTUA_STUDIO_ROOT', ROOT.parent / 'mutua-studio'))
    js = ("import { chromium } from 'playwright';const b=await chromium.launch();const p=await b.newPage({userAgent:"
          "'Mutua law archiver (+https://tison.pro)'});await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000});"
          f"await p.waitForTimeout({wait});process.stdout.write(await p.evaluate(()=>document.body.innerText));await b.close();")
    with tempfile.NamedTemporaryFile('w', suffix='.mjs', dir=studio, delete=False) as f:
        f.write(js)
    try:
        return subprocess.run(['node', f.name, url], capture_output=True, text=True, check=True, timeout=300).stdout
    finally:
        os.unlink(f.name)


def pt():
    url = 'https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2015-70147380'
    t = rendered(url)
    a = t.find('\nArtigo 1.º\n')
    t = t[a:]
    t = re.split(r'\n(?:Partilhar|Serviços e Recursos)\n', t)[0]
    t = re.sub(r'(?m)^(Alterado|Aditado|Retificado) pelo/a .*\n?', '', t)
    marks = list(re.finditer(r'(?m)^Artigo (\d+)\.º(?:-([A-Z]))?\n(.+)\n', t))
    arts, last = [], 0
    for i, m in enumerate(marks):
        n = int(m.group(1))
        if n < last:
            continue
        last = n
        end = marks[i + 1].start() if i + 1 < len(marks) else len(t)
        num = f"{n}.º" + (f"-{m.group(2)}" if m.group(2) else '')
        arts.append((f'Art. {num}', m.group(3).strip(), url, t[m.end():end].strip()))
    header, note = kept_header('PT', 'Diário da República (INCM), versão consolidada à data da consulta',
                               'Portugal — Código Cooperativo', 'Lei n.º 119/2015, de 31 de agosto, na redação atual', url)
    write('PT', header, arts, note)


# ---------- pt : Brésil, Câmara dos Deputados (Legislação Informatizada, norma atualizada) ----------
def br():
    url = 'https://www2.camara.leg.br/legin/fed/lei/1970-1979/lei-5764-16-dezembro-1971-357788-normaatualizada-pl.html'
    t = flat(get(url).decode('utf-8', 'replace'))
    t = t[t.find('Art. 1º'):]
    marks = list(re.finditer(r'(?m)^Art\. (\d+)(?:º|°|\.)?(?:-([A-Z]))?\.?\s', t))
    arts, last = [], 0
    for i, m in enumerate(marks):
        n = int(m.group(1))
        if not (last <= n <= last + 4):
            continue
        last = n
        end = marks[i + 1].start() if i + 1 < len(marks) else len(t)
        body = t[m.start():end].strip()
        body = re.split(r'\n(?:Brasília, \d+ de dezembro de 1971)', body)[0]
        arts.append((f"Art. {n}" + (f"-{m.group(2)}" if m.group(2) else ''), '', url, body))
    header, note = kept_header('BR', 'Câmara dos Deputados, Legislação Informatizada (norma atualizada)',
                               'Brazil — Lei nº 5.764/1971 (Política Nacional de Cooperativismo) e alterações',
                               'Lei nº 5.764/1971, DOU 16/12/1971', url)
    write('BR', header, arts, note)


READERS = {'dk': dk, 'nl': nl, 'be': be, 'lu': lu, 'at': at, 'it': it, 'pt': pt, 'br': br}

if __name__ == '__main__':
    bad = []
    for k in sys.argv[1:] or READERS:
        try:
            READERS[k]()
        except Exception as e:  # site injoignable : l'archive en place reste, réessai le lundi
            bad.append(k); print(f'✗ {k} : {type(e).__name__}: {e}')
    sys.exit(1 if bad else 0)
