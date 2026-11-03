#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Corriger le nom de loi (titre de la loi archivée) ne change ni le statut ni la préparation.

Ces territoires restent « Bientôt » / « En test » sur la carte : aucun last_verified,
statut, note ni préparation ne bouge avec la correction des noms de loi (nov. 2026).
"""
import json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = {j["id"]: j for j in json.loads((ROOT / "registry" / "registry.json").read_text())["jurisdictions"]}
IDS = "cn us-ak us-ca us-co us-dc us-fl us-hi us-id us-ky us-la us-ma us-me us-mi us-mn us-oh us-or us-pa us-vt us-wa us-wi".split()
def _verified(i):
    # Seule une vérification réelle sur source officielle (.bot_state) date la feuille.
    st = ROOT / REG[i]["leaf_path"] / ".bot_state" / "official_source_state.json"
    return json.loads(st.read_text())["last_verified"] if st.exists() else None


EXPECTED = {i: ["active", "peer", "maintained", "ready", i != "cn", _verified(i)] for i in IDS}
FIXED = IDS


class LawNameStatus(unittest.TestCase):
    def test_status_unchanged(self):
        for i in IDS:
            j = REG[i]
            got = [j.get("status"), j.get("grade"), j.get("maintainer_status"),
                   j.get("pack", {}).get("readiness", {}).get("status"),
                   j["languages"].get("doc_ready"), j.get("last_verified")]
            self.assertEqual(got, EXPECTED[i], i)

    def test_law_name_is_archive_title(self):
        for i in FIXED:
            j = REG[i]
            head = (ROOT / j["leaf_path"] / "ARCHIVE_LOI.md").read_text().splitlines()[0]
            self.assertEqual(j["law_name"], head.split(" — ", 1)[1], i)


if __name__ == "__main__":
    unittest.main()
