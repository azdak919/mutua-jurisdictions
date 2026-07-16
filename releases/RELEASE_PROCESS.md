# 06_RELEASES: Release Process

**Version:** 1.0
**Status:** Canonical
**Maintainer:** Charles Tison
**Last updated:** 2026-04-13

---

## 1. What Is a Release?

A release is a **versioned, stable snapshot** of Mutua framework at a specific point in time. It freezes the documents included in its scope and assigns them a version identifier, allowing adopting organizations to pin their implementation to a known, reviewed state.

Releases do **not** replace the working documents in the main folders (`00_CORE` through `05_OPERATIONS`). They are read-only snapshots that reference those documents at the moment of publication.

---

## 2. Versioning Scheme

Mutua uses a three-level version identifier:

```
[MAJOR].[MINOR]-[QUALIFIER]_[SCOPE]
```

| Component | Description | Example |
|---|---|---|
| `MAJOR` | Structural changes to the Core framework | `1`, `2` |
| `MINOR` | Additions, clarifications, or new jurisdiction modules | `0`, `1` |
| `QUALIFIER` | Release maturity stage (see Section 3) | `alpha`, `beta`, `stable` |
| `SCOPE` *(optional)* | Jurisdiction or module identifier, if jurisdiction-specific | `CA-QC`, `FR`, `EU` |

**Examples:**

- `v1.0-beta_CA-QC` — First beta release of the Quebec jurisdiction module.
- `v1.0-stable` — First full stable release of the complete framework.
- `v1.1-stable_CA-QC` — Stable update to the Quebec module after a law change.

---

## 3. Release Maturity Stages

| Stage | Definition | Requirements |
|---|---|---|
| **Alpha** | Early preview — structure established, content incomplete | Core documents in place; jurisdiction module in progress |
| **Beta** | Feature-complete — all target documents present, pending external review | All documents in scope are drafted and internally validated by the Maintainer; known gaps documented |
| **Stable** | Production-ready — externally reviewed, no open blockers | All documents in scope validated; legal documents reviewed by a qualified practitioner |

A release advances from one stage to the next through an RFC, following the standard deliberation process ([DECISION_PROCESS.md](../01_GOVERNANCE/DECISION_PROCESS.md)).

---

## 4. Release Scope

Releases may be **full** (covering the entire framework) or **jurisdiction-specific** (covering a single jurisdiction module together with the core documents it depends on).

A jurisdiction-specific release includes:

1. All documents in `00_CORE/` (foundational layer — always included).
2. All documents in `01_GOVERNANCE/` (governance mechanics — always included).
3. All documents in the target jurisdiction folder (e.g., `03_JURISDICTIONS/CA/QC/`).
4. Any templates in `02_LEGAL/` or `05_OPERATIONS/` that are referenced by the jurisdiction module.

---

## 5. Release Checklist

Before publishing a release, the Lead Maintainer must verify that:

- [ ] All documents in scope have been reviewed and accepted (no document in `Draft` status with unresolved gaps).
- [ ] All internal cross-references (e.g. to CONCORDANCE.md) resolve correctly.
- [ ] A release file has been created in `06_RELEASES/` following the naming convention in Section 2.
- [ ] The release file includes a full document inventory, known limitations, and adoption instructions.
- [ ] `TREE.md` has been updated to reflect the new release file.
- [ ] An RFC has been submitted and approved (or, for beta releases, the Maintainer documents the rationale directly in the release file).

---

## 6. Release File Format

Each release is documented in a single Markdown file in `06_RELEASES/`, following this structure:

1. **Header** — Version, date, scope, status, maintainer, license.
2. **Overview** — Summary of what this release covers and its purpose.
3. **Document Inventory** — Complete list of included documents with version and status.
4. **Known Limitations** — Pending documents, open gaps, or items flagged for the next release.
5. **Adoption Instructions** — How an organization should use this release.
6. **Changelog** — Changes relative to the previous release (or "initial release" for the first one).
7. **Legal Disclaimer** — Standard disclaimer per [LICENSE.md](../LICENSE.md), Section 7.
8. **Attribution** — Mutua attribution notice.

---

## 7. Archiving and Continuity

- Once a release is published, its file in `06_RELEASES/` is **immutable**. Corrections are made in a new release.
- Superseded releases are moved to `99_ARCHIVE/` when a new stable version covering the same scope is published.
- The `TREE.md` file is updated with each release to reflect the current state of the framework.

---

## 8. Automated Release Bot

The `release-bot` (`.github/workflows/release-bot.yml`) automatically generates
**minor releases** when governance documents in a jurisdiction folder change.
This is a maintenance automation layer — it does not replace the RFC process.

### 8.1 How it works

1. The bot is triggered after the **concordance bot** or **language compliance bot**
   runs, or when a maintainer pushes changes to `03_JURISDICTIONS/`.
2. For each jurisdiction that has a `RELEASE_BOT.md` configuration file, the bot
   computes a hash of the governance documents (excluding `*_BOT.md` metadata files
   and `.bot_state/` runtime files).
3. If the hash differs from the previous release hash, the bot:
   - Determines the current version for that jurisdiction from `06_RELEASES/`.
   - **Increments the minor number** (e.g., `v1.0-beta` → `v1.1-beta`).
   - Generates a new release file in `06_RELEASES/` following the format in Section 6.
   - Opens a GitHub issue flagged `human-review-required` for the responsible Maintainer.
4. The generated release file is marked `Bot-Generated (Minor) — Pending Human Review`.

### 8.2 Jurisdiction configuration

Each jurisdiction that participates in automated releases must have a
`RELEASE_BOT.md` file in its jurisdiction folder (e.g.,
`03_JURISDICTIONS/CA/QC/RELEASE_BOT.md`).

Required frontmatter fields:

| Field | Description | Example |
|---|---|---|
| `jurisdiction` | Jurisdiction path identifier | `CA/QC` |
| `scope` | Release file scope suffix | `CA-QC` |
| `maintainer` | Name of the responsible Maintainer | `Charles Tison` |
| `language` | Language for the release file (`en` or `fr`) | `fr` |
| `qualifier` | Current maturity stage | `beta` |

### 8.3 Versioning rules for automated releases

| Trigger | Version increment | Authorisation |
|---|---|---|
| Bot-detected governance doc change | Minor only (`+0.1`) | Automatic |
| Human-reviewed minor update | Minor (`+0.1`) | Maintainer confirms via GitHub issue |
| Structural or major governance change | **Major** (`+1.0`) | **Lead Maintainer or Jurisdiction Maintainer explicit approval required** |

### 8.4 Major version promotion

A bot-generated release is always a **minor bump**. To promote to a major version:

1. The Lead Maintainer or the Maintainer responsible for the jurisdiction reviews
   the changes and the associated RFC(s).
2. The Maintainer submits or approves an RFC through the standard deliberation
   process ([DECISION_PROCESS.md](../01_GOVERNANCE/DECISION_PROCESS.md)).
3. After RFC acceptance, the Maintainer creates a new release file **manually**,
   following this document, with the incremented major version number.
4. The GitHub issue opened by the bot is closed with an approval comment.

> **No automated process can generate a major version.**
> Major versions require human review, RFC approval, and are identified by
> the Maintainer's name in the release file — not `release-bot (automated)`.

---

*This document defines the release process for Mutua. It operates under the authority of the [Core Principles](../00_CORE/) and is protected under the [Mutua licensing](https://github.com/azdak919/mutua/blob/main/LICENSING.md).*
