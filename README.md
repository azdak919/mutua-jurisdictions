# Mutua Jurisdictions

Modules de droit local de l’écosystème Mutua. Chaque feuille de juridiction (par exemple `CA/QC` ou `FR`) forme une unité autonome contenant les règles, concordances, modèles et références officielles propres à son territoire.

- **Portail Mutua :** <https://azdak919.github.io/mutua/> ([dépôt](https://github.com/azdak919/mutua))
- **Tableau de bord des juridictions :** <https://azdak919.github.io/mutua/forge.html#jurisdictions>

## Contenu du dépôt

- **155 territoires couverts**, incluant les 17 communautés autonomes espagnoles ainsi que les provinces, États et Länder dotés de leur propre loi sur les coopératives.
- **Lois archivées article par article**, avec la source et le lien officiel (voir `registry/sources.json`).
- **Minimums légaux vérifiés** (convocation, quorum, conseil) et modèles de statuts, chartes et règlements de régie interne.
- **Publication contrôlée :** seul le fichier `<J>/publication.json` masque un territoire dans l’Atlas et Mutua Studio.

Historique des versions : [`CHANGELOG.md`](./CHANGELOG.md).

## Structure du dépôt

Les feuilles de juridiction se trouvent à la racine du dépôt (`CA/QC`, `FR`, `BE`, etc.), accompagnées des répertoires suivants :

- `registry/registry.json` : catalogue canonique de l’Atlas (index technique, pas une source de règles juridiques).
- `TEMPLATE/` : squelette d’une nouvelle feuille de juridiction.
- `releases/` : notes de version des juridictions.
- `PROMPTS/` : gabarits concis pour les mainteneurs.

La vérité juridique réside dans chaque feuille de juridiction. Les paquets consommés par Mutua Studio sont des projections dérivées générées par `mutua-ops`.

## Écosystème

- **Portail et principes (SOUL) :** [`mutua`](https://github.com/azdak919/mutua)
- **Standard :** [`mutua-spec`](https://github.com/azdak919/mutua-spec)
- **Application fondateur :** [`mutua-studio`](https://github.com/azdak919/mutua-studio)
- **Projections et outillage :** [`mutua-ops`](https://github.com/azdak919/mutua-ops)

## Validation locale

Depuis un répertoire parent où les dépôts de l’écosystème sont côte à côte :

```bash
python3 ../mutua-ops/scripts/build_pack_projections.py
python3 ../mutua-ops/scripts/build_global_registry_and_packs.py
python3 ../mutua-ops/scripts/test_registry_packs.py
```

## Contribution

Voir [`CONTRIBUTING.md`](./CONTRIBUTING.md). Tous les commits exigent une signature DCO (`git commit -s`).

## Licence

| Contenu | Licence | Référence |
| --- | --- | --- |
| Scripts, registre et schémas | Apache-2.0 | [`LICENSE`](./LICENSE) |
| Modèles de charte, de statuts et de règlement (`STATUTS_TYPE.md`, `REGLEMENT_REGIE_INTERNE.md`, `form_options.json`, `TEMPLATE/`) | CC-BY-SA-4.0 | [`LICENSES/CC-BY-SA-4.0.txt`](./LICENSES/CC-BY-SA-4.0.txt) |
| Analyses, concordances, lexiques et documentation | CC-BY-4.0 | [`LICENSES/CC-BY-4.0.txt`](./LICENSES/CC-BY-4.0.txt) |
| Textes de loi cités ou archivés | Droits de l’éditeur officiel | `registry/sources.json` |

Détails locaux : [`LICENSE.md`](./LICENSE.md). Matrice complète de l’écosystème : [`LICENSING.md`](https://github.com/azdak919/mutua/blob/main/LICENSING.md).

## Auteur

Mutua est une œuvre de **Charles Tison** (© 2026). Le dépôt est hébergé sur le compte GitHub `azdak919`. Coordonnées : [charles@tison.pro](mailto:charles@tison.pro) (voir [`AUTHORS`](./AUTHORS)).
