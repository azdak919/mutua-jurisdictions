# Invite IA — Génération de documents pour une coopérative au Québec

**Juridiction :** CA/QC — Québec, Canada
**Cadre :** COOP-OS `v1.0-beta_CA-QC`
**Langue principale :** Français (conformité CLF)

---

## À propos de ce document

Ce fichier contient une **invite prête à l'emploi** que vous pouvez copier-coller dans un assistant IA (Claude, ChatGPT, Mistral, etc.) pour obtenir de l'aide afin de :

- générer les documents fondateurs de votre coopérative (statuts, règlement de régie interne) ;
- adapter les modèles COOP-OS à votre situation spécifique ;
- comprendre vos obligations légales en vertu de la Loi sur les coopératives et de la Charte de la langue française ;
- suivre les changements législatifs suggérés dans le dossier `RFC/`.

---

## Invite de base — Générer les documents fondateurs

Copiez l'invite ci-dessous et remplissez les champs entre `[crochets]` :

```
Tu es un assistant spécialisé en gouvernance coopérative au Québec. 
J'adopte le cadre COOP-OS (Cooperative Operating System) version v1.0-beta_CA-QC 
pour constituer une coopérative de solidarité en vertu de la Loi sur les 
coopératives du Québec (RLRQ, c. C-67.2).

Voici les informations sur ma coopérative :
- Nom : [NOM DE LA COOPÉRATIVE] coopérative de solidarité
- Siège social : [VILLE, QC]
- Objet principal : [DESCRIPTION DE L'ACTIVITÉ]
- Catégories de membres : [ex. membres travailleurs et membres de soutien]
- Nombre de membres fondateurs : [NOMBRE]
- Valeur d'une part sociale : [MONTANT EN $]
- Nombre minimum de parts par membre : [NOMBRE]

En te basant sur les modèles COOP-OS (`STATUTS_TYPE.md` et 
`REGLEMENT_REGIE_INTERNE.md` du module CA/QC), génère :

1. Une version complétée des **statuts constitutifs** à soumettre au 
   Registraire des entreprises du Québec.
2. Une version complétée du **règlement de régie interne** intégrant 
   les processus COOP-OS (RFC, protocole de 72 heures, consentement).

Respecte les contraintes suivantes :
- Tous les documents doivent être en français (art. 21, Charte de la langue 
  française, RLRQ, c. C-11).
- Les termes COOP-OS doivent être traduits selon le LEXIQUE.md du module CA/QC.
- Le règlement doit intégrer la hiérarchie des normes : loi > statuts > RRI > COOP-OS.
- Signale tout champ qui nécessite une décision de ma part avec [À DÉCIDER].
- Identifie les articles légaux pertinents pour chaque disposition.
```

---

## Invite — Révision suite à un RFC

Quand un RFC est généré dans `03_JURISDICTIONS/CA/QC/RFC/` par un bot (changement législatif détecté), utilisez cette invite :

```
Tu es un assistant spécialisé en droit coopératif québécois et en gouvernance COOP-OS.

Voici un RFC généré automatiquement par le bot de concordance COOP-OS suite à 
un changement détecté dans la Loi sur les coopératives (RLRQ, c. C-67.2) :

[COLLER ICI LE CONTENU DU FICHIER RFC]

Ma coopérative utilise le cadre COOP-OS v1.0-beta_CA-QC. 

Analyse ce RFC et dis-moi :
1. Quels articles de ma Loi sur les coopératives ont changé ?
2. Quels documents de ma coopérative doivent être mis à jour 
   (statuts, RRI, procédures internes) ?
3. Quelle est la priorité de chaque modification (urgente / recommandée / optionnelle) ?
4. Propose une version révisée des passages concernés dans mes documents.
```

---

## Invite — Vérification de conformité linguistique

```
Tu es un expert en conformité avec la Charte de la langue française (CLF, 
RLRQ, c. C-11) pour les coopératives québécoises.

Ma coopérative compte actuellement [NOMBRE] personnes (membres travailleurs + 
membres de soutien actifs).

Voici mon [statuts / règlement de régie interne / communication interne] :

[COLLER ICI LE DOCUMENT]

En te basant sur les obligations du module COOP-OS CA/QC 
(`CONFORMITE_LINGUISTIQUE.md` et le registre `LANGUAGE_COMPLIANCE_BOT.md`), 
identifie :
1. Les passages non conformes à la CLF.
2. Les obligations de francisation applicables à ma taille d'organisation.
3. Les modifications recommandées, avec les articles légaux correspondants.
```

---

## Références utiles

| Document | Description |
|---|---|
| [`STATUTS_TYPE.md`](../STATUTS_TYPE.md) | Modèle de statuts constitutifs |
| [`REGLEMENT_REGIE_INTERNE.md`](../REGLEMENT_REGIE_INTERNE.md) | Modèle de règlement de régie interne |
| [`CONCORDANCE.md`](../CONCORDANCE.md) | Correspondance COOP-OS ↔ Loi C-67.2 |
| [`CONFORMITE_LINGUISTIQUE.md`](../CONFORMITE_LINGUISTIQUE.md) | Obligations linguistiques (CLF) |
| [`LEXIQUE.md`](../LEXIQUE.md) | Équivalents français des termes COOP-OS |
| [`REFERENCE_LEGALE.md`](../REFERENCE_LEGALE.md) | Articles de loi de référence |
| [`../RFC/`](../RFC/) | RFCs générés par les bots (changements législatifs) |
| [`BLUEPRINT.json`](./BLUEPRINT.json) | Métadonnées machine de la juridiction |

---

*Ce document fait partie du module juridictionnel CA/QC du Cooperative OS.
Maintenu sous l'autorité du [COSL-1.0](../../../../LICENSE.md).*
