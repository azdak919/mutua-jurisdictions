#!/usr/bin/env python3
"""Archives article par article des lois coopératives depuis les sources officielles.

Usage : python3 scripts/archive_laws.py de [ch jp ...]
Chaque article de <feuille>/ARCHIVE_LOI.md cite sa source officielle (lien par article).
Le texte officiel prévaut ; l'archive sert à la navigation et à l'audit des PDF.
"""
import io, json, re, sys, zipfile, urllib.request, html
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


HANDLERS = {'de': de, 'ch': ch, 'jp': jp}

if __name__ == '__main__':
    for k in sys.argv[1:] or HANDLERS:
        HANDLERS[k]()
