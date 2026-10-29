#!/usr/bin/env python3
"""Archives article par article des lois coopératives depuis les sources officielles.

Usage : python3 scripts/archive_laws.py de [ch jp ...]
Chaque article de <feuille>/ARCHIVE_LOI.md cite sa source officielle (lien par article).
Le texte officiel prévaut ; l'archive sert à la navigation et à l'audit des PDF.
"""
import io, json, os, re, sys, zipfile, urllib.request, html
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
UA = {'User-Agent': 'Mutua law archiver (+https://tison.pro)'}


def get(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def text_of(el):
    """Texte d'un nœud XML, paragraphes séparés par des retours."""
    out = []
    def walk(e):
        tag = e.tag.split('}')[-1] if isinstance(e.tag, str) else ''
        if tag in ('BR',):
            out.append('\n')
        if e.text:
            out.append(e.text)
        for c in e:
            walk(c)
            if (c.tag.split('}')[-1] if isinstance(c.tag, str) else '') in ('P', 'DD', 'LA', 'Title', 'p', 'Sentence', 'ParagraphSentence', 'ItemSentence'):
                out.append('\n')
            if (c.tag.split('}')[-1] if isinstance(c.tag, str) else '') == 'DT':
                out.append(' ')
            if c.tail:
                out.append(c.tail)
    walk(el)
    s = ''.join(out)
    s = re.sub(r'[ \t\u00a0]+', ' ', s)
    s = re.sub(r' *\n *', '\n', s)
    return re.sub(r'\n{2,}', '\n', s).strip()


def write(leaf, header, arts, note):
    """header: (titre « Pays — Loi », citation, source, version) ; arts: [(numéro, titre, url, texte)]."""
    title, citation, source, version = header
    lines = [f'# {title}', '', f'- **Citation:** {citation}', f'- **Official source:** <{source}>',
             f'- **Archived version:** {version} (retrieved {date.today().isoformat()})', '',
             '> Article-by-article archive prepared by Mutua from the official text linked above, for navigation. '
             'Each article links to its official page. The official text prevails.', '']
    if note:
        lines += [note, '']
    for num, head, url, body in arts:
        lines += [f'### {num}' + (f' — {head}' if head else ''), '', f'Source: <{url}>', '', '```text', body.replace('```', "'''"), '```', '']
    p = ROOT / leaf / 'ARCHIVE_LOI.md'
    p.write_text('\n'.join(lines), encoding='utf-8')
    print(f'{p.relative_to(ROOT)} : {len(arts)} articles')


# ---------- Allemagne : gesetze-im-internet.de (XML officiel du BMJ) ----------
def de():
    z = zipfile.ZipFile(io.BytesIO(get('https://www.gesetze-im-internet.de/geng/xml.zip')))
    root = ET.fromstring(z.read(z.namelist()[0]))
    meta0 = root.find('norm/metadaten')
    stand = '; '.join((s.findtext('standkommentar') or '').strip(' ;') for s in meta0.findall('standangabe'))
    arts = []
    for n in root.findall('norm'):
        enbez = (n.findtext('metadaten/enbez') or '').strip()
        m = re.match(r'^§\s*(\d+[a-z]?)$', enbez)
        if not m:
            continue
        num = m.group(1)
        content = n.find('textdaten/text/Content')
        body = text_of(content) if content is not None else ''
        if not body:
            continue
        head = (n.findtext('metadaten/titel') or '').strip()
        arts.append((f'§ {num}', head, f'https://www.gesetze-im-internet.de/geng/__{num}.html', body))
    write('DE', ('Germany — Genossenschaftsgesetz (GenG)',
                 'Gesetz betreffend die Erwerbs- und Wirtschaftsgenossenschaften (GenG), RGBl 1889, 55; Neufassung BGBl. I 2006, 2230',
                 'https://www.gesetze-im-internet.de/geng/', 'Bundesministerium der Justiz, gesetze-im-internet.de XML — ' + stand), arts, '')


# ---------- Suisse : Fedlex (Akoma Ntoso officiel), CO art. 828–926 ----------
def ch():
    import urllib.parse
    q = """PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT ?url ?d WHERE { ?c jolux:isMemberOf <https://fedlex.data.admin.ch/eli/cc/27/317_321_377> ; jolux:dateApplicability ?d .
 ?c jolux:isRealizedBy ?e . ?e jolux:language <http://publications.europa.eu/resource/authority/language/FRA> .
 ?e jolux:isEmbodiedBy ?m . ?m jolux:userFormat <https://fedlex.data.admin.ch/vocabulary/user-format/xml> ; jolux:isExemplifiedBy ?url .
 FILTER(?d <= "%s"^^<http://www.w3.org/2001/XMLSchema#date>) } ORDER BY DESC(?d) LIMIT 1""" % date.today().isoformat()
    res = json.loads(get('https://fedlex.data.admin.ch/sparqlendpoint', urllib.parse.urlencode({'query': q}).encode(),
                         {'Accept': 'application/sparql-results+json'}))
    b = res['results']['bindings'][0]
    url, d = b['url']['value'], b['d']['value']
    root = ET.fromstring(get(url))
    ns = '{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}'
    for note in root.iter(ns + 'authorialNote'):
        note.clear()
    parent = {c: p for p in root.iter() for c in p}
    arts = []
    for a in root.iter(ns + 'article'):
        eid = a.get('eId', '')
        m = re.match(r'^art_(\d+)(?:_([a-z]+))?$', eid)
        if not m or not (828 <= int(m.group(1)) <= 926):
            continue
        num = m.group(1) + (m.group(2) or '')
        paras = []
        for para in a.findall(ns + 'paragraph'):
            n = (para.findtext(ns + 'num') or '').strip()
            for it in para.iter(ns + 'item'):
                it.text = '\u2029' + (it.text or '')
                inum = it.find(ns + 'num')
                if inum is not None:
                    inum.tail = ' ' + (inum.tail or '')
            body = ''.join(para.itertext()) if para.find(ns + 'content') is not None else ''
            if n:
                body = body.replace(n, '', 1)
            body = '\n'.join(re.sub(r'\s+', ' ', x).strip() for x in body.split('\u2029') if x.strip())
            paras.append((n + ' ' if n else '') + body)
        if not any(paras):
            continue
        lv = parent.get(a); head = ''
        while lv is not None and not head:
            head = (lv.findtext(ns + 'heading') or '').strip() if lv.tag == ns + 'level' else ''
            lv = parent.get(lv)
        arts.append((f'Art. {num}', head, f'https://www.fedlex.admin.ch/eli/cc/27/317_321_377/fr#art_{num}', '\n'.join(p for p in paras if p)))
    write('CH', ('Switzerland — Code des obligations — société coopérative, art. 828 ss',
                 'Code des obligations (CO), RS 220, titre vingt-neuvième : De la société coopérative (art. 828–926)',
                 'https://www.fedlex.admin.ch/eli/cc/27/317_321_377/fr', f'Fedlex, version en vigueur au {d} (XML officiel)'), arts, '')


# ---------- Japon : e-Gov 法令API v2 (texte officiel) ----------
JP_ACTS = [('502AC1000000078', 'Worker Cooperatives Act'), ('323AC0000000200', 'Consumer Co-operative Act'),
           ('324AC0000000181', 'Small and Medium-Sized Enterprise Cooperatives Act'), ('322AC0000000132', 'Agricultural Co-operatives Act')]


def jp_text(article):
    lines = []
    def sent(e):
        return '　'.join(re.sub(r'\s+', '', ''.join(c.itertext())) for c in e if c.tag in ('Sentence', 'Column')) or re.sub(r'\s+', '', ''.join(e.itertext()))
    for p in article.findall('Paragraph'):
        n = (p.findtext('ParagraphNum') or '').strip()
        ps = p.find('ParagraphSentence')
        lines.append((n + '　' if n else '') + (sent(ps) if ps is not None else ''))
        for it in p.iter():
            if re.match(r'^(Item|Subitem\d+)$', it.tag):
                t = (it.findtext(it.tag + 'Title') or it.findtext('ItemTitle') or '').strip()
                se = it.find(it.tag + 'Sentence') if it.tag != 'Item' else it.find('ItemSentence')
                lines.append(('　' * (1 if it.tag == 'Item' else 2)) + t + '　' + (sent(se) if se is not None else ''))
    return '\n'.join(lines).strip()


def jp():
    arts = []; vers = []
    for law_id, en in JP_ACTS:
        root = ET.fromstring(get(f'https://laws.e-gov.go.jp/api/2/law_data/{law_id}?response_format=xml'))
        title = root.findtext('.//revision_info/law_title')
        num = root.findtext('.//law_info/law_num')
        rev = root.findtext('.//revision_info/law_revision_id')
        vers.append(f'{title}（{num}）: {rev}')
        for a in root.find('.//MainProvision').iter('Article'):
            n = a.get('Num', '').replace('_', '-')
            cap = (a.findtext('ArticleCaption') or '').strip()
            head = f'{a.findtext("ArticleTitle")}{cap} — {title} / {en}'
            body = jp_text(a)
            if body:
                arts.append((f'Art. {n}', head, f'https://laws.e-gov.go.jp/law/{law_id}#Mp-At_{a.get("Num")}', body))
    write('JP', ('Japan — Sectoral co-op acts (e.g. Agricultural Co-operatives Act, Consumer Co-operative Act) — map by type',
                 '; '.join(f'{t}' for t in vers),
                 'https://laws.e-gov.go.jp/', 'e-Gov 法令検索 API v2 (Digital Agency), current revisions'),
          arts, 'This leaf maps each cooperative type to its sectoral act; the four main acts are archived below, '
                'in this order: ' + ', '.join(f'{en} ({i})' for i, en in JP_ACTS) + '. Article numbers repeat across acts; '
                'each heading names its act.')


# ---------- Royaume-Uni : legislation.gov.uk (XML officiel, The National Archives) ----------
UKNS = '{http://www.legislation.gov.uk/namespaces/legislation}'


def uk_text(el):
    """Texte d'une disposition : (1), (a), (i) en tête de paragraphe ; notes et annotations omises."""
    out = []
    def walk(e, depth=0):
        tag = e.tag.replace(UKNS, '') if isinstance(e.tag, str) else ''
        if tag in ('CommentaryRef', 'Commentaries', 'Commentary', 'Citation' + 'SubRef'):
            if e.tail: out.append(e.tail)
            return
        if tag == 'Pnumber':
            if depth > 0:
                out.append('\n' + '  ' * (depth - 1) + '(' + ''.join(e.itertext()).strip() + ') ')
            if e.tail: out.append(e.tail)
            return
        if tag == 'Text' and out and not out[-1].endswith(' '):
            out.append('\n' + '  ' * max(0, depth - 1))
        if e.text: out.append(e.text)
        for c in e:
            ctag = c.tag.replace(UKNS, '') if isinstance(c.tag, str) else ''
            walk(c, depth + (1 if ctag in ('P2', 'P3', 'P4', 'P5') else 0))
        if e.tail: out.append(e.tail)
    for c in el:
        if c.tag != UKNS + 'Pnumber':
            walk(c, 0)
    s = ''.join(out)
    s = re.sub(r'[ \t\u00a0]+', ' ', s)
    s = re.sub(r' *\n *', lambda m: '\n', s)
    return re.sub(r'\n{2,}', '\n', s).strip()


def uk_act(path):
    """Sections du corps d'une loi de legislation.gov.uk : [(numéro, titre, url, texte)]."""
    root = ET.fromstring(get(f'https://www.legislation.gov.uk/{path}/data.xml'))
    body = root.find(f'.//{UKNS}Body')
    arts = []
    for g in body.iter(f'{UKNS}P1group'):
        t = g.find(f'{UKNS}Title')
        head = ' '.join(''.join(t.itertext()).split()) if t is not None else ''
        for p1 in g.findall(f'{UKNS}P1'):
            num = ''.join(p1.find(f'{UKNS}Pnumber').itertext()).strip()
            arts.append((f'Section {num}', head, p1.get('DocumentURI').replace('http://', 'https://'), uk_text(p1)))
    return arts


def gb():
    arts = uk_act('ukpga/2014/14')
    for leaf, country in (('GB/EWS', 'England and Wales'), ('GB/SCT', 'Scotland')):
        write(leaf, (f'{country} — Co-operative and Community Benefit Societies Act 2014', '2014 c. 14',
                     'https://www.legislation.gov.uk/ukpga/2014/14', 'latest consolidated text on legislation.gov.uk'), arts,
              'The Act extends to England and Wales and to Scotland (section 155). Schedules are not reproduced; see the official source.')


# ---------- Textes officiels publiés en PDF ou en HTML simple ----------
import subprocess, tempfile


def pdf_text(url, layout=False):
    with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
        f.write(get(url)); f.flush()
        return subprocess.run(['pdftotext'] + (['-layout'] if layout else []) + [f.name, '-'],
                              capture_output=True, text=True, check=True).stdout.replace('\f', '\n')


def html_text(url, enc='utf-8'):
    s = get(url).decode(enc, 'replace')
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'(?i)<br\s*/?>|</(p|div|h[1-6]|li|tr|table)>', '\n', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    s = re.sub(r'[ \t\u00a0]+', ' ', s)
    return re.sub(r' *\n[ \n]*', '\n', s)


def num_key(n):
    m = re.match(r'(\d+)', n)
    return int(m.group(1)) if m else -1


def split_seq(text, rx, label, url, drop=None, max_jump=4):
    """Découpe en articles : une ligne qui ouvre un article n'est retenue que si la numérotation
    progresse (évite les renvois « Artículo 33 de la presente Ley » en début de ligne)."""
    if drop:
        text = re.sub(drop, '', text)
    cands = list(re.finditer(rx, text))
    keep, last = [], 0
    for m in cands:
        k = num_key(m.group('n'))
        if last <= k <= last + max_jump and not (keep and k == last and m.group('n') == keep[-1].group('n')):
            keep.append(m); last = k
    arts = []
    for i, m in enumerate(keep):
        end = keep[i + 1].start() if i + 1 < len(keep) else len(text)
        body = text[m.start():end].strip()
        body = re.sub(r'[ \t]+', ' ', body)
        body = re.sub(r'\n{2,}', '\n', body)
        arts.append((f"{label} {m.group('n')}", '', url, body))
    return arts


def ar():
    url = 'https://servicios.infoleg.gob.ar/infolegInternet/anexos/15000-19999/18462/texact.htm'
    t = html_text(url, 'latin-1')
    arts = split_seq(t, r'(?m)^ ?ART[IÍ]CULO (?P<n>\d+(?: ?bis)?)\s*[º°]?\s*\.\s*-?', 'Artículo', url)
    write('AR', ('Argentina — Ley de Cooperativas (Ley 20.337 y modificatorias)', 'Ley 20.337 (B.O. 15/05/1973)', url,
                 'texto actualizado de InfoLEG (Ministerio de Justicia)'), arts, None)


def mx():
    url = 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LGSC.pdf'
    t = pdf_text(url, layout=True)
    drop = r'(?m)^.*(\d+ de \d+|LEY GENERAL DE SOCIEDADES COOPERATIVAS|CÁMARA DE DIPUTADOS DEL H\. CONGRESO|Secretaría General|Secretaría de Servicios Parlamentarios).*\n'
    arts = split_seq(t, r'(?m)^ *Artículo (?P<n>\d+(?: Bis(?: \d)?)?)\.\s*[-–]?', 'Artículo', url, drop)
    v = (re.search(r'Última [Rr]eforma (?:publicada )?DOF ([\d-]+)', t) or [None, ''])[1]
    write('MX', ('Mexico — Ley General de Sociedades Cooperativas', 'DOF 03-08-1994', url,
                 f'texto vigente, última reforma DOF {v} (Cámara de Diputados)'), arts, None)


def ab():
    url = 'https://www.kings-printer.alberta.ca/documents/Acts/C28P1.pdf'
    t = pdf_text(url)
    t = t[t.find('\n1(1) In this Act'):]
    drop = r'(?m)^(RSA \d+|SA 2001|Section \d+.*|COOPERATIVES ACT|Chapter C-28\.1|\d+)\s*\n'
    arts = split_seq(t, r'(?m)^(?P<n>\d+(?:\.\d+)?)(?=\(1\) |\s+[A-Z])', 'Section', url, drop, max_jump=12)
    v = (re.search(r'Current as of ([A-Za-z]+ \d+, \d{4})', pdf_text(url)[:2000]) or [None, ''])[1]
    write('CA/AB', ('Alberta — Cooperatives Act (Alberta)', 'SA 2001, c C-28.1', url,
                    f'office consolidation current as of {v} (Alberta King’s Printer)'), arts,
          'Text extracted from the King’s Printer PDF consolidation; marginal notes may appear inside a section.')


def sk():
    """Saskatchewan : refonte PDF du Publications Centre (titre de section en marge, numéro indenté)."""
    url = 'https://publications.saskatchewan.ca/api/v1/products/434/formats/509/download'
    page = 'https://publications.saskatchewan.ca/#/products/434'
    t = pdf_text(url, layout=True)
    t = t[t.find('\nShort title\n    1 '):]
    lines = [x for x in t.split('\n') if x.strip() and not re.fullmatch(
        r'\s*(\d{1,3}|c C-37\.3\s+CO-OPERATIVES, 1996|CO-OPERATIVES, 1996\s+c C-37\.3)\s*', x)]
    arts, cur, last = [], None, 0
    for k, x in enumerate(lines):
        m = re.match(r'^ {2,10}(\d{1,3}(?:\.\d{1,2})?)(?=\(1\)|\s{2,}|\s+[A-Z“(]|$)', x)
        if m and last <= float(m.group(1)) <= last + 6 and k:
            prev = lines[k - 1].strip()
            head = prev if len(prev) < 80 and (prev.endswith('etc.') or not prev.endswith(('.', ';', ',', ':', 'or', 'and'))) and not prev.startswith('(') else ''
            if head and cur and cur[3] and cur[3][-1] == prev:
                cur[3].pop()
            last = float(m.group(1))
            cur = [f'Section {m.group(1)}', head, page, [x.strip()]]
            arts.append(cur)
            continue
        if re.fullmatch(r'\s*(PART [IVXL]+|[A-Z][A-Z ‑\-,’]+)\s*', x):
            continue
        if cur:
            cur[3].append(x.strip())
    out = [(n, h, u, re.sub(r'[ \t]+', ' ', '\n'.join(b))) for n, h, u, b in arts]
    write('CA/SK', ('Saskatchewan — The Co-operatives Act, 1996', 'SS 1996, c C-37.3', url,
                    'consolidation current to SS 2023, c 28 (Publications Saskatchewan, King’s Printer; unofficial consolidation)'), out,
          'Text extracted from the Publications Saskatchewan PDF consolidation (amended to 2023). The Co-operatives Act, 2026 (assented 14 May 2026) '
          'repeals this Act once proclaimed in force; until then the 1996 Act applies. Marginal notes are shown as section titles.')


def tr():
    url = 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.1163.pdf'
    t = pdf_text(url)
    arts = split_seq(t, r'(?m)^(?:Madde|MADDE) (?P<n>\d+(?:/[A-Z])?)\s*[-–]', 'Madde', url, r'(?m)^\d+\s*\n', max_jump=6)
    write('TR', ('Türkiye — Kooperatifler Kanunu (Kanun No. 1163)', 'Kanun No. 1163, RG 10/5/1969, sayı 13195', url,
                 'güncel metin, Mevzuat Bilgi Sistemi (Cumhurbaşkanlığı)'), arts, None)


def mb():
    url = 'https://web2.gov.mb.ca/laws/statutes/ccsm/c223.php'
    s = get(url).decode('utf-8', 'replace')
    rows = re.split(r'<div class="regrow" id="', s)[1:]
    arts = []
    for r in rows:
        sid = r[:r.find('"')]
        if not re.fullmatch(r'\d+(?:\.\d+)?', sid):
            continue
        e = re.search(r'<div class="regcol-e">(.*?)</div>\s*<div class="regcol-f">', r, re.S)
        if not e:
            continue
        blk = e.group(1)
        head = re.search(r'<h6 class="secheading">(.*?)</h6>', blk, re.S)
        head = html.unescape(re.sub(r'<[^>]+>', '', head.group(1))).strip() if head else ''
        blk = re.sub(r'<h6 class="secheading">.*?</h6>', '', blk, flags=re.S)
        blk = re.sub(r'(?i)</p>|<br\s*/?>', '\n', blk)
        body = html.unescape(re.sub(r'<[^>]+>', '', blk)).replace('\u00a0', ' ').replace('\r', '')
        body = re.sub(r'[ \t]+', ' ', body)
        body = re.sub(r' *\n[ \n]*', '\n', body).strip()
        if body:
            arts.append((f'Section {sid}', head, f'{url}#{sid}', body))
    write('CA/MB', ('Manitoba — The Cooperatives Act', 'C.C.S.M. c. C223', url,
                    'current consolidation, Manitoba Laws (bilingual; English column archived)'), arts, None)


# ---------- États-Unis : sites officiels des législatures (un document par chapitre) ----------
US_LAWS = {
    'IA': ('Iowa — Cooperative Associations (Iowa Code ch. 499)', 'Iowa Code ch. 499', 'https://www.legis.iowa.gov/docs/code/499.pdf',
           'pdf', r'(?m)^499\.(?P<n>\d+[A-Z]?)\s+[A-Z]', '§ 499.', 3, 'current Iowa Code (Iowa Legislature)'),
    'ND': ('North Dakota — Cooperative Associations (N.D.C.C. ch. 10-15)', 'N.D. Cent. Code ch. 10-15', 'https://ndlegis.gov/cencode/t10c15.pdf',
           'pdf', r'(?m)^10-15-(?P<n>\d+(?:\.\d+)?)\. ', '§ 10-15-', 6, 'North Dakota Century Code (Legislative Council)'),
    'NH': ("New Hampshire — Consumers' Cooperative Associations (RSA ch. 301-A)", 'N.H. Rev. Stat. ch. 301-A', 'https://gc.nh.gov/rsa/html/XXVII/301-A/301-A-mrg.htm',
           'html', r'(?m)^301-A:(?P<n>\d+(?:-[a-z])?) ', '§ 301-A:', 4, 'New Hampshire RSA (General Court)'),
    'SC': ('South Carolina — Cooperative Associations Generally (S.C. Code tit. 33 ch. 45)', 'S.C. Code Ann. §§ 33-45-10 et seq.', 'https://www.scstatehouse.gov/code/t33c045.php',
           'html', r'(?m)^SECTION 33-45-(?P<n>\d+)\. ', '§ 33-45-', 40, 'South Carolina Code of Laws, unannotated (Legislative Council)'),
}


def us(states=None):
    for st in (states or US_LAWS):
        title, cit, url, kind, rx, label, jump, version = US_LAWS[st]
        t = pdf_text(url) if kind == 'pdf' else html_text(url, 'latin-1')
        arts = split_seq(t, rx, label.rstrip(), url, r'(?m)^\d+\s*$', max_jump=jump)
        arts = [(label + a[0][len(label.rstrip()) + 1:], a[1], a[2], a[3]) for a in arts]
        write('US/' + st, (title, cit, url, version), arts, None)


UA = {'User-Agent': 'Mutua law archiver (contact azdak-qc@proton.me)'}
FOOT = r'(?im)^\s*(?:Disclaimer|Copyright ©|Previous ?(?:§|Section|\| Next)|Next ?(?:§|Section)|Loading Articles|View Statute|Back to Top|Facebook|Print This Page|Source:? ?Laws).*'


def section_body(t, num):
    """Corps d'une page « une section » : de la dernière ouverture « num. » en début de ligne au pied de page."""
    ms = list(re.finditer(r'(?:^|\s)(?:§\s*)?' + re.escape(num) + r'\.\s', t, re.M))
    if not ms:
        return ''
    best = ''
    for i, m in enumerate(ms):  # le segment le plus long entre deux mentions : le texte, pas la navigation
        seg = t[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        f = re.search(FOOT, seg)
        seg = seg[:f.start()] if f else seg
        if len(seg) > len(best):
            best = seg
    body = best
    return re.sub(r'\n{2,}', '\n', re.sub(r'[ \t]+', ' ', body)).strip()[:20000]


def crawl(index_urls, link_rx, page_fmt, label='§', num_of=lambda n: n):
    import time
    nums = []
    for u in index_urls:
        for n in re.findall(link_rx, get(u).decode('utf-8', 'replace')):
            if n not in nums:
                nums.append(n)
    arts = []
    for n in nums:
        url = page_fmt(n)
        try:
            b = section_body(html_text(url), num_of(n))
        except Exception as e:
            print('  !', n, e); continue
        if b:
            arts.append((f'{label} {num_of(n)}', '', url, b))
        time.sleep(0.3)
    return arts


def single(url, rx, label, jump=4):
    return [(a.replace(label + ' ', label), b, u, c) for a, b, u, c in split_seq(html_text(url), rx, label, url, max_jump=jump)]


def wayback(url, ts):
    """HTML brut d'une copie web.archive.org (id_) d'une page officielle inaccessible directement (403) ; jamais de contournement."""
    import gzip
    r = urllib.request.urlopen(urllib.request.Request(f'https://web.archive.org/web/{ts}id_/{url}', headers={**UA, 'Accept-Encoding': 'gzip'}), timeout=120)
    b = r.read()
    return (gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b).decode('cp1252', 'replace')


def clean_html(t):
    t = re.sub(r'(?is)<(script|style).*?</\1>', '', t)
    t = re.sub(r'(?i)</p>', '\n\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\xa0', ' ').replace('\u2002', ' ')
    t = re.sub(r'[ \t]*\r?\n[ \t]*(?!\r?\n)', ' ', t)
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]+', ' ', t)).strip()


def nv81():
    url = 'https://www.leg.state.nv.us/NRS/NRS-081.html'
    raw = wayback(url, '20260804120326')
    parts = re.split(r'<a name=NRS081Sec(\d{3,4})></a>', raw)
    arts = []
    for k in range(1, len(parts), 2):
        n = '81.' + parts[k]
        if not ('81.010' <= n <= '81.540' or n.startswith('81.9')):
            continue
        chunk = parts[k + 1]
        lead = re.search(r'class="Leadline">(.*?)</span>', chunk, re.S)
        head = clean_html(lead.group(1)) if lead else ''
        body = clean_html(chunk[lead.end():] if lead else chunk)
        body = re.sub(r'\n\s*[A-Z][A-Z ,;-]{8,}\s*$', '', body).strip()
        arts.append((f'NRS {n}', head.rstrip('.'), f'{url}#NRS081Sec{parts[k]}', body))
    return arts

def nc54():
    url = 'https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByChapter/Chapter_54.html'
    t = clean_html(wayback(url, '20260522201535'))
    t = t[t.index('§ 54-111.'):]
    ms = list(re.finditer(r'(?m)^\s*§ (54-1(?:[1-6]\d)(?:\.\d+)?)\.\s+([^\n]*?)(?=\n|$)', t))
    arts = []
    for i, m in enumerate(ms):
        body = t[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(t)]
        body = re.sub(r'\n\s*(?:Article \d+[A-Z]?\.|SUBCHAPTER [IVX]+\.).*$', '', body, flags=re.S).strip()
        head, _, rest = m.group(2).partition('.')
        if re.match(r'(Repealed|Recodified|Reserved|Expired)', m.group(2)):
            head, rest = m.group(2).rstrip('.'), ''
        arts.append((f'G.S. {m.group(1)}', head.strip(), url, (rest.strip() + '\n\n' + body).strip()))
    return arts


def ct595():
    url = 'https://www.cga.ct.gov/current/pub/chap_595.htm'
    t = clean_html(wayback(url, '2025'))
    ms = list(re.finditer(r'Sec\. (33-1(?:8[3-9]|9[0-3]))\. ([^.]*)\.', t))
    last = {m.group(1): i for i, m in enumerate(ms)}
    arts = []
    for n, i in last.items():
        m = ms[i]
        end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        body = re.split(r'(?i)\(Return to Chapter|\(Back to Top\)|\bTable of Contents\b', t[m.end():end])[0].strip()
        arts.append((f'Sec. {n}', m.group(2).strip(), url, body))
    return arts


US_CRAWL = {
    'CT': ('Connecticut — Cooperative Associations (Conn. Gen. Stat. ch. 595)', 'Conn. Gen. Stat. §§ 33-183 to 33-193',
           'https://www.cga.ct.gov/current/pub/chap_595.htm', 'General Statutes of Connecticut (Connecticut General Assembly), Wayback snapshot of the official page (site unreachable)', ct595),
    'NC': ('North Carolina — Mutual and Marketing Associations (N.C. Gen. Stat. ch. 54, subch. III-IV)', 'N.C.G.S. §§ 54-111 to 54-166',
           'https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByChapter/Chapter_54.html', 'North Carolina General Statutes (General Assembly), Wayback snapshot 2026-05-22 of the official page', nc54),
    'NV': ('Nevada — Cooperative Corporations and Associations (NRS ch. 81)', 'NRS 81.010-81.540, 81.901 et seq.',
           'https://www.leg.state.nv.us/NRS/NRS-081.html', 'Nevada Revised Statutes (Legislative Counsel Bureau), Wayback snapshot 2026-08-04 of the official page', nv81),
    'VA': ('Virginia — Cooperative Associations (Code of Virginia tit. 13.1 ch. 3)', 'Va. Code §§ 13.1-312 et seq.',
           'https://law.lis.virginia.gov/vacodefull/title13.1/chapter3/', 'Code of Virginia (Division of Legislative Services)',
           lambda: single('https://law.lis.virginia.gov/vacodefull/title13.1/chapter3/', r'§ 13\.1-3(?P<n>\d\d(?:\.\d+)?)\. ?(?=[A-Z])', '§ 13.1-3', 6)),
    'DE': ('Delaware — Delaware Workers Cooperative Act (6 Del. C. ch. 14)', '6 Del. C. §§ 1401-1414',
           'https://delcode.delaware.gov/title6/c014/index.html', 'Delaware Code Online (Legislative Council)',
           lambda: single('https://delcode.delaware.gov/title6/c014/index.html', r'(?m)^§ 14(?P<n>\d\d)\. ', '§ 14', 3)),
    'SD': ('South Dakota — Cooperatives (SDCL ch. 47-15 to 47-20)', 'SDCL chs. 47-15 to 47-20',
           'https://sdlegislature.gov/Statutes/Codified_Laws/47-15', 'South Dakota Codified Laws (Legislative Research Council)',
           lambda: crawl([f'https://sdlegislature.gov/api/Statutes/47-{c}.html' for c in range(15, 21)],
                         r'Statute=(47-(?:1[5-9]|20)-[\dA-Z.]+)"', lambda n: f'https://sdlegislature.gov/api/Statutes/{n}.html')),
    'AZ': ('Arizona — Cooperative Marketing Associations (A.R.S. tit. 10 ch. 19 art. 1)', 'A.R.S. §§ 10-2001 et seq.',
           'https://www.azleg.gov/arsDetail/?title=10', 'Arizona Revised Statutes (Arizona Legislature)',
           lambda: crawl(['https://www.azleg.gov/arsDetail/?title=10'], r'ars/10/(020\d\d(?:-\d+)?)\.htm',
                         lambda n: f'https://www.azleg.gov/ars/10/{n}.htm', num_of=lambda n: '10-' + n[1:])),
    'NE': ('Nebraska — Cooperative Companies (Neb. Rev. Stat. ch. 21 art. 13)', 'Neb. Rev. Stat. §§ 21-1301 et seq.',
           'https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=21', 'Nebraska Revised Statutes (Nebraska Legislature)',
           lambda: crawl(['https://nebraskalegislature.gov/laws/browse-chapters.php?chapter=21'], r'statute=(21-13\d\d(?:\.\d+)?)"',
                         lambda n: f'https://nebraskalegislature.gov/laws/statutes.php?statute={n}')),
    'KS': ('Kansas — Cooperative Societies (K.S.A. ch. 17 art. 15)', 'K.S.A. §§ 17-1501 et seq.',
           'https://www.ksrevisor.gov/statutes/ksa_ch17.html', 'Kansas Statutes Annotated (Revisor of Statutes)',
           lambda: [(a, b, u, c) for a, b, u, c in crawl(['https://www.ksrevisor.gov/statutes/ksa_ch17.html'], r'ch17/(017_015_\d{4}[a-z]?)\.html',
                    lambda n: f'https://www.ksrevisor.gov/statutes/chapters/ch17/{n}.html',
                    num_of=lambda n: '17-15' + n.split('_')[2][2:])]),
    'MT': ('Montana — Cooperative Associations (MCA tit. 35 ch. 15)', 'Mont. Code Ann. §§ 35-15-101 et seq.',
           'https://archive.legmt.gov/bills/mca/title_0350/chapter_0150/parts_index.html', 'Montana Code Annotated (Legislative Services Division)',
           lambda: crawl([f'https://archive.legmt.gov/bills/mca/title_0350/chapter_0150/part_00{p}0/sections_index.html' for p in range(1, 6)],
                         r'(0350-0150-00\d0-0\d\d0)\.html',
                         lambda n: 'https://archive.legmt.gov/bills/mca/title_0350/chapter_0150/part_{0}/section_{1}/{2}.html'.format(n[10:14], n[15:19], n),
                         num_of=lambda n: '35-15-' + str(int(n[10:14]) // 10) + n[16:18])),
    'MO': ('Missouri — Cooperative Companies (RSMo ch. 357)', 'Mo. Rev. Stat. ch. 357',
           'https://revisor.mo.gov/main/OneChapter.aspx?chapter=357', 'Revised Statutes of Missouri (Revisor of Statutes)',
           lambda: crawl(['https://revisor.mo.gov/main/OneChapter.aspx?chapter=357'], r'section=(357\.\d{3})',
                         lambda n: f'https://revisor.mo.gov/main/PageSelect.aspx?section={n}')),
    'WV': ('West Virginia — Cooperative Associations (W. Va. Code ch. 19 art. 4)', 'W. Va. Code §§ 19-4-1 et seq.',
           'https://code.wvlegislature.gov/19-4/', 'West Virginia Code (West Virginia Legislature)',
           lambda: crawl(['https://code.wvlegislature.gov/19-4/'], r'§(19-4-\d+[a-z]?)\.',
                         lambda n: f'https://code.wvlegislature.gov/{n}/')),
    'UT': ('Utah — Uniform Limited Cooperative Association Act (Utah Code tit. 16 ch. 16)', 'Utah Code §§ 16-16-101 et seq.',
           'https://le.utah.gov/xcode/Title16/Chapter16/C16-16_1800010118000101.pdf', 'Utah Code (Office of Legislative Research and General Counsel)',
           lambda: split_seq(pdf_text('https://le.utah.gov/xcode/Title16/Chapter16/C16-16_1800010118000101.pdf'),
                             r'(?m)^16-16-(?P<n>\d{3,4}(?:\.\d+)?) [A-Z]', '§ 16-16-', 'https://le.utah.gov/xcode/Title16/Chapter16/C16-16_1800010118000101.pdf', max_jump=200)),
    'WY': ('Wyoming — Cooperative Marketing Associations and Processing Cooperatives (W.S. tit. 17 ch. 10)', 'Wyo. Stat. §§ 17-10-101 et seq.',
           'https://wyoleg.gov/statutes/compress/title17.pdf', 'Wyoming Statutes, Title 17 (Legislative Service Office)',
           lambda: (lambda t: split_seq(t[t.index('CHAPTER 10 - COOPERATIVE MARKETING'):t.index('CHAPTER 11 - INDUSTRIAL')],
                                        r'(?m)^17-10-(?P<n>\d{3})\.', '§ 17-10-', 'https://wyoleg.gov/statutes/compress/title17.pdf', max_jump=110))(
                    pdf_text('https://wyoleg.gov/statutes/compress/title17.pdf'))),
    'RI': ("Rhode Island — Workers' Cooperatives and Consumers' Cooperatives (R.I. Gen. Laws chs. 7-6.2 and 7-8)", 'R.I. Gen. Laws §§ 7-6.2-1 et seq., 7-8-1 et seq.',
           'https://webserver.rilegislature.gov/Statutes/TITLE7/INDEX.HTM', 'Rhode Island General Laws (State of Rhode Island General Assembly)',
           lambda: crawl([f'https://webserver.rilegislature.gov/Statutes/TITLE7/{c}/INDEX.htm' for c in ('7-6.2', '7-8')],
                         r'href="(7-(?:6\.2|8)-\d+(?:\.\d+)?)\.htm"',
                         lambda n: 'https://webserver.rilegislature.gov/Statutes/TITLE7/{0}/{1}.htm'.format(n.rsplit('-', 1)[0], n))),
    'MD': ('Maryland — Cooperatives (Corps. & Ass\'ns tit. 5 subtit. 5)', 'Md. Code, Corps. & Ass\'ns §§ 5-501 et seq.',
           'https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gca&section=5-501', 'Annotated Code of Maryland (Department of Legislative Services)',
           lambda: md_rendered()),
    'OK': ('Oklahoma — Cooperative Corporations (18 O.S. ch. 10)', '18 O.S. §§ 421-437',
           'https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST18&level=1', 'Oklahoma Statutes (Oklahoma State Courts Network)',
           lambda: ok_oscn()),
}


def md_rendered():
    d = json.load(open(os.environ['MD_RENDERED']))
    arts = []
    for s, v in d.items():
        t = v['t'].replace('\u00a0', ' ')
        k = t.find('§' + s.replace('-', '–') + '.')
        if k < 0:
            continue
        body = re.sub(r'\n{2,}', '\n', re.sub(r'[ \t]+', ' ', t[k:])).strip()
        arts.append(('§ ' + s, '', f'https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gca&section={s}', body))
    return arts


def ok_oscn():
    import time
    idx = 'https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST18&level=1'
    s = get(idx).decode('cp1252', 'replace')
    s = s[s.find('Chapter 10 - Cooperative'):]
    arts, seen = [], set()
    for cid, n, title in re.findall(r'CiteID=(\d+)[^>]*>\s*(?:<[^>]+>\s*)*§ (\d+)\. ([^<]+)', s):
        if not 421 <= int(n) <= 450 or n in seen or 'Reserved' in title:
            continue
        seen.add(n)
        url = 'https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=' + cid
        t = html_text(url, 'cp1252')
        a, b = t.find('Section ' + n + ' - '), t.find('Citationizer')
        body = re.sub(r'(?m)^Cite as:.*\n', '', t[a:b if b > a else None]).strip()
        arts.append(('§ ' + n, '', url, body))
        time.sleep(0.3)
    return arts


def us2(states=None):
    for st in (states or US_CRAWL):
        title, cit, url, version, fn = US_CRAWL[st]
        arts = [(a.replace('- ', '-'), b, u, c) for a, b, u, c in fn()]
        write('US/' + st, (title, cit, url, version), arts, None)


HANDLERS = {'us2': us2, 'us': us, 'mb': mb, 'de': de, 'ch': ch, 'jp': jp, 'gb': gb, 'ar': ar, 'mx': mx, 'ab': ab, 'sk': sk, 'tr': tr}

if __name__ == '__main__':
    for k in sys.argv[1:] or HANDLERS:
        HANDLERS[k]()
