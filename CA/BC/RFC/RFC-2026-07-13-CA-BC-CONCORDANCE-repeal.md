> **Maintenance note (2026-07-13):** This RFC may be a *false positive* from hash algorithm migration / dynamic page chrome. Prefer the later `amendment` or re-baseline after `CONTENT_HASH_ALGO_VERSION=2`. Close if no real law change.

# RFC AUTO-CA-BC-CONCORDANCE: [BOT] CONCORDANCE change detected — CA/BC (repeal)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-07-13
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Cooperative Association Act** (CA/BC) appears to have changed.

- Source: https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/99028_01
- Previous hash: `955616dcf79e7948f39c8e3c0994f3d8e20b4079a8442e5eb82de3d706b1fd1f`
- New hash: `329a9b937debc4ebf28f84020ce396c19f09b308a475a8b304db0f017ba1fdbd`
- Detected: 2026-07-13

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Cooperative Association Act** at https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/99028_01.
2. Compare each article referenced in `03_JURISDICTIONS/CA/BC/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. Update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file.
5. If mandatory provisions changed, update dependent governance documents.

---

## 3. Supporting Evidence

Automated hash comparison detected a difference in the page content of https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/99028_01 since the last verified snapshot (2026-06-14).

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

*This proposal is governed by the [Decision Process](../01_GOVERNANCE/DECISION_PROCESS.md) and the [project licensing](../LICENSE.md).*


---

## Hierarchy reminder (Mutua top-down)

1. **Local statute / public law** always prevails.
2. **Mutua Core** (`00_CORE/`) holds universal intent (mission, evidence, neutrality, deliberation, reserves).
3. **Jurisdiction modules** adapt Core expression to local law — they do not invent cross-jurisdiction mixes.
4. Prefer changing *local expression* in this jurisdiction; if universal intent must change, open a **main** RFC in `04_RFC/` and update Core after review.
5. After a local improvement, bots should re-scan **sibling** jurisdictions for the same Core intent (adapted wording), never copy-paste foreign statute text.

See `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.
