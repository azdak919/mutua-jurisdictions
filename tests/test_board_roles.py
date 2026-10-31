#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Postes du conseil selon la loi (data/board_roles.json) : schéma, articles cités,
cohérence avec les form_options, et liste des provinces canadiennes en repli prudent."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data" / "board_roles.json").read_text())
ROLES = {"chair", "vice_chair", "secretary", "treasurer"}
MODES = {"required", "default", "optional", "prohibited", "unknown"}
err = []
for path, r in data.items():
    if path.startswith("_"):
        continue
    if not r.get("source"):
        err.append(f"{path} : source de la loi manquante")
    for q in r.get("required", []):
        if q.get("role") not in ROLES or not q.get("ref"):
            err.append(f"{path} : poste exigé sans rôle connu ou sans article : {q}")
    for pair in r.get("incompatible", []):
        if not (isinstance(pair, dict) and pair.get("ref") and set(pair.get("roles", [])) <= ROLES):
            err.append(f"{path} : cumul interdit mal formé : {pair}")
    p = r.get("proxy") or {}
    if "allowed" in p and not p.get("ref"):
        err.append(f"{path} : règle de procuration sans article")
    c = r.get("casting_vote")
    if c is not None:
        if c.get("mode") not in MODES:
            err.append(f"{path} : casting_vote.mode invalide")
        elif c["mode"] != "unknown" and not c.get("ref"):
            err.append(f"{path} : voix prépondérante sans article")
    fo = ROOT / path / "form_options.json"
    if fo.exists() and json.loads(fo.read_text()).get("board_roles") != r:
        err.append(f"{path} : form_options.json n'est pas à jour avec data/board_roles.json")
ca = sorted(p.name for p in (ROOT / "CA").iterdir() if (p / "form_options.json").exists())
fallback = [c for c in ca if "CA/" + c not in data]
print("postes selon la loi : " + ", ".join(k for k in data if not k.startswith("_")))
print("repli prudent du Studio (loi non encodée) : " + ", ".join("CA/" + c for c in fallback))
if fallback:
    err.append("provinces/territoires canadiens sans postes selon la loi : " + ", ".join(fallback))
if err:
    print("\n".join("ÉCHEC : " + e for e in err)); sys.exit(1)
print("OK")
