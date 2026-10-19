# RFC AUTO-CA-AB-CONCORDANCE: [BOT] CONCORDANCE change detected — CA/AB (amendment)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-10-19
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Cooperatives Act (Alberta)** (CA/AB) appears to have changed.

- Source: https://www.alberta.ca/
- Previous hash: `ca812dd55c1640397a31a472496289716fa5f4a7ac2b45c7b88f2b8357bbb62c`
- New hash: `433fcb71707904dd0b7a90b34b23384e1d6cef1e85dae5c2329e6def13d9f095`
- Detected: 2026-10-19
- Inferred type: `amendment` (heuristic — confirm manually; pages often mention historical repeals)

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

**Note:** the bot does **not** advance `last_verified` on hash drift alone (focus-group 2026-07-23). Confirm mapped articles before bumping it; no obligatory legal-review gate.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Cooperatives Act (Alberta)** at https://www.alberta.ca/.
2. Compare each article referenced in `CA/AB/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. **Only then** update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file (verification stamp).
5. If mandatory provisions changed, update dependent governance documents.
6. If this is only site chrome noise, keep the new hash baseline and close the RFC without advancing `last_verified`.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://www.alberta.ca/. Prior last_verified: 2026-07-15.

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
