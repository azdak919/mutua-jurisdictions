# Questionnaire d’orientation

Le Studio et la vitrine posent 7 ou 8 questions simples (membres, travail, but,
groupes, excédents, capital, partenaires et, là où la loi prévoit la forme,
rachat d’une part de l’employeur). Chaque réponse ajoute des points à un ou
plusieurs types ; le type le mieux noté **parmi ceux que la loi de la feuille
permet** est recommandé, le suivant est proposé comme autre possibilité.

- Modèle commun, textes traduits : `TEMPLATE/orientation.json`
- Table par feuille (types permis, questions retenues, textes dans les langues
  officielles, l’anglais et le français) : `<feuille>/orientation.json`, produite par
  `python3 scripts/build_orientation.py` et vérifiée en CI (`--check`).
- Les types viennent de `form_options.json` de la feuille ; le type « autre »
  n’est jamais recommandé.

## Barème

| Question | Réponse | Points |
|---|---|---|
| Membres | travailleurs / usagers / producteurs / plusieurs groupes | travail 3 / consommateurs 3 / producteurs 3 / multipartite 3 |
| Travail des membres | emploi principal / certains / non | travail 2 / multipartite 1 / consommateurs 1 + producteurs 1 |
| But | emplois / accès à prix juste / vendre ensemble / besoin collectif | travail 2 / consommateurs 2 / producteurs 2 / multipartite 2 |
| Groupes aux décisions | un / deux ou plus | travail, consommateurs, producteurs 1 / multipartite 3 |
| Excédents | selon le travail / les achats / les volumes / réinvestis | travail 2 / consommateurs 2 / producteurs 2 / multipartite 2 |
| Capital de départ | travailleurs / usagers / entreprises / plusieurs sources | 1 point au type correspondant |
| Partenaires membres | oui | multipartite 2 |
| Part de l’employeur (si la forme existe) | oui | travailleurs actionnaire 4, travail 1 |

## Sources (documentation seulement, jamais dans l’interface)

- Alliance coopérative internationale, *Déclaration sur l’identité coopérative* — https://ica.coop/en/cooperatives/cooperative-identity
- Gouvernement du Québec, catégories de coopératives (Loi sur les coopératives, RLRQ c. C-67.2, art. 193.1, 219.1, 222, 225, 226.1) — https://www.quebec.ca/entreprises-et-travailleurs-autonomes/demarrer-entreprise/formes-juridiques-entreprise/cooperatives/principes
- CQCM, *Guide d’accompagnement — coopérative de travailleurs actionnaire* — https://cqcm.coop/medias/documents/guide_accompagnement_CTA.pdf
- Coopératives et mutuelles Canada (CMC), *What is a co-op?* — https://canada.coop/en/what-is-a-co-op/
- ISDE Canada, *Understanding co-operatives: types* — https://ised-isde.canada.ca/site/cooperatives-canada/en/understanding-co-operatives-how-they-work-types-and-contributions
- Co-operatives UK, *Choosing your legal form* et *Simply Legal* — https://www.uk.coop/start-new-co-op/start/choosing-your-legal-form , https://www.uk.coop/resources/simply-legal
- CG Scop, *Les Scop* et *Les Scic* — https://www.les-scop.coop/les-scop , https://www.les-scop.coop/les-scic
- US Federation of Worker Cooperatives, *What is a worker cooperative?* — https://www.usworker.coop/what-is-a-worker-cooperative/
- Littérature : Birchall, J. (2011), *People-Centred Businesses: Co-operatives, Mutuals and the Idea of Membership*, Palgrave Macmillan ; Hansmann, H. (1996), *The Ownership of Enterprise*, Harvard University Press (coûts de propriété selon le groupe de membres).
