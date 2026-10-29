#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Dérive <feuille>/orientation.json du modèle TEMPLATE/orientation.json.

Chaque feuille garde : les questions retenues, la table réponse → type
(limitée aux types que la loi locale permet, d'après form_options.json),
et les textes traduits dans ses langues officielles, l'anglais et le français.
--check : échoue si un fichier est absent ou périmé.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL = json.loads((ROOT / "TEMPLATE" / "orientation.json").read_text())


def leaf_types(leaf):
    fo = json.loads((leaf / "form_options.json").read_text())
    out = []
    for t in fo.get("cooperative_types", []):
        if not t.get("ir") or t["ir"] == "other":
            continue
        labels = {k[6:]: v for k, v in t.items() if k.startswith("label_") and v}
        out.append({"ir": t["ir"], "id": t["id"], "label": t.get("label") or t["id"], "labels": labels})
    return out


def build(leaf):
    lang = json.loads((leaf / "languages.json").read_text())
    types = leaf_types(leaf)
    irs = {t["ir"] for t in types}
    qs = [q for q in TPL["questions"] if q != "existing" or "worker_shareholder" in irs]
    rules = {q: {o: {ir: w for ir, w in ws.items() if ir in irs} for o, ws in TPL["rules"][q].items()} for q in qs}
    want = list(dict.fromkeys(lang["official"] + ["en", "fr"]))
    text = {}
    for l in want:
        if l not in TPL["text"]:
            continue
        src = TPL["text"][l]
        text[l] = {"ui": src["ui"], "questions": {q: src["questions"][q] for q in qs},
                   "why": {ir: v for ir, v in src["why"].items() if ir in irs}}
    out = {"schema_version": "1.0", "jurisdiction": lang["jurisdiction"],
           "_comment": "Généré par scripts/build_orientation.py depuis TEMPLATE/orientation.json — ne pas modifier à la main.",
           "questions": qs, "options": {q: list(TPL["rules"][q]) for q in qs}, "rules": rules, "types": types, "text": text}
    # Question préalable de champ d'application (ex. ES : loi de l'État ou loi d'une communauté autonome).
    scope = leaf / "orientation_scope.json"
    if scope.exists():
        out["scope"] = json.loads(scope.read_text())
    return out


def main():
    check = "--check" in sys.argv
    bad = 0
    leaves = sorted(p.parent for p in ROOT.glob("**/languages.json") if (p.parent / "form_options.json").exists())
    for leaf in leaves:
        data = json.dumps(build(leaf), ensure_ascii=False, indent=2) + "\n"
        f = leaf / "orientation.json"
        if check:
            if not f.exists() or f.read_text() != data:
                print(f"périmé : {f.relative_to(ROOT)}"); bad += 1
        else:
            f.write_text(data)
    print(f"orientation : {len(leaves)} feuilles" + (f", {bad} périmées" if check else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
