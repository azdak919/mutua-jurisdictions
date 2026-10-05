# RFC AUTO-CA-FED-CONCORDANCE: [BOT] CONCORDANCE change detected — CA/FED (amendment)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-10-05
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Canada Cooperatives Act (S.C. 1998, c. 1)** (CA/FED) appears to have changed.

- Source: https://laws-lois.justice.gc.ca/eng/acts/C-1.7/
- Previous hash: `252fa79521d9a6d2dac0577be99f926876ec9730fd4e0d69cde7828a179e62de`
- New hash: `e13f8ddce8201c494732f25e763c43cfc910d9d0697c22b153f33063f54678c0`
- Detected: 2026-10-05
- Inferred type: `amendment` (heuristic — confirm manually; pages often mention historical repeals)

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

**Note:** the bot does **not** advance `last_verified` on hash drift alone (focus-group 2026-07-23). Confirm mapped articles before bumping it; no obligatory legal-review gate.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Canada Cooperatives Act (S.C. 1998, c. 1)** at https://laws-lois.justice.gc.ca/eng/acts/C-1.7/.
2. Compare each article referenced in `CA/FED/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. **Only then** update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file (verification stamp).
5. If mandatory provisions changed, update dependent governance documents.
6. If this is only site chrome noise, keep the new hash baseline and close the RFC without advancing `last_verified`.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://laws-lois.justice.gc.ca/eng/acts/C-1.7/. Prior last_verified: 2026-07-15.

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
