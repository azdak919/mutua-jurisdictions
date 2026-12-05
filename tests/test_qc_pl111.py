#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Québec : modèles et contraintes conformes à la Loi sur les coopératives modifiée par la L.Q. 2026, c. 1.

Chaque test vise une lacune constatée en déc. 2026 (essai Unira, coopérative de solidarité CIC) :
CIC (art. 3, 9, 16.1), interdiction de ristourne (art. 148, 226.8), groupes et tiers de soutien
(art. 226.6), dévolution (art. 183.10-183.11), médiation (art. 54.1), 50 % (art. 128.1),
parts privilégiées (art. 46, 48, 49, 49.5), rachat des parts (art. 38).
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QC = ROOT / "CA" / "QC"
FORM = json.loads((QC / "form_options.json").read_text(encoding="utf-8"))
C = FORM["constraints"]
STATUTS = (QC / "STATUTS_TYPE.md").read_text(encoding="utf-8")
REGL = (QC / "REGLEMENT_REGIE_INTERNE.md").read_text(encoding="utf-8")
REF = (QC / "REFERENCE_LEGALE.md").read_text(encoding="utf-8")
CONC = (QC / "CONCORDANCE.md").read_text(encoding="utf-8")
ARCHIVE = (QC / "ARCHIVE_LOI.md").read_text(encoding="utf-8")


def article(text, title_start):
    """Texte d'un article « ## Article N — … » jusqu'au prochain titre de même niveau."""
    m = re.search(r"^## " + re.escape(title_start) + r".*?(?=^## |\Z)", text, re.S | re.M)
    return m.group(0) if m else ""


class ArchiveCoversCitedArticles(unittest.TestCase):
    def test_articles_archived(self):
        for art in ("3", "9", "16.1", "38", "46", "48", "49", "49.5", "54.1", "128.1",
                    "148", "183.10", "183.11", "226.1.2", "226.6", "226.8"):
            self.assertIn("### Art. " + art + "\n", ARCHIVE, art)


class Constraints(unittest.TestCase):
    def test_community_interest(self):
        cic = C.get("communityInterest") or {}
        self.assertTrue(cic.get("allowed"))
        self.assertEqual(cic.get("acronym"), "CIC")
        self.assertTrue(cic.get("requiresCollectivityClause"))
        self.assertTrue(cic.get("forcesNonProfit"))
        self.assertIn("16.1", cic.get("ref", ""))

    def test_non_profit_and_support_patronage(self):
        np_ = C.get("nonProfit") or {}
        self.assertTrue(np_.get("forbidsPatronage") and np_.get("forbidsPreferredShareInterest"))
        self.assertIn("148", np_.get("ref", ""))
        self.assertIn("226.8", (C.get("supportPatronageForbidden") or {}).get("ref", ""))

    def test_solidarity_groups_and_third(self):
        g = C.get("solidarityGroups") or {}
        self.assertEqual(sorted(g.get("userSubgroups", [])), ["consumer", "producer"])
        self.assertTrue(g.get("eachGroupElectsDirector"))
        m = C.get("supportBoardMax") or {}
        self.assertEqual(m.get("fraction"), "1/3")
        self.assertEqual(m.get("rounding"), "floor")
        self.assertIn("226.6", m.get("ref", ""))

    def test_liquidation_recipients(self):
        liq = C.get("liquidation") or {}
        self.assertIn("CQCM", liq.get("defaultRecipient", ""))
        allowed = re.compile(liq["allowedPattern"], re.I)
        forbidden = re.compile(liq["forbiddenPattern"], re.I)
        self.assertTrue(forbidden.search("un organisme sans but lucratif de même mission"))
        self.assertTrue(forbidden.search("autre coopérative ou organisme à finalité comparable"))
        self.assertFalse(forbidden.search("une coopérative, une fédération, une confédération ou le CQCM"))
        self.assertTrue(allowed.search("au Conseil québécois de la coopération et de la mutualité"))

    def test_mediation_operations_preferred(self):
        self.assertEqual((C.get("mediationBylaw") or {}).get("deadlineMonthsAfterIncorporation"), 12)
        self.assertEqual((C.get("memberOperations") or {}).get("minPercent"), 50)
        ps = C.get("preferredShares") or {}
        self.assertEqual(ps.get("minYearsBeforeRedemption"), 3)
        self.assertTrue(ps.get("requiresBylaw") and ps.get("noMeetingOrVotingRights"))

    def test_legal_minimums_articles(self):
        lm = FORM["legal_minimums"]
        self.assertEqual(lm["founding_members_min"], {"value": 5, "article": "Art. 7"})
        self.assertEqual(lm["solidarity_min_member_classes"]["value"], 2)
        self.assertEqual(lm["solidarity_support_founders_minority"]["article"], "Art. 226.1.2")


