# Mutua Jurisdictions (`mutua-jurisdictions`)

Local-law modules for Mutua. Each leaf (e.g. `CA/QC`) is an isolated unit for maintainers and tooling.

**GitHub owner:** `azdak919`

**Dashboard :** [vue Juridictions dans Mutua Forge](https://azdak919.github.io/mutua/forge.html#jurisdictions)

## Fonctionnalités (v1.0.0)

- **155 territoires** dans l'Atlas, dont les 17 communautés autonomes espagnoles et les provinces, États et Länder qui ont leur propre loi ; chacun affiche « Prêt » ou « En test ». Seul `<J>/publication.json` masque un territoire.
- **Questionnaire d'orientation** : 6 à 10 questions, recommande le type de coop permis par la loi locale.
- **Interface multilingue** : s'ouvre dans la langue de la juridiction ; 38 langues, droite à gauche pour l'arabe et l'hébreu ; anglais et français en option.
- **Documents dans la langue de la juridiction** (fr, en, es, de, it, nl, pt ; d'autres suivent), annexes en français et en anglais en option.
- **Avis juridique unique en page 2**, dans la langue de la juridiction, puis en français, puis en anglais.
- **Minimums légaux** (convocation, quorum, conseil) et **fondateurs nommés** avec signatures.
- **Lois archivées article par article**, avec la source et le lien officiel.
- **Audit PDF automatique** de toutes les juridictions en CI.
- **Basecoat + Tailwind CSS v4**.
- Auteur : **Charles Tison** <charles@tison.pro>. Historique : [CHANGELOG.md](./CHANGELOG.md).

## Layout

Jurisdiction leaves at repository root (`CA/QC`, `FR`, …), plus:

- `registry/registry.json` — **canonical Atlas catalogue** (not a source of legal rules)
- `registry/registry.json (catalogue) + leaf REF/BLUEPRINT.json` — machine map of leaves
- `TEMPLATE/` — new leaf skeleton
- `releases/` — versioned jurisdiction release notes
- `PROMPTS/` — low-token maintainer prompts

Legal truth lives in each leaf folder. Packs are derived projections built by `mutua-ops`.

## Grades (S0–S3)

Studio and the hub must display grades honestly. S0/S1 are never “ready to file”.

## Ecosystem

- Hub + SOUL: https://github.com/azdak919/mutua  
- Standard: https://github.com/azdak919/mutua-spec  
- Studio: https://github.com/azdak919/mutua-studio  
- Ops: https://github.com/azdak919/mutua-ops  

## License

| Content | License |
|---------|---------|
| Concordances, analyses, lexicons, docs | CC-BY-SA-4.0 |
| Blank templates for adaptation | CC-BY-4.0 |
| Scripts | MPL-2.0 |
| Technical schemas | Apache-2.0 |
| Official statute texts / third-party | source rights + notices |

See [`LICENSE.md`](./LICENSE.md) and the hub matrix: [LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md).

## Validation locale

Depuis un checkout où les cinq dépôts sont voisins :

```bash
python3 ../mutua-ops/scripts/build_pack_projections.py
python3 ../mutua-ops/scripts/build_global_registry_and_packs.py
python3 ../mutua-ops/scripts/test_registry_packs.py
```

Ce dépôt possède les sources locales et le Registry canonique; il ne possède ni l’interface Atlas ni les projections distribuées. Responsabilité et contact : owner `azdak919`, revue dans [CONTRIBUTING.md](./CONTRIBUTING.md).

## Auteur

Mutua est une œuvre de **Charles Tison** (© 2026). Le dépôt est hébergé par le compte GitHub `azdak919`. Coordonnées : [charles@tison.pro](mailto:charles@tison.pro) (voir `AUTHORS`).
