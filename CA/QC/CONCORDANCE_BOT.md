# CONCORDANCE_BOT — Québec (QC)

**jurisdiction:** CA/QC
**law:** Loi sur les coopératives (RLRQ, c. C-67.2)
**source_url:** https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2
**last_verified:** 2026-05-04
**law_version:** Modifiée le 2026-02-24
**schema_version:** 1.0

---

## Schema — Roles

| field | type | description |
|---|---|---|
| `coopOS_role` | string | Rôle défini dans le COOP-OS |
| `legal_equivalent` | string | Fonction juridique correspondante (C-67.2) |
| `article` | string | Article(s) de la loi |
| `binding` | enum | `mandatory` (la loi impose) / `recommended` (COOP-OS recommande) |
| `notes` | string | Précisions d'implémentation |

## Registry — Roles

| coopOS_role | legal_equivalent | article | binding | notes |
|---|---|---|---|---|
| Lead Maintainer | Président du conseil d'administration | 89–96 | mandatory | Même personne dans la pratique. Le CA conserve les pouvoirs légaux. |
| Domain Maintainer | Administrateur / Responsable de comité | 80, 83, 91 | mandatory | Chaque Domain Maintainer correspond à un administrateur ou responsable de comité constitué par le CA. |
| Contributor | Membre de la coopérative | 4 par. 1, 51 | mandatory | Tout Contributor actif doit être membre (usager réel des services). |
| Member (Charter) | Membre / Membre auxiliaire | 51, 52 | mandatory | Acceptation de la Charter COOP-OS ne remplace pas l'adhésion formelle. |

---

## Schema — Processes

| field | type | description |
|---|---|---|
| `coopOS_process` | string | Processus défini dans le COOP-OS |
| `legal_equivalent` | string | Mécanisme juridique correspondant (C-67.2) |
| `article` | string | Article(s) de la loi |
| `relationship` | enum | `precedes` (COOP-OS en amont du légal) / `implements` (COOP-OS met en œuvre le légal) / `supplements` (COOP-OS ajoute sans équivalent légal) |
| `legal_override` | boolean | `true` si le mécanisme légal prévaut en cas de conflit |
| `notes` | string | Précisions d'implémentation |

## Registry — Processes

| coopOS_process | legal_equivalent | article | relationship | legal_override | notes |
|---|---|---|---|---|---|
| RFC (Request for Comments) | Proposition au CA ou à l'assemblée générale | 72, 93 | precedes | true | RFC mineur = proposition au CA. RFC majeur = résolution d'assemblée. |
| Consent-based decision | Résolution à la majorité des voix exprimées | 93 | precedes | true | Consentement COOP-OS en amont. Vote formel légal clôt la décision. |
| 72-hour cooling-off | Aucun équivalent légal | — | supplements | false | Ajout COOP-OS. Compatible avec la loi. Inscrit au RRI. |
| Progression (Contributor → Maintainer) | Élection des administrateurs par l'assemblée | 76 | precedes | true | COOP-OS recommande. Assemblée élit. |
| Revocation of authority | Destitution d'un administrateur par l'assemblée | 82 | precedes | true | COOP-OS déclenche et recommande. Assemblée exécute. |
| Mission Integrity Safeguard (unanimité + 30j) | Modification des statuts (2/3 voix, assemblée extraordinaire) | 3.8, 72 | precedes | true | Seuil COOP-OS plus exigeant. Filtre interne avant résolution statutaire. |

---

## Schema — Member categories (solidarity cooperative)

| field | type | description |
|---|---|---|
| `legal_category` | string | Catégorie de membre selon C-67.2 |
| `article` | string | Article(s) de la loi |
| `coopOS_roles_allowed` | string | Rôles COOP-OS accessibles |
| `patronage_eligible` | boolean | Droit à la ristourne |
| `vote_eligible` | boolean | Droit de vote en assemblée |
| `ca_limit` | string | Limite de représentation au CA |
| `notes` | string | Précisions |

## Registry — Member categories

