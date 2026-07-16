> **Maintenance note (2026-07-13):** This RFC may be a *false positive* from hash algorithm migration / dynamic page chrome. Prefer the later `amendment` or re-baseline after `CONTENT_HASH_ALGO_VERSION=2`. Close if no real law change.

# RFC AUTO-CA-ON-CONCORDANCE: [BOT] CONCORDANCE change detected — CA/ON (amendment)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-07-13
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Co-operative Corporations Act** (CA/ON) appears to have changed.

- Source: https://www.ontario.ca/laws/statute/90c35
- Previous hash: `23e8d41d870dd54ecdf440e9d2b799cdde22e0cffd0266c8cb2a23c2afe0835a`
- New hash: `fdca27e0f7b3061b4dd119a561cc24244a4afae645dd565f6c2b8a0d7323212c`
- Detected: 2026-07-13
- Inferred type: `amendment` (heuristic — confirm manually; pages often mention historical repeals)

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Co-operative Corporations Act** at https://www.ontario.ca/laws/statute/90c35.
2. Compare each article referenced in `03_JURISDICTIONS/CA/ON/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. Update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file.
5. If mandatory provisions changed, update dependent governance documents.
6. If this is only site chrome noise, update the hash baseline and close the RFC.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://www.ontario.ca/laws/statute/90c35 since 2026-07-13.

---

## 4. Impact Analysis

**Mission alignment** — How does this proposal directly serve the organization's defined purpose?

**Neutrality check** — Confirm that this proposal does not conflict with the institutional neutrality principle (Core, Section 3).

**Resource requirements** — Estimate the capital, labor, or time required for implementation.

**Risks** — Identify potential negative consequences or unintended effects.

---

## 5. Alternatives Considered

List other solutions that were evaluated and briefly explain why they were not retained.

| Alternative | Reason for Rejection |
|---|---|
| *[Description]* | *[Rationale]* |

---

## 6. Review Record

*This section is maintained by Maintainers during the deliberation period.*

### Principled Objections

| Objection | Raised By | Core Principle Affected | Status |
|---|---|---|---|
| *[Description]* | *concordance-bot (automated)* | *[Section reference]* | Open / Resolved / Overruled |

### Amendments

| Amendment | Date | Description |
|---|---|---|
| *[Number]* | *YYYY-MM-DD* | *[Summary of modification]* |

*Each amendment resets the 72-hour cooling-off period.*

---

## 7. Decision

**Outcome:** Accepted | Rejected
**Decided by:** [Name / Role]
**Date:** YYYY-MM-DD
**Rationale:** [Brief summary of the reasoning behind the decision]

---

*This proposal is governed by the [Decision Process](../01_GOVERNANCE/DECISION_PROCESS.md) and the [Mutua licensing](https://github.com/azdak919/mutua/blob/main/LICENSING.md).*


---

## Hierarchy reminder (Mutua top-down)

1. **Local statute / public law** always prevails.
2. **Mutua Core** (`00_CORE/`) holds universal intent (mission, evidence, neutrality, deliberation, reserves).
3. **Jurisdiction modules** adapt Core expression to local law — they do not invent cross-jurisdiction mixes.
4. Prefer changing *local expression* in this jurisdiction; if universal intent must change, open a **main** RFC in `04_RFC/` and update Core after review.
5. After a local improvement, bots should re-scan **sibling** jurisdictions for the same Core intent (adapted wording), never copy-paste foreign statute text.

See `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.
