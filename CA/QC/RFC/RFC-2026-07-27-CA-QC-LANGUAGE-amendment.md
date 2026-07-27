# RFC AUTO-CA-QC-LANGUAGE: [BOT] LANGUAGE change detected — CA/QC (amendment)

**Proposer:** language-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-07-27
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The language law **Charte de la langue française (RLRQ, c. C-11)** (CA/QC) appears to have changed.

- Source: https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11
- Previous hash: `a40a0a71f1be0adef8b00722234bddd51488d8d181e837444b10d0100ac1198b`
- New hash: `13082ca27ffb8b4a8488dc1d4bf2db851b99638d87ce322f37adfeb0c0b3b3f1`
- Detected: 2026-07-27

Review all obligation registry entries to confirm whether any obligations have been added, amended, or repealed.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Charte de la langue française (RLRQ, c. C-11)** at https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11.
2. Compare each obligation in `CA/QC/LANGUAGE_COMPLIANCE_BOT.md`.
3. Update `status`, `obligation`, and `notes` fields for affected rows.
4. Update `law_version` and `last_verified` in the LANGUAGE_COMPLIANCE_BOT.md file.
5. Communicate any new obligations to members and Domain Maintainer (Legal).
6. If this is only site chrome noise, re-baseline the hash and close the RFC.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://www.legisquebec.gouv.qc.ca/fr/document/cs/C-11 since 2026-07-15.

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
| *[Description]* | *language-bot (automated)* | *[Section reference]* | Open / Resolved / Overruled |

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

*This proposal is governed by the [Decision Process](../01_GOVERNANCE/DECISION_PROCESS.md) and the [project licensing](../LICENSE.md).*


---

## Affected Obligation IDs (preliminary)

- OBL-QC-LNG-001
- OBL-QC-LNG-002
- OBL-QC-LNG-003
- OBL-QC-LNG-004
- OBL-QC-LNG-005
- OBL-QC-LNG-006
- OBL-QC-LNG-010
- OBL-QC-LNG-011
- OBL-QC-LNG-012
- OBL-QC-LNG-013
- OBL-QC-LNG-014
- OBL-QC-LNG-020
- OBL-QC-LNG-021
- OBL-QC-LNG-022
- OBL-QC-LNG-023
- OBL-QC-LNG-024
- OBL-QC-LNG-025
- OBL-QC-LNG-030
- OBL-QC-LNG-031
- OBL-QC-LNG-032


---

## Hierarchy reminder (Mutua top-down)

1. **Local statute / public law** always prevails.
2. **Mutua Core** (`00_CORE/`) holds universal intent (mission, evidence, neutrality, deliberation, reserves).
3. **Jurisdiction modules** adapt Core expression to local law — they do not invent cross-jurisdiction mixes.
4. Prefer changing *local expression* in this jurisdiction; if universal intent must change, open a **main** RFC in `04_RFC/` and update Core after review.
5. After a local improvement, bots should re-scan **sibling** jurisdictions for the same Core intent (adapted wording), never copy-paste foreign statute text.

See `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.