| legal_category | article | coopOS_roles_allowed | patronage_eligible | vote_eligible | ca_limit | notes |
|---|---|---|---|---|---|---|
| Membre utilisateur | 226.1 | Contributor, Domain Maintainer, Lead Maintainer | true (prorata utilisation) | true | aucune | |
| Membre travailleur | 226.1 | Contributor, Domain Maintainer, Lead Maintainer | true (prorata rémunération) | true | aucune | |
| Membre de soutien | 226.1 | Contributor, Domain Maintainer (cas par cas) | false | true | max 1/3 du CA | Progression vers Lead Maintainer à évaluer au cas par cas. |

---

## Schema — Economic mechanisms

| field | type | description |
|---|---|---|
| `coopOS_mechanism` | string | Mécanisme économique COOP-OS |
| `legal_equivalent` | string | Mécanisme juridique correspondant |
| `article` | string | Article(s) de la loi |
| `alignment` | enum | `aligned` / `coopOS_stricter` / `friction` |
| `parameters` | string | Seuils ou paramètres imposés par la loi |
| `notes` | string | Précisions |

## Registry — Economic mechanisms

| coopOS_mechanism | legal_equivalent | article | alignment | parameters | notes |
|---|---|---|---|---|---|
| Indivisible reserves (Core §6) | Réserve générale | 146, 149 | coopOS_stricter | Min 10 % excédents + 10 % additionnel tant que avoir < 40 % dettes. Impartageable. | COOP-OS pose le principe. Loi fixe les paramètres chiffrés. |
| Economic accountability (Core §6) | Parts sociales obligatoires | 38.3, 40 | aligned | Nombre minimum de parts fixé par règlement. | COOP-OS peut exiger davantage via le RRI. |
| Nullité de la démutualization (Charter §5) | Interdiction de continuation en société par actions | 188, 257+ | aligned | Réserve remise au mouvement coopératif en cas de liquidation. | Alignement complet. COOP-OS plus strict (nullité ab initio). |
| Surplus allocation | Affectation des trop-perçus/excédents | 4 par. 5, 143–146 | friction | Ristournes au prorata des opérations. Part non-membres → réserve obligatoire. | COOP-OS ne traite pas explicitement des ristournes. Loi comble. |

---

## Schema — Norm hierarchy

| field | type | description |
|---|---|---|
| `level` | integer | Rang (1 = plus élevé) |
| `norm` | string | Source normative |
| `description` | string | Rôle dans la hiérarchie |
| `override_rule` | string | Règle en cas de conflit |

## Registry — Norm hierarchy

| level | norm | description | override_rule |
|---|---|---|---|
| 1 | Loi sur les coopératives (C-67.2) | Loi applicable. | Prévaut toujours. |
| 2 | Statuts constitutifs | Choix fondamentaux de la coopérative. | Prévaut sur RRI et COOP-OS. |
| 3 | Règlement de régie interne | Règles de fonctionnement. Intègre les processus COOP-OS. | Prévaut sur COOP-OS seul. |
| 4 | COOP-OS (CORE, Governance, Operations) | Cadre opérationnel. | Peut être plus exigeant que la loi, jamais moins. |

---

## Bot protocol

```yaml
source: https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2
scan_target: articles referenced in column 'article' across all registries
frequency: weekly
on_change_detected:
  action: generate RFC
  destination: 03_JURISDICTIONS/CA/QC/RFC/
  template: 04_RFC/RFC_TEMPLATE.md
  fields:
    affected_registries: [roles, processes, member_categories, economic_mechanisms]
    affected_entries: list of entries where article changed
    change_type: amendment | repeal | new_provision
alignment_review:
  trigger: on_change_detected OR quarterly
  check: verify 'alignment' and 'relationship' fields still accurate
  reviewer: Domain Maintainer (Legal)
```

---

*Standardized bot-parseable file for the Cooperative OS. Jurisdiction: CA/QC. Maintained under [COSL-1.0](../../../LICENSE.md).*

> **Human-readable counterpart:** The governance document for law monitoring is [`CONCORDANCE.md`](./CONCORDANCE.md). That file contains the human-readable concordance narrative; this file contains the machine-readable registries and bot configuration used by `concordance_bot.py`.
