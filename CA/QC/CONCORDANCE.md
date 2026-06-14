# Correspondance COOP-OS ↔ Loi sur les coopératives (C-67.2)

**Juridiction :** Canada > Québec
**Version :** 1.0
**Statut :** Draft
**Maintainer :** Charles Tison

> **Objectif :** Ce document établit la correspondance formelle entre les concepts du Cooperative OS et les structures juridiques imposées par la Loi sur les coopératives du Québec (RLRQ, c. C-67.2). Il sert de clé de traduction entre le cadre universel et l'implémentation légale québécoise.

> **Surveillance automatisée :** Ce document est couplé à [`CONCORDANCE_BOT.md`](./CONCORDANCE_BOT.md), le fichier de configuration du bot de concordance. Ce bot (titre en anglais, format machine) surveille la Loi sur les coopératives et génère automatiquement un RFC dans `RFC/` lorsqu'un changement législatif est détecté. Les registres détaillés (rôles, processus, catégories de membres, mécanismes économiques) sont maintenus dans ce fichier bot.

> **Note linguistique :** Les termes juridiques québécois sont présentés en français. Les termes COOP-OS sont en anglais, conformément au reste du système.

---

## 1. Correspondance des rôles

| Rôle COOP-OS | Équivalent légal (C-67.2) | Notes d'implémentation |
|---|---|---|
| **Lead Maintainer** | Président du conseil d'administration | Le Lead Maintainer exerce son autorité dans le cadre opérationnel COOP-OS. Le président du CA exerce l'autorité légale. Dans la pratique, ces deux fonctions sont occupées par la même personne. Le CA conserve les pouvoirs que la loi lui confère (art. 89–96). |
| **Domain Maintainer** | Administrateur / Responsable de comité | Chaque Domain Maintainer correspond à un administrateur siégeant au CA ou à un responsable de comité formellement constitué par le CA. L'autorité décisionnelle sur les affaires courantes du domaine est déléguée par le CA (art. 91). |
| **Contributor** | Membre de la coopérative | Tout Contributor actif doit être membre au sens de la loi, c'est-à-dire usager réel des services de la coopérative (art. 4, par. 1). Voir Section 3 pour les cas particuliers. |
| **Member (Charter)** | Membre / Membre auxiliaire | L'acceptation de la Constitutional Charter COOP-OS ne se substitue pas à l'adhésion formelle à la coopérative selon les modalités prévues par les statuts et règlements (art. 51). |

---

## 2. Correspondance des processus

| Processus COOP-OS | Équivalent légal (C-67.2) | Notes d'implémentation |
|---|---|---|
| **RFC (Request for Comments)** | Proposition soumise au CA ou à l'assemblée générale | Un RFC mineur correspond à une proposition traitée par le CA. Un RFC majeur (modification du CORE) correspond à une résolution d'assemblée générale, soumise aux règles de majorité applicables (art. 72, 93). |
| **Consent-based decision** | Résolution adoptée à la majorité | La loi impose la majorité des voix exprimées comme seuil par défaut (art. 93). Le modèle de consentement COOP-OS (absence d'objection fondée) peut être utilisé comme processus délibératif en amont, mais le vote formel selon la loi doit clore toute décision statutaire. |
| **72-hour cooling-off** | Aucun équivalent légal direct | La loi n'impose pas de délai de réflexion. Le protocole de 72 heures est un ajout COOP-OS, pleinement compatible avec la loi. Il s'inscrit dans le règlement de régie interne (RRI) comme procédure interne. |
| **Progression (Contributor → Maintainer)** | Élection des administrateurs par l'assemblée générale | La progression COOP-OS opère comme un processus de sélection et de recommandation. Toutefois, la nomination formelle des administrateurs passe par un vote en assemblée générale (art. 76). Le parrainage par un Maintainer et la revue par les pairs précèdent et informent ce vote, sans le remplacer. |
| **Revocation of authority** | Destitution d'un administrateur | Un administrateur peut être destitué par résolution de l'assemblée générale (art. 82). Le processus de révocation COOP-OS (GOVERNANCE_FRAMEWORK, §5) opère comme déclencheur et recommandation; l'assemblée générale exécute la décision finale. |
| **Mission Integrity Safeguard (unanimité + 30 jours)** | Modification des statuts | La modification des statuts requiert une résolution adoptée par les 2/3 des voix exprimées en assemblée extraordinaire (art. 3.8, 72). Le seuil COOP-OS (unanimité des Maintainers) est plus exigeant et s'applique comme filtre interne avant la résolution statutaire. |

---

## 3. Cas particuliers — Catégories de membres

Dans le cas d'une **coopérative de solidarité** (art. 226.1+), les catégories légales de membres doivent être croisées avec les rôles COOP-OS :

| Catégorie légale | Rôle COOP-OS possible | Droit à la ristourne | Droit de vote |
|---|---|---|---|
| **Membre utilisateur** | Contributor, Domain Maintainer, Lead Maintainer | Oui, au prorata de l'utilisation | Oui |
| **Membre travailleur** | Contributor, Domain Maintainer, Lead Maintainer | Oui, au prorata de la rémunération | Oui |
| **Membre de soutien** | Contributor (contribution financière ou expertise) | Non | Oui |

**Points d'attention :**

- Un membre de soutien peut être Contributor au sens COOP-OS (ex. : apport de capital, expertise juridique), mais n'a pas droit à la ristourne. La contribution financière (CONTRIBUTION_GUIDELINES, §2.3) ne génère pas de ristourne dans cette catégorie.
- La progression d'un membre de soutien vers Domain Maintainer ou Lead Maintainer est possible selon le CORE, mais doit être évaluée au cas par cas en regard des implications légales (un membre de soutien siégeant au CA est soumis aux mêmes obligations fiduciaires qu'un autre administrateur).
- Une coopérative de solidarité doit comporter au minimum deux des trois catégories de membres.

