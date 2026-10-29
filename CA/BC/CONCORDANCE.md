# Concordance Mutua ↔ Cooperative Association Act (British Columbia)

**Jurisdiction :** Canada > British Columbia
**Law applicable :** Cooperative Association Act (SBC 1999, c 28)
**Version :** 0.1 (scaffold - initial)
**Status :** Draft
**Maintainer :** Mutua Automation (bootstrapped)

> **Note:** This is an initial scaffold. Full concordance should be completed by reviewing the Act at https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/99028_01 and cross-referencing with ON/MB examples. Use the form_options.json for survey guidance.

## 1. Correspondance des rôles

| Rôle Mutua | Équivalent légal (BC Act) | Notes d'implémentation |
|---|---|---|
| **Lead Maintainer** | President / Chair of the board | Similar to Ontario. The board has powers under the Act. |
| **Domain Maintainer** | Director | Directors manage affairs per the Act and rules. |
| **Contributor** | Member | Must be a member to participate in governance. |
| **Member (Charter)** | Member | Mutua acceptance is internal; formal membership per Act and rules. |

## 2. Correspondance des processus

| Processus Mutua | Équivalent légal | Notes |
|---|---|---|
| 72-hour cooling-off | No direct equivalent | Internal by-law procedure, compatible with the Act. |
| Evidence-based decisions | Directors' duties (fiduciary) | Directors must act in best interests of the association. |
| Institutional neutrality | Not specified in Act | Mutua internal rule. |

## 3. Cas particuliers — Catégories de membres

The BC Act allows flexible membership structures defined in the rules. Categories can be user, worker, supporting etc., adapted to the co-op type.

| Catégorie légale | Rôle Mutua possible | Droit de vote |
|---|---|---|
| Member (various classes per rules) | Contributor, Domain Maintainer, Lead Maintainer | As per rules |
| User / Worker / Supporting | As defined in rules | Per rules |

**Note:** Adapt per the co-operative's rules. See STATUTS_TYPE.md for template.

## 4. Correspondance des mécanismes économiques

| Mécanisme Mutua | Équivalent légal (BC Act) | Notes |
|---|---|---|
| Indivisible reserves | Reserves per rules / Act | no legal minimum in the archived act | 10% minimum (Mutua default) 
| Economic accountability | Shares / membership fees | Qualifying shares or contributions as per rules. |
| Nullité de la démutualization | Restrictions on conversion | The Act has provisions; Mutua strengthens with charter. |

## 5. Hiérarchie des normes

1. Cooperative Association Act (SBC 1999, c 28) — Prevails.
2. Articles of Incorporation / Memorandum & Rules
3. By-laws / Internal Rules
4. Mutua Core

See BLUEPRINT.json for detailed hierarchy.

---

*This document is part of Mutua British Columbia module. Bootstrapped for low-token addition.*

## Survival clauses: Mutua default vs law

| Clause | Mutua default | Law | Rule applied |
|---|---|---|---|
| Indivisible reserve | 10% of surplus, up to 50% of capital | no legal minimum in the archived act | 10% minimum (Mutua default) |
| Asset lock, conversion at 3/4 | yes | the memorandum may direct property to similar associations or charities and make it unalterable (s. 196); imposed for a community service cooperative (s. 178.1(4)–(5)) | written into the memorandum under s. 196 |
| Share redemption | par value, 3 years, 10%/year, suspension | the law may set other deadlines or limits | the stricter rule |
| Annual meeting, training, disputes, conflicts of interest | see REGLEMENT_REGIE_INTERNE.md | legal deadlines if shorter | the stricter rule |

Research sources: `mutua-studio/docs/SOURCES-SURVIE.md`.

Article-by-article archive: [`ARCHIVE_LOI.md`](./ARCHIVE_LOI.md).
