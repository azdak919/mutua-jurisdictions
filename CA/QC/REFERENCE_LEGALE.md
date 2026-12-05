# Référence légale : Québec (QC)

**Juridiction :** Canada > Québec
**Source :** [Loi sur les coopératives (RLRQ, c. C-67.2)](https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2)
**Dernière vérification manuelle :** 2026-12-05 (art. 16.1, 54.1, 128.1, 148, 183.10, 226.6, 226.8 ; L.Q. 2026, c. 1)
**Version de la loi :** Modifiée le 24 février 2026 (mise à jour en cours sur Québec.ca)

> **Note linguistique :** Ce document est rédigé en français car il constitue une référence directe à une loi québécoise. Les termes juridiques sont ceux de la loi d'origine.

---

## 1. Objet

Ce document identifie les dispositions de la Loi sur les coopératives (C-67.2) qui nécessitent une attention particulière lors de l'implémentation de Mutua au Québec. Il sert de pont entre le cadre universel (CORE) et les exigences juridiques locales.

Ce document **ne remplace pas** un avis juridique. Chaque organisation adoptante est responsable de sa propre conformité (voir [LICENSE.md](../../../LICENSE.md), Section 9).

---

## 2. Protocole de surveillance

Pour garantir que Mutua reste conforme aux évolutions législatives :

1. **Source stable :** Le lien ci-dessus pointe vers la version officielle sur LégisQuébec.
2. **Vérification manuelle :** En l'absence d'automatisation, le Maintainer ou le Domain Maintainer (Legal) vérifie la page source au minimum une fois par trimestre et met à jour la date ci-dessus.
3. **Automatisation (cible) :** Un bot de surveillance vérifie le sélecteur HTML de la date de mise à jour ("À jour au...") sur la page LégisQuébec.
4. **Action :** Tout changement détecté génère un RFC de mise à jour juridique dans `04_RFC/`.

---

## 3. Points de conformité — Alignement avec le CORE

Les dispositions suivantes de la loi C-67.2 s'alignent directement avec les principes fondamentaux de Mutua :

| Principe CORE | Disposition légale | Référence |
|---|---|---|
| Mission collective (Core, §1) | La coopérative regroupe des personnes ayant des besoins communs pour exploiter une entreprise conformément aux règles d'action coopérative. | Art. 3 |
| Gouvernance structurée (Core, §4) | Le quorum du CA est la majorité des administrateurs; les décisions sont prises à la majorité des voix exprimées. | Art. 93 |
| Réserves indivisibles (Core, §6) | La réserve générale ne peut être partagée entre les membres, ni en cours d'opération ni en cas de liquidation. | Art. 149 |
| Responsabilité économique (Core, §6) | Chaque membre doit détenir le nombre minimum de parts sociales prévu par règlement. | Art. 38.3 |

---

## 4. Points de friction — Adaptations requises

Les articles suivants nécessitent une attention particulière car ils imposent des contraintes ou des mécanismes qui diffèrent du cadre CORE ou le complètent :

### 4.1 Vote démocratique vs. autorité par contribution

| Enjeu | Détail |
|---|---|
| **Loi** | Un membre, une voix, quel que soit le nombre de parts détenues. Vote par procuration interdit. (Art. 4, par. 2; Art. 68) |
| **CORE** | L'autorité est fonction de la contribution vérifiée, pas du statut de membre. |
| **Friction** | Le modèle Mutua de progression par contribution ne peut pas remplacer le droit de vote égal en assemblée générale. Le système de Maintainers opère comme une couche de gouvernance opérationnelle, mais l'assemblée générale conserve le pouvoir souverain selon la loi. |
| **Adaptation** | Distinguer clairement la gouvernance opérationnelle (Maintainers, décisions courantes) de la gouvernance statutaire (assemblée générale, décisions majeures prévues par la loi). |

### 4.2 Réserve générale obligatoire

| Enjeu | Détail |
|---|---|
| **Loi** | Minimum 10 % des trop-perçus/excédents affectés à la réserve. Un 10 % additionnel doit être affecté à la réserve ou attribué en ristournes sous forme de parts. Cette obligation s'applique tant que l'avoir n'est pas égal à 40 % des dettes. (Art. 146) |
| **CORE** | Les réserves indivisibles sont un principe fondamental, mais sans seuil chiffré. |
| **Adaptation** | L'implémentation québécoise doit intégrer les seuils légaux (10 % + 10 %, plancher de 40 %) dans ses règlements internes. Le CORE fixe le principe; la juridiction fixe les paramètres. |

### 4.3 Attribution des surplus (ristournes)

| Enjeu | Détail |
|---|---|
| **Loi** | Les trop-perçus/excédents sont affectés à la réserve et, le cas échéant, à l'attribution de ristournes aux membres au prorata des opérations effectuées. (Art. 4, par. 5°; Art. 143–149) Une coopérative peut, par ses statuts, s'interdire d'attribuer une ristourne et de verser un intérêt sur les parts privilégiées émises aux membres, puis se déclarer à but non lucratif (art. 148 al. 1). Une coopérative d'intérêt collectif (CIC) **doit** s'interdire l'un et l'autre (art. 148 al. 2). |
| **CORE** | Le CORE ne traite pas explicitement des ristournes. |
| **Adaptation** | Les statuts prévoient soit les modalités d'attribution des ristournes conformément à la loi, soit l'interdiction de ristourne (obligatoire pour une CIC). Le compilateur bloque la combinaison CIC + ristournes. La portion des excédents provenant d'opérations avec des non-membres doit obligatoirement être versée à la réserve. |

