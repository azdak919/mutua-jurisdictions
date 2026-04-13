# 06_RELEASES: Release Process

**Version:** 1.0
**Status:** Canonical
**Maintainer:** Charles Tison

---

## 1. What Is a Release?

A release is a **versioned, stable snapshot** of the COOP-OS framework at a specific point in time. It freezes the documents included in its scope and assigns them a version identifier, allowing adopting organizations to pin their implementation to a known, reviewed state.

Releases do **not** replace the working documents in the main folders (`00_CORE` through `05_OPERATIONS`). They are read-only snapshots that reference those documents at the moment of publication.

---

## 2. Versioning Scheme

COOP-OS uses a three-level version identifier:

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
- [ ] All internal cross-references (`[CONCORDANCE.md](...)`, etc.) resolve correctly.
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
8. **Attribution** — COSL-1.0 attribution notice.

---

## 7. Archiving and Continuity

- Once a release is published, its file in `06_RELEASES/` is **immutable**. Corrections are made in a new release.
- Superseded releases are moved to `99_ARCHIVE/` when a new stable version covering the same scope is published.
- The `TREE.md` file is updated with each release to reflect the current state of the framework.

---

*This document defines the release process for the Cooperative OS. It operates under the authority of the [Core Principles](../00_CORE/) and is protected under the [COSL-1.0](../LICENSE.md).*
