# REF — Juridiction CA/QC (Québec)

Ce dossier contient les **fichiers de référence de la juridiction CA/QC**.

Il est conçu pour deux usages complémentaires :

1. **Usage humain** — Point d'entrée pour tout adoptant qui souhaite comprendre rapidement la juridiction, ses obligations légales et la façon de générer ses documents.
2. **Usage machine / IA** — Fichiers structurés (JSON) lisibles par les bots et par les assistants IA, permettant la génération automatique de documents et la détection de changements.

---

## Contenu du dossier

| Fichier | Langue | Description |
|---|---|---|
| [`BLUEPRINT.json`](./BLUEPRINT.json) | EN (clés) / FR (valeurs) | Métadonnées machine de la juridiction : lois surveillées, documents, langue principale, schéma |
| [`AI_PROMPT.md`](./AI_PROMPT.md) | FR | Invite prête à l'emploi pour un assistant IA (Claude, ChatGPT, etc.) pour générer les documents d'une nouvelle coopérative |

---

## Distinction REF / RFC / _BOT

| Dossier / Fichier | Rôle |
|---|---|
| `REF/` ← **ici** | Référence stable : métadonnées, invites IA, guide d'adoption |
| `RFC/` | Propositions de changement générées par les bots après détection d'un changement législatif |
| `*_BOT.md` | Configuration machine des bots (surveillance, registres d'obligations) |

---

## Mise à jour

Le fichier `BLUEPRINT.json` doit être mis à jour manuellement lorsque :

- Une nouvelle loi est ajoutée au périmètre de surveillance.
- La version de la dernière publication stable change.
- Un nouveau document de gouvernance est ajouté à la juridiction.

Le dossier `REF/` n'est **pas** mis à jour automatiquement par les bots — il est maintenu par le Domain Maintainer (Legal) responsable de cette juridiction.

---

*Dossier maintenu sous le régime de licences Mutua ([LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md)).*