### 4.4 Adhésion liée à l'utilisation des services

| Enjeu | Détail |
|---|---|
| **Loi** | L'adhésion est subordonnée à l'utilisation réelle des services par le membre. (Art. 4, par. 1) |
| **CORE** | L'adhésion est liée à l'acceptation de la charte et à la contribution. |
| **Friction** | Un contributeur au sens du CORE qui ne serait pas usager des services de la coopérative pourrait ne pas être admissible comme membre au sens de la loi. |
| **Adaptation** | Le statut de Contributeur (CORE) et le statut de membre (loi) doivent être réconciliés. Possibilité d'utiliser la catégorie de membre de soutien dans le cas d'une coopérative de solidarité (Art. 226.1). |

### 4.5 Coopérative de solidarité — catégories de membres

| Enjeu | Détail |
|---|---|
| **Loi** | Une coopérative de solidarité doit comporter au moins deux des trois catégories : utilisateurs, travailleurs, membres de soutien (art. 226.1). Les utilisateurs producteurs, les utilisateurs consommateurs, les travailleurs et les membres de soutien forment des groupes distincts, chacun élit au moins un administrateur, et les administrateurs de soutien (avec ceux des art. 81 al. 2 par. 1° et 81.1) ne dépassent pas le tiers du conseil (art. 226.6). Aucune ristourne ne peut être attribuée aux membres de soutien (art. 226.8 al. 3). |
| **CORE** | Le CORE ne distingue pas de catégories de membres. |
| **Adaptation** | Si l'implémentation est une coopérative de solidarité, la structure de rôles (ROLES.md) doit être croisée avec les catégories légales de membres. |

### 4.5.1 Exploitation dans l'intérêt d'une collectivité (CIC)

| Enjeu | Détail |
|---|---|
| **Loi** | Les statuts peuvent indiquer que la coopérative est exploitée, en plus, dans l'intérêt d'une collectivité qu'ils déterminent (art. 3 al. 2, art. 9 par. 4°). Seule une telle coopérative peut s'identifier comme coopérative d'intérêt collectif et inscrire « CIC » dans son nom (art. 16.1). Elle doit s'interdire ristourne et intérêt sur les parts privilégiées émises aux membres (art. 148 al. 2). |
| **Adaptation** | Statuts type, art. 3.1 et art. 10 option B. Le compilateur exige la clause de collectivité dès que le nom contient « CIC ». |

### 4.5.2 Opérations avec les membres, médiation et parts privilégiées

| Enjeu | Détail |
|---|---|
| **Opérations avec les membres** | Au moins 50 % des opérations totales (art. 128.1 ; r. 1, art. 16), calculé distinctement pour utilisateurs et travailleurs dans une coopérative de solidarité (art. 128.1 al. 2 ; r. 1, art. 17). CIC : modalités fixées par règlement du gouvernement ; écart expliqué dans le rapport annuel (art. 128.1 al. 3). |
| **Médiation** | Règlement obligatoire sur les modalités de recours à la médiation, adopté dans l'année suivant la constitution (art. 54.1) ; avant le 24 février 2027 pour une coopérative constituée avant le 24 février 2026, sauf coopérative d'habitation (L.Q. 2026, c. 1, art. 171). |
| **Parts privilégiées** | Règlement habilitant, parts nominatives, transfert approuvé par le conseil (art. 46) ; aucun droit de remboursement avant 3 ans (art. 48) ; aucun droit de convocation, de vote ni d'éligibilité (art. 49) ; information annuelle (art. 49.5) ; Loi sur les valeurs mobilières. |
| **Liquidation** | Solde de l'actif dévolu à une coopérative, une fédération, une confédération ou au CQCM, à défaut au CQCM (art. 183.10, 183.11). |

### 4.6 Succession et continuité

| Enjeu | Détail |
|---|---|
| **Loi** | Il n'existe aucun mécanisme volontaire de continuation d'une coopérative en société par actions. En cas de défaut de redressement, le ministre peut exiger la continuation et la remise de la réserve au mouvement coopératif. (Art. 188, 257+) |
| **CORE** | Le CORE interdit la démutualization (Constitutional Charter, §5). |
| **Alignement** | La loi et le CORE sont alignés sur ce point. La clause Core est plus stricte (nullité ab initio) mais ne contredit pas la loi. |

---

## 5. Références complémentaires

- [Règlement d'application (RLRQ, c. C-67.2, r. 1)](https://www.canlii.org/fr/qc/legis/regl/rlrq-c-c-67.2-r-1/derniere/rlrq-c-c-67.2-r-1.html)
- [FAQ — Coopératives (Ministère de l'Économie)](https://www.economie.gouv.qc.ca/bibliotheques/apercu/cooperatives-foire-aux-questions)
- [Modalités de vote dans une coopérative (Québec.ca)](https://www.quebec.ca/entreprises-et-travailleurs-autonomes/administrer-gerer/administrer-cooperative/gouvernance/vote)
- [Nouveautés apportées à la Loi (mars 2026)](https://www.quebec.ca/nouvelles/actualites/details/principales-nouveautes-apportees-a-la-loi-sur-les-cooperatives-68854)

---

*Ce document fait partie du module juridictionnel Québec de Mutua (`03_JURISDICTIONS/CA/QC/`). Il est maintenu sous le régime de licences Mutua ([LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md)).*
