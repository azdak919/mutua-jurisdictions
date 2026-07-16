# RELEASE_BOT — Québec (CA/QC)

**jurisdiction:** CA/QC
**scope:** CA-QC
**maintainer:** Charles Tison
**language:** fr
**qualifier:** beta
**schema_version:** 1.0

---

## Purpose

This file configures the automated release bot for the **CA/QC** (Québec) jurisdiction module.
When the release bot detects that governance documents in this jurisdiction folder have changed,
it automatically generates a **minor version** release file in `06_RELEASES/` and opens a
GitHub issue requesting human review.

**Major version promotion** requires explicit review and approval by the Lead Maintainer
or the Maintainer responsible for this jurisdiction (`maintainer` field above).

---

## Watched documents

The bot hashes all Markdown files in this jurisdiction folder **except**:
- Files ending in `_BOT.md` (bot configuration — metadata only)
- Files inside `.bot_state/` (bot state — not governance content)

| File | Description |
|---|---|
| `CONCORDANCE.md` | Correspondance formelle Mutua ↔ C-67.2 |
| `CONFORMITE_LINGUISTIQUE.md` | Obligations linguistiques (CLF) |
| `LEXIQUE.md` | Lexique terminologique OQLF |
| `REFERENCE_LEGALE.md` | Dispositions légales de référence |
| `REGLEMENT_REGIE_INTERNE.md` | Modèle de règlement de régie interne |
| `STATUTS_TYPE.md` | Modèle de statuts constitutifs |

---

## Bot protocol

```yaml
trigger:
  - workflow_run: [Concordance Bot, Language Compliance Bot]
  - push:
      paths: [03_JURISDICTIONS/CA/QC/**]
      exclude: [_BOT.md, .bot_state/**]
  - workflow_dispatch

on_change_detected:
  action: generate_minor_release
  destination: 06_RELEASES/
  naming: v{MAJOR}.{MINOR+1}-{qualifier}_{scope}.md
  status: "Bot-Generated (Minor) — Pending Human Review"
  create_github_issue: true
  issue_labels: [release-candidate, jurisdiction:CA/QC, human-review-required]

major_promotion:
  requires: human_approval
  approver: lead_maintainer OR jurisdiction_maintainer
  process: close_issue_with_approval_comment + create_new_release_file
```

---

*Standardized bot-parseable file for Mutua. Jurisdiction: CA/QC. Maintained under Mutua licensing ([LICENSING.md](https://github.com/azdak919/mutua/blob/main/LICENSING.md)).*
