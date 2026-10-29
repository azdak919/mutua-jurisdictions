# Concordance Mutua ↔ Co-operative Corporations Act (Ontario)

**Jurisdiction :** Canada > Ontario
**Version :** 1.0
**Status :** Initial (added via bot system)
**Maintainer :** Mutua Automation

> **Objectif :** Ce document établit la correspondance formelle entre les concepts de Mutua et les structures juridiques imposées par la Co-operative Corporations Act (RSO 1990, c C.35). Il sert de clé de traduction entre le cadre universel et l'implémentation légale ontarienne.

> **Surveillance automatisée :** Ce document est couplé à la configuration du bot de concordance dans `REF/BLUEPRINT.json`. Le bot surveille la loi ontarienne et génère automatiquement un RFC lorsqu'un changement législatif est détecté.

> **Note linguistique :** Les termes juridiques sont présentés en anglais (langue principale). Les termes Mutua sont en anglais, conformément au reste du système. La French Language Services Act s'applique pour les services désignés.

## 1. Correspondance des rôles

| Rôle Mutua | Équivalent légal (Ontario Act) | Notes d'implémentation |
|---|---|---|
| **Lead Maintainer** | President of the board / Chair | Le Lead Maintainer exerce son autorité dans le cadre opérationnel Mutua. Le président du CA exerce l'autorité légale. Le CA conserve les pouvoirs (s. 74-80). |
| **Domain Maintainer** | Director / Officer | Chaque Domain Maintainer correspond à un administrateur siégeant au CA ou responsable de comité. L'autorité décisionnelle sur les affaires courantes du domaine est déléguée par le CA. |
| **Contributor** | Member | Tout Contributor actif doit être membre au sens de la loi (s. 1), usager des services. |
| **Member (Charter)** | Member | L'acceptation de la Constitutional Charter Mutua ne se substitue pas à l'adhésion formelle selon les statuts. |

## 2. Correspondance des processus

| Processus Mutua | Équivalent légal | Notes |
|---|---|---|
| 72-hour cooling-off | Aucun équivalent légal direct | La loi n'impose pas de délai de réflexion. Le protocole de 72 heures est un ajout Mutua, pleinement compatible avec la loi. Il s'inscrit dans le règlement de régie interne comme procédure interne. |
| Evidence-based decisions | Directors' duties (s. 74) | Les décisions doivent être dans l'intérêt de la coopérative ; la documentation supporte la conformité. |
| Institutional neutrality | Not specified ; politique interne | Le principe Mutua s'applique comme règle interne. |

## 3. Cas particuliers — Catégories de membres

Dans le cas d'une coopérative, les catégories légales de membres doivent être croisées avec les rôles Mutua (adapter selon le type de coopérative : solidarity, worker, consumer, etc.).

| Catégorie légale | Rôle Mutua possible | Droit de vote |
|---|---|---|
| Membre utilisateur | Contributor, Domain Maintainer, Lead Maintainer | Oui |
| Membre travailleur | Contributor, Domain Maintainer, Lead Maintainer | Oui |
| Membre de soutien | Contributor (contribution financière ou expertise) | Oui |

**Points d'attention :**

- Un membre de soutien peut être Contributor au sens Mutua, mais doit être évalué au cas par cas.

- La coopérative doit comporter les catégories selon son type.

## 4. Correspondance des mécanismes économiques

| Mécanisme Mutua | Équivalent légal (Ontario Act) | Notes d'implémentation |
|---|---|---|
| Indivisible reserves (Core, §6) | Réserve requirements in by-laws (s. 25) | reserve funds are optional, set by by-law (s. 54) | 10% minimum (Mutua default) 
| Economic accountability (Core, §6) | Parts sociales obligatoires | Chaque membre doit détenir le nombre minimum de parts sociales prévu par règlement. |
| Nullité de la démutualization (Charter, §5) | Interdiction de continuation en société par actions | La loi a des règles pour dissolution ; alignement avec le CORE. |
| Surplus allocation | Affectation des trop-perçus/excédents | La loi encadre l'affectation via les règlements. |

## 5. Hiérarchie des normes

En cas de conflit entre Mutua et la loi ontarienne, la hiérarchie suivante s'applique :

1. **Co-operative Corporations Act (RSO 1990, c C.35)** — Prévaut toujours.

2. **Articles of incorporation** — Déposés, ils formalisent les choix fondamentaux.

3. **By-laws / Internal rules** — Adoptés par les membres, ils intègrent les processus Mutua.

4. **Mutua (CORE, Governance, Operations)** — Cadre opérationnel qui complète.

Le Mutua ne peut jamais être invoqué pour contourner une obligation légale. Il peut être plus exigeant que la loi, jamais moins.

## 6. Références croisées

| Document Mutua | Document juridique Ontario correspondant |
|---|---|
| `00_CORE/MISSION_AND_PRINCIPLES.md` | Articles of incorporation — Object of the co-operative |
| `00_CORE/CONSTITUTIONAL_CHARTER.md` | By-laws — Conditions of membership and code of conduct |
| `01_GOVERNANCE/GOVERNANCE_FRAMEWORK.md` | By-laws — Structure of governance and delegation of powers |
| `01_GOVERNANCE/ROLES.md` | By-laws — Functions of the board, committees, responsibilities |
| `01_GOVERNANCE/DECISION_PROCESS.md` | By-laws — Procedures of deliberation and voting |
| `01_GOVERNANCE/CONTRIBUTION_GUIDELINES.md` | By-laws — Rights and obligations of members |

*Ce document est une concordance initiale pour le module juridictionnel Ontario de Mutua. Il est maintenu sous l'autorité du project licensing.*

## Survival clauses: Mutua default vs law

| Clause | Mutua default | Law | Rule applied |
|---|---|---|---|
| Indivisible reserve | 10% of surplus, up to 50% of capital | reserve funds are optional, set by by-law (s. 54) | 10% minimum (Mutua default) |
| Asset lock, conversion at 3/4 | yes | the articles or by-laws may give the remaining property to co-operatives or charities (s. 162(2)(c)); imposed for a non-profit housing co-operative (s. 171.2) | written into the articles under s. 162(2)(c) |
| Share redemption | par value, 3 years, 10%/year, suspension | the law may set other deadlines or limits | the stricter rule |
| Annual meeting, training, disputes, conflicts of interest | see REGLEMENT_REGIE_INTERNE.md | legal deadlines if shorter | the stricter rule |

Research sources: `mutua-studio/docs/SOURCES-SURVIE.md`.

Article-by-article archive: [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md).