---

## 4. Correspondance des mécanismes économiques

| Mécanisme COOP-OS | Équivalent légal (C-67.2) | Notes d'implémentation |
|---|---|---|
| **Indivisible reserves (Core, §6)** | Réserve générale | La réserve générale est obligatoire et impartageable (art. 149). Minimum 10 % des excédents affectés à la réserve; 10 % additionnel affecté à la réserve ou en ristournes sous forme de parts, tant que l'avoir < 40 % des dettes (art. 146). |
| **Economic accountability (Core, §6)** | Parts sociales obligatoires | Chaque membre doit détenir le nombre minimum de parts sociales prévu par règlement (art. 38.3). Le CORE peut exiger un engagement supérieur via le RRI, tant que le plancher légal est respecté. |
| **Nullité de la démutualization (Charter, §5)** | Interdiction de continuation en société par actions | La loi ne prévoit aucun mécanisme volontaire de continuation en société par actions (art. 188, 257+). En cas de liquidation, la réserve est remise au mouvement coopératif, pas aux membres. Alignement complet avec le CORE. |
| **Surplus allocation** | Affectation des trop-perçus/excédents | La loi encadre l'affectation : réserve d'abord, puis ristournes au prorata des opérations (art. 143–146). La portion des excédents provenant d'opérations avec des non-membres va obligatoirement à la réserve. |

---

## 5. Hiérarchie des normes

En cas de conflit entre le Cooperative OS et la loi québécoise, la hiérarchie suivante s'applique :

1. **Loi sur les coopératives (C-67.2)** — Prévaut toujours. Aucune disposition COOP-OS ne peut contredire la loi.
2. **Statuts constitutifs** — Déposés auprès du ministère, ils formalisent les choix fondamentaux de la coopérative.
3. **Règlement de régie interne (RRI)** — Adopté par l'assemblée générale, il intègre les processus COOP-OS (cooling-off, consentement, progression) comme procédures internes.
4. **COOP-OS (CORE, Governance, Operations)** — Cadre opérationnel qui complète et structure l'application des trois niveaux précédents.

Le COOP-OS ne peut jamais être invoqué pour contourner une obligation légale. Il peut être plus exigeant que la loi (ex. : unanimité vs. 2/3), jamais moins.

---

## 6. Références croisées

| Document COOP-OS | Document juridique QC correspondant |
|---|---|
| `00_CORE/MISSION_AND_PRINCIPLES.md` | Statuts constitutifs — Objet de la coopérative |
| `00_CORE/CONSTITUTIONAL_CHARTER.md` | Règlement de régie interne — Conditions d'adhésion et code de conduite |
| `01_GOVERNANCE/GOVERNANCE_FRAMEWORK.md` | RRI — Structure de gouvernance et délégation de pouvoirs |
| `01_GOVERNANCE/ROLES.md` | RRI — Fonctions du CA, comités, responsabilités |
| `01_GOVERNANCE/DECISION_PROCESS.md` | RRI — Procédures de délibération et de vote |
| `01_GOVERNANCE/CONTRIBUTION_GUIDELINES.md` | RRI — Droits et obligations des membres |

---

*Ce document fait partie du module juridictionnel Québec du Cooperative OS (`03_JURISDICTIONS/CA/QC/`). Il est maintenu sous l'autorité du [COSL-1.0](../../../LICENSE.md).*
