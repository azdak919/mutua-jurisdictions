# SPDX-License-Identifier: Apache-2.0
"""Questionnaire d'orientation : chaque type permis doit pouvoir être recommandé.

Même calcul que MutuaOrient.score dans le Studio : somme des poids des réponses,
égalité → premier type dans l'ordre de la feuille.
"""
import itertools, json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def recommend(o, answers):
    score = {t["ir"]: 0 for t in o["types"]}
    for q, a in answers.items():
        for ir, w in o["rules"].get(q, {}).get(a, {}).items():
            if ir in score:
                score[ir] += w
    best = None
    for t in o["types"]:
        if best is None or score[t["ir"]] > score[best["ir"]]:
            best = t
    return best["id"]


def reachable(o):
    qs = o["questions"]
    opts = [list(o["rules"][q].keys()) for q in qs]
    seen = set()
    for combo in itertools.product(*opts):
        seen.add(recommend(o, dict(zip(qs, combo))))
        if len(seen) == len(o["types"]):
            break
    return seen


class Orientation(unittest.TestCase):
    def test_qc_worker_shareholder(self):
        o = json.loads((ROOT / "CA/QC/orientation.json").read_text())
        worker = {"members": "workers", "work": "most", "purpose": "jobs", "groups": "one",
                  "surplus": "work", "capital": "workers", "supporters": "no"}
        self.assertEqual(recommend(o, {**worker, "existing": "yes"}), "travailleurs_actionnaire")
        self.assertEqual(recommend(o, {**worker, "existing": "no"}), "travail")

    def test_every_type_reachable(self):
        missing = []
        for f in sorted(ROOT.glob("**/orientation.json")):
            if "TEMPLATE" in f.parts:
                continue
            o = json.loads(f.read_text())
            if not o.get("types"):
                continue
            for t in o["types"]:
                if t["id"] not in reachable(o):
                    missing.append(f"{f.parent.relative_to(ROOT)}:{t['id']}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    sys.exit(unittest.main())