class StatutsType(unittest.TestCase):
    def test_cic_clause_and_name(self):
        self.assertIn("dans l'intérêt de la collectivité suivante", STATUTS)
        self.assertIn("art. 16.1", STATUTS)
        self.assertRegex(STATUTS, r"Sans l'article 3\.1, le nom ne peut pas contenir « CIC »")

    def test_patronage_options(self):
        art10 = article(STATUTS, "Article 10 —")
        self.assertIn("Option B — Coopérative sans but lucratif", art10)
        self.assertIn("s'interdit d'attribuer une ristourne et de verser un intérêt", art10)
        self.assertIn("obligatoire si l'article 3.1 (CIC) est retenu", art10)
        self.assertIn("226.8", art10)
        self.assertNotIn("art. 226.1)", art10)

    def test_support_patronage_cites_226_8(self):
        for name, text in (("statuts", STATUTS), ("reglement", REGL), ("reference", REF)):
            for line in text.splitlines():
                if re.search(r"soutien.*(n'ont pas droit|aucune ristourne|ne peut être attribuée)", line, re.I):
                    self.assertNotRegex(line, r"\(Art\. 226\.1\)\s*\|?$", name)
            self.assertIn("226.8", text, name)

    def test_groups_and_third(self):
        art8 = article(STATUTS, "Article 8 —")
        self.assertIn("utilisateurs producteurs, utilisateurs consommateurs, travailleurs et membres de soutien", art8)
        self.assertIn("élit au moins un administrateur", art8)
        self.assertIn("article 81.1", art8)
        self.assertIn("comité exécutif", art8)

    def test_liquidation(self):
        self.assertNotIn("organisme sans but lucratif de même mission", STATUTS)
        art12 = article(STATUTS, "Article 12 —")
        self.assertIn("solde de l'actif", art12)
        self.assertIn("Conseil québécois de la coopération et de la mutualité", art12)
        self.assertIn("183.10", art12)

    def test_mediation_operations_preferred(self):
        self.assertIn("dans l'année qui suit sa constitution", STATUTS)
        self.assertIn("128.1", STATUTS)
        art7 = article(STATUTS, "Article 7 —")
        self.assertIn("si un règlement l'y autorise", art7)
        self.assertIn("trois ans", art7)
        self.assertIn("49.5", art7)

    def test_share_redemption_not_promised(self):
        self.assertNotIn("dans un délai d'au plus 3 ans", STATUTS)
        self.assertIn("sous réserve de l'article 38", STATUTS)
        self.assertNotIn("valeur nominale, 3 ans, 10 %/an", CONC)


class Reglement(unittest.TestCase):
    def test_mediation_modalities(self):
        self.assertNotIn("conformément aux modalités prévues par la loi", REGL)
        for word in ("Champ", "Choix de la personne médiatrice", "Coûts", "Confidentialité", "24 février 2027"):
            self.assertIn(word, REGL)

    def test_groups_table(self):
        self.assertIn("| Utilisateurs producteurs |", REGL)
        self.assertIn("| Utilisateurs consommateurs |", REGL)

    def test_patronage_and_operations(self):
        self.assertIn("n'attribue aucune ristourne", REGL)
        self.assertIn("Opérations avec les membres", REGL)

    def test_reference_no_mandatory_patronage(self):
        self.assertNotIn("Les statuts de la coopérative doivent prévoir les modalités d'attribution des ristournes", REF)
        self.assertIn("art. 148 al. 2", REF)


if __name__ == "__main__":
    unittest.main()
