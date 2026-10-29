# LANGUAGE_COMPLIANCE_BOT — Québec (QC)

**jurisdiction:** CA/QC
**law:** Charte de la langue française (RLRQ, c. C-11)
**authority:** Office québécois de la langue française (OQLF)
**source_url:** https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11
**last_verified:** non vérifiée
**law_version:** Incluant modifications en vigueur au 2025-06-01
**schema_version:** 1.0

---

## Schema

| field | type | description |
|---|---|---|
| `id` | string | Identifiant unique : `OBL-{jurisdiction}-LNG-{number}` |
| `article` | string | Article(s) de la loi |
| `domain` | enum | `labour` / `commerce` / `corporate` / `francisation` |
| `threshold` | integer | Nombre minimum de personnes employées (`0` = toute taille) |
| `obligation` | string | Description de l'obligation |
| `coopOS_impact` | string | Document ou processus Mutua affecté |
| `status` | enum | `compliant` / `action_required` / `not_applicable` |
| `notes` | string | Précisions |

---

## Registry — Domain: labour

| id | article | domain | threshold | obligation | coopOS_impact | status | notes |
|---|---|---|---|---|---|---|---|
| OBL-QC-LNG-001 | 4, 41 | labour | 0 | Tout travailleur a le droit d'exercer ses activités en français. | Membres travailleurs | action_required | Dès le premier employé. |
| OBL-QC-LNG-002 | 41.1 | labour | 0 | Communications écrites au personnel en français. Version autre langue permise si français au moins équivalent. | Communications internes | action_required | Courriels, mémos, directives. |
| OBL-QC-LNG-003 | 41.2 | labour | 0 | Contrats de travail, formulaires d'embauche, documents de conditions de travail et de formation en français. | CONTRIBUTION_GUIDELINES, contrats membres travailleurs | action_required | Bilingue permis si français au moins équivalent. |
| OBL-QC-LNG-004 | 41.3 | labour | 0 | Offres d'emploi et de promotion rédigées et diffusées en français. | Recrutement de Contributeurs | action_required | |
| OBL-QC-LNG-005 | 46 | labour | 0 | Interdiction d'exiger une autre langue que le français sauf nécessité démontrée et moyens raisonnables pris pour l'éviter. | Critères d'admission des membres | action_required | Présomption contre l'employeur (art. 46). |
| OBL-QC-LNG-006 | 45 | labour | 0 | Interdiction de sanctionner un membre du personnel pour la seule raison qu'il ne parle que français. | Processus de révocation, code de conduite | action_required | Congédiement, rétrogradation, déplacement. |

## Registry — Domain: commerce

| id | article | domain | threshold | obligation | coopOS_impact | status | notes |
|---|---|---|---|---|---|---|---|
| OBL-QC-LNG-010 | 5 | commerce | 0 | Tout consommateur a le droit d'être informé et servi en français. | Services aux membres utilisateurs | action_required | |
| OBL-QC-LNG-011 | 21, 40.1 | commerce | 0 | Communications avec les membres en français. Avis de convocation, PV et contrats en français. | DECISION_PROCESS, assemblées | action_required | |
| OBL-QC-LNG-012 | 51 | commerce | 0 | Factures, bons de commande, reçus et quittances en français. Autre langue permise si français au moins aussi évident. | Opérations financières | action_required | |
| OBL-QC-LNG-013 | 51.1 | commerce | 0 | Affichage public et publicité commerciale en français avec nette prédominance. | Communications externes | action_required | Définition précisée par règlement (2025). |
| OBL-QC-LNG-014 | 51 | commerce | 0 | Publications sur les médias sociaux de l'entreprise en français. | Communications externes | action_required | Application de l'art. 51. |

## Registry — Domain: corporate

| id | article | domain | threshold | obligation | coopOS_impact | status | notes |
|---|---|---|---|---|---|---|---|
| OBL-QC-LNG-020 | 21 | corporate | 0 | Statuts constitutifs en français. | STATUTS_TYPE.md | compliant | Modèle CA/QC déjà en français. |
| OBL-QC-LNG-021 | 21 | corporate | 0 | Règlement de régie interne disponible en français. | REGLEMENT_REGIE_INTERNE.md | compliant | Modèle CA/QC déjà en français. |
| OBL-QC-LNG-022 | 21 | corporate | 0 | Procès-verbaux d'assemblées en français. | Governance log | action_required | |
| OBL-QC-LNG-023 | 21 | corporate | 0 | Avis de convocation en français. | MEETING_PROTOCOL | action_required | |
| OBL-QC-LNG-024 | — | corporate | 0 | Constitutional Charter disponible en français (document d'adhésion). | CONSTITUTIONAL_CHARTER.md | action_required | Traduction requise pour implémentation QC. |
| OBL-QC-LNG-025 | 63–68 | corporate | 0 | Nom de la coopérative en français. Expression « coopérative de solidarité » obligatoire. | Dénomination | action_required | Réf. aussi C-67.2, art. 16, 226.2. |

## Registry — Domain: francisation

| id | article | domain | threshold | obligation | coopOS_impact | status | notes |
|---|---|---|---|---|---|---|---|
| OBL-QC-LNG-030 | 139 | francisation | 25 | Inscription auprès de l'OQLF. Démarche de francisation. | Organisation | not_applicable | Si 25+ personnes pendant 6 mois. En vigueur 2025-06-01. |
| OBL-QC-LNG-031 | 136, 139, 140 | francisation | 50 | Programme de francisation complet. Analyse linguistique. Comité de francisation (50 % travailleurs). | Organisation | not_applicable | Si 50+ personnes pendant 6 mois. |
| OBL-QC-LNG-032 | 139 | francisation | 100 | Comité de francisation d'au moins 6 personnes. | Organisation | not_applicable | Si 100+ personnes. |

---

## Bot protocol

```yaml
source: https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11
scan_target: articles referenced in column 'article' above
frequency: weekly
on_change_detected:
  action: generate RFC
  destination: 03_JURISDICTIONS/CA/QC/RFC/
  template: 04_RFC/RFC_TEMPLATE.md
  fields:
    affected_obligations: list of OBL-QC-LNG-XXX ids where article changed
    change_type: amendment | repeal | new_provision
status_review:
  trigger: organization_size_change
  fields_to_update: all entries where threshold > 0
  reviewer: Domain Maintainer (Legal)
```

---

*Standardized bot-parseable file for Mutua. Jurisdiction: CA/QC. Maintained under Mutua licensing ([LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md)).*

> **Human-readable counterpart:** The governance document for language compliance is [`CONFORMITE_LINGUISTIQUE.md`](./CONFORMITE_LINGUISTIQUE.md). That file contains the interpretive narrative in French; this file contains the machine-readable obligation registry and bot configuration used by `language_compliance_bot.py`.
