#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Types de coopératives prévus par la loi locale.

- Échec si une juridiction n'encode qu'une partie de ses types avec l'article de loi
  (legal_reference) : soit tous les types citent la loi, soit aucun.
- Avertissement (non bloquant) pour chaque juridiction publiée sans types légaux :
  le Studio affiche alors la liste neutre (repli) au lieu des formes prévues par la loi.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
# data/legal_types_status.json : {feuille: {"status": "excluded"|"uncitable", "reason": "..."}}
#   excluded  : nœud parent sans création directe (exclu du contrôle) ;
#   uncitable : loi impossible à citer de façon fiable pour l'instant (raison affichée).
STATUS = json.loads((ROOT / "data" / "legal_types_status.json").read_text())
for k, v in STATUS.items():
    if v.get("status") not in ("excluded", "uncitable") or not (v.get("reason") or "").strip():
        print(f"ÉCHEC : data/legal_types_status.json : statut ou raison invalide pour {k}"); sys.exit(1)
bad, generic, legal, excluded, uncitable = [], [], [], [], []
for f in sorted(ROOT.glob("**/form_options.json")):
    rel = f.relative_to(ROOT)
    if rel.parts[0] in ("TEMPLATE", "data", "docs", "scripts", "tests") or "REF" in rel.parts:
        continue
    types = json.loads(f.read_text()).get("cooperative_types") or []
    refs = [bool((t.get("legal_reference") or "").strip()) for t in types]
    key = "/".join(rel.parts[:-1])
    st = STATUS.get(key, {}).get("status")
    if st == "excluded":
        if types and all(refs):
            print(f"ÉCHEC : {key} est exclu mais encode des types légaux"); sys.exit(1)
        excluded.append(key); continue
    if st == "uncitable" and not (types and all(refs)):
        uncitable.append(key); continue
    if any(refs) and not all(refs):
        bad.append(key)
    elif all(refs) and refs:
        legal.append(key)
    else:
        generic.append(key)
for k in generic:
    print(f"::warning file={k}/form_options.json::{k} : types de coopératives génériques (repli), la loi locale n'est pas encore encodée")
for k in excluded:
    print(f"exclu : {k} — {STATUS[k]['reason']}")
for k in uncitable:
    print(f"::warning file={k}/form_options.json::{k} : non citable — {STATUS[k]['reason']}")
print(f"types légaux : {len(legal)} juridictions ({', '.join(legal)}) ; repli générique : {len(generic)} ; non citables : {len(uncitable)} ; exclus : {len(excluded)}")
if bad:
    print("ÉCHEC : types partiellement sourcés : " + ", ".join(bad)); sys.exit(1)
