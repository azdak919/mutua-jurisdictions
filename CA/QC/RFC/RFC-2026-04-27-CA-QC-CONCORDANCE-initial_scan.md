# RFC AUTO-CA-QC-CONCORDANCE: [BOT] CONCORDANCE change detected — CA/QC (initial_scan)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-04-27
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Loi sur les coopératives (RLRQ, c. C-67.2)** (CA/QC) appears to have changed.

- Source: https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2
- Previous hash: `none (first run)`
- New hash: `1da9c739d89c2c8012a015c847d6848893d3975eda34465d434c60ad16b5f8be`
- Detected: 2026-04-27

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Loi sur les coopératives (RLRQ, c. C-67.2)** at https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2.
2. Compare each article referenced in `03_JURISDICTIONS/CA/QC/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. Update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file.
5. If mandatory provisions changed, update dependent governance documents.

---

## 3. Supporting Evidence

Automated hash comparison detected a difference in the page content of https://www.legisquebec.gouv.qc.ca/fr/document/lc/C-67.2 since the last verified snapshot (unknown).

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
