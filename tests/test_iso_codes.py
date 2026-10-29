#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Chaque code ISO 3166 mène à la bonne entité, et chaque alias à une feuille existante.

Cas d'origine : `AU/` est l'Union africaine ; l'Australie (ISO AU, AUS, 036) est sous `AUS/`.
"""
import json, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALIASES = json.loads((ROOT / "registry" / "aliases.json").read_text())


def leaves():
    out = {}
    for bp in list(ROOT.glob("*/REF/BLUEPRINT.json")) + list(ROOT.glob("*/*/REF/BLUEPRINT.json")):
        path = bp.parent.parent.relative_to(ROOT).as_posix()
        if path.startswith("TEMPLATE"):
            continue
        out[path.lower().replace("/", "-")] = (path, json.loads(bp.read_text()))
    return out


LEAVES = leaves()


def resolve(code):
    """Code saisi (ISO alpha-2/alpha-3/numérique, ancien id de feuille) → id de feuille."""
    c = str(code).strip()
    if c.upper() in ALIASES["iso3166"]:
        return ALIASES["iso3166"][c.upper()]
    if c in ALIASES["iso3166"]:
        return ALIASES["iso3166"][c]
    return ALIASES["leaf_aliases"].get(c.lower(), c.lower())


class IsoCodes(unittest.TestCase):
    def test_australia(self):
        for code in ("AU", "au", "AUS", "aus", "036"):
            lid = resolve(code)
            self.assertEqual(lid, "aus", code)
            path, bp = LEAVES[lid]
            self.assertEqual((path, bp["country"], bp["name_en"]), ("AUS", "AU", "Australia"), code)
        kids = [k for k, (p, b) in LEAVES.items() if p.startswith("AUS/")]
        self.assertEqual(sorted(kids), sorted(LEAVES["aus"][1]["routes_to"]))
        for k in kids:
            self.assertEqual(LEAVES[k][1]["country"], "AU", k)

    def test_african_union_is_not_iso_au(self):
        path, bp = LEAVES["au"]
        self.assertEqual(path, "AU")
        self.assertRegex(bp["name_en"], r"African Union")
        self.assertEqual(bp["country"], ALIASES["non_iso"]["AU"]["country"])
        self.assertNotEqual(bp["country"], "AU")
        pub = json.loads((ROOT / "AU" / "publication.json").read_text())
        self.assertIs(pub.get("visible_in_studio"), False)
        self.assertFalse([p for p, _ in LEAVES.values() if p.startswith("AU/")], "plus de feuille australienne sous AU/")

    def test_aliases_point_to_existing_leaves(self):
        for src, dst in list(ALIASES["iso3166"].items()) + list(ALIASES["leaf_aliases"].items()):
            self.assertIn(dst, LEAVES, f"{src} → {dst}")
        for src in ALIASES["leaf_aliases"]:
            self.assertNotIn(src, LEAVES, f"l'alias {src} masque une feuille")

    def test_every_alpha2_code_reaches_its_country(self):
        """Pour chaque pays (code alpha-2 des BLUEPRINT), le code mène à une feuille de ce pays s'il en existe une à la racine."""
        codes = {b["country"] for _, b in LEAVES.values() if re.fullmatch(r"[A-Z]{2}", b.get("country", ""))}
        for c in sorted(codes):
            lid = resolve(c)
            if lid not in LEAVES:
                continue  # pays sans fiche racine (ex. GB : seulement des nations)
            self.assertEqual(LEAVES[lid][1]["country"], c, f"{c} → {lid} ({LEAVES[lid][1].get('name_en')})")

    def test_country_matches_path_head(self):
        """Code pays = premier segment du chemin, sauf exceptions déclarées dans aliases.json."""
        exceptions = {v: k for k, v in ALIASES["iso3166"].items() if re.fullmatch(r"[A-Z]{2}", k)}
        for lid, (path, bp) in LEAVES.items():
            head = path.split("/")[0]
            want = ALIASES["non_iso"].get(head, {}).get("country") if head in ALIASES["non_iso"] and lid == ALIASES["non_iso"][head]["leaf"] else \
                exceptions.get(head.lower(), head)
            self.assertEqual(bp.get("country"), want, f"{path}")


if __name__ == "__main__":
    unittest.main(verbosity=1)
