#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Contrôle de forme des <feuille>/ARCHIVE_LOI.md.

Titre « # Pays — Loi », source officielle, au moins un article, blocs de code fermés.
Les archives produites par scripts/archive_laws.py doivent citer une source par article.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errs = []
n = 0
for f in sorted(ROOT.glob("**/ARCHIVE_LOI.md")):
    n += 1
    md = f.read_text(encoding="utf-8")
    rel = f.relative_to(ROOT)
    if not re.match(r"^# .+ — .+", md):
        errs.append(f"{rel}: titre « # Pays — Loi » absent")
    if not re.search(r"\*\*(Official source|Source officielle) ?:\*\*", md):
        errs.append(f"{rel}: source officielle absente")
    heads = re.findall(r"^#{2,4} .+$", md, re.M)
    if not heads:
        errs.append(f"{rel}: aucun article")
    if md.count("```") % 2:
        errs.append(f"{rel}: bloc de code non fermé")
    if "Each article links to its official page" in md:
        arts = re.split(r"^### ", md, flags=re.M)[1:]
        bad = [a.split("\n", 1)[0] for a in arts if not re.search(r"^Source: <https?://", a, re.M)]
        if bad:
            errs.append(f"{rel}: {len(bad)} article(s) sans lien officiel, ex. {bad[0]}")
for e in errs:
    print("✗", e)
print(f"{n} archives, {len(errs)} erreur(s)")
sys.exit(1 if errs else 0)
