# Conformité linguistique : Québec (QC)

**Juridiction :** Canada > Québec
**Loi applicable :** Charte de la langue française (RLRQ, c. C-11)
**Organisme de surveillance :** Office québécois de la langue française (OQLF)
**Source de vérité :** [Charte de la langue française (c. C-11)](https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11)
**Dernière vérification manuelle :** 2026-04-12

---

## 1. Objet

Ce document explique comment la Charte de la langue française s'applique à une coopérative opérant au Québec qui adopte Mutua, un cadre rédigé en anglais.

Le français est la seule langue officielle et la langue commune du Québec. Toute organisation y exerçant des activités est tenue de respecter cette réalité. Ce document fournit le contexte interprétatif; les obligations détaillées (registre structuré et liste complète) se trouvent dans [`LANGUAGE_COMPLIANCE_BOT.md`](./LANGUAGE_COMPLIANCE_BOT.md).

> **Surveillance automatisée :** Ce document est couplé à [`LANGUAGE_COMPLIANCE_BOT.md`](./LANGUAGE_COMPLIANCE_BOT.md), le fichier de configuration du bot de conformité linguistique. Ce bot surveille la Charte de la langue française et génère automatiquement un RFC dans `RFC/` lorsqu'un changement législatif est détecté. Consulter ce fichier pour le registre complet des obligations et les paramètres de surveillance.

---

## 2. Tension fondamentale

Mutua est un standard international rédigé en anglais. La Charte de la langue française exige que les documents corporatifs, les communications aux membres et les relations de travail soient en français. Ces deux réalités coexistent selon le principe suivant :

- La version **anglaise** des documents Mutua est la version de référence du **standard international**.
- La version **française** est la version de référence pour toute **implémentation au Québec**.
- En cas de divergence, la **version française prévaut** pour l'application locale.

---

## 3. Documents Mutua — Exigences de traduction

### 3.1 Traduction obligatoire

Les documents suivants doivent exister en français parce qu'ils constituent des documents corporatifs ou d'adhésion au sens de la loi :

- **Constitutional Charter** — Présentée aux membres à l'adhésion.
- **Règlement de régie interne** — Document corporatif. Le modèle dans `CA/QC/` est déjà en français.
- **Statuts constitutifs** — Document corporatif. Le modèle dans `CA/QC/` est déjà en français.

### 3.2 Traduction recommandée

Les documents suivants sont utilisés directement par les membres dans le cadre de la gouvernance opérationnelle. Leur disponibilité en français est fortement recommandée :

- MISSION_AND_PRINCIPLES.md
- GOVERNANCE_FRAMEWORK.md
- DECISION_PROCESS.md
- ROLES.md
- CONTRIBUTION_GUIDELINES.md
- RFC_TEMPLATE.md

### 3.3 Traduction non requise

- **LICENSING.md (Mutua multi-license)** — Licence internationale. La version anglaise fait foi.

---

## 4. Francisation selon la taille de l'organisation

La Charte impose des obligations progressives selon le nombre de personnes employées :

- **Toute taille** — Obligations de base : langue du travail, communications aux membres, documents corporatifs en français. Voir le registre dans [`LANGUAGE_COMPLIANCE_BOT.md`](./LANGUAGE_COMPLIANCE_BOT.md) pour le détail.
- **25 à 49 personnes** — Inscription obligatoire auprès de l'OQLF et engagement dans une démarche de francisation (depuis le 1ᵉʳ juin 2025). *(Réf. : art. 139)*
- **50 personnes ou plus** — Programme de francisation complet : analyse linguistique, programme, comité de francisation (moitié de représentants des travailleurs). *(Réf. : art. 136, 139, 140)*

---

## 5. Dénomination

Le nom de la coopérative doit être en français. Si un nom dans une autre langue est utilisé (contexte international), le nom français doit figurer de façon au moins aussi évidente. Le nom doit comporter l'expression « coopérative de solidarité » ou « coop de solidarité ».

*(Réf. : C-11, art. 63–68; C-67.2, art. 16, 226.2)*

---

## 6. Terminologie

Un lexique de correspondance entre les termes anglais de Mutua et leurs équivalents français est maintenu dans [LEXIQUE.md](./LEXIQUE.md). Ce lexique est annexable au règlement de régie interne et réutilisable par les outils de génération de documents.

---

## 7. Références

- [Charte de la langue française (RLRQ, c. C-11)](https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11)
- [OQLF — Obligations des entreprises](https://www.oqlf.gouv.qc.ca/francisation/entreprises/)
- [Changements législatifs — OQLF](https://www.oqlf.gouv.qc.ca/charte/changementslegislatifs/)
- [Modernisation de la Charte (Québec.ca)](https://www.quebec.ca/gouvernement/politiques-orientations/langue-francaise/modernisation-charte-langue-francaise)
- [Grand dictionnaire terminologique (OQLF)](https://vitrinelinguistique.oqlf.gouv.qc.ca/index.php?menu=bdi&ss_menu=bdi_gdt)

---

*Ce document fait partie du module juridictionnel Québec de Mutua (`03_JURISDICTIONS/CA/QC/`). Il est maintenu sous le régime de licences Mutua ([LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md)).*
