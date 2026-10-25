# RFC AUTO-IN-MULTI-INTENT: [BOT] INTENT change detected — IN/MULTI (local-expression)

**Proposer:** intent-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-10-25
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

Intent surface changed in **IN/MULTI** (classification: local_expression).

Touched intents: `mission.single`, `decisions.evidence`, `neutrality.institutional`, `governance.rational`, `deliberation.cooling`, `economy.reserves`, `anti.capture`

Confirm this stays within local law. Sibling jurisdictions received lateral RFCs to consider the same **intent** under their own statutes.

**Priority (never reverse):** local statute > Core intent > jurisdiction module > adopter docs.

Concordance and language-compliance bots for each jurisdiction remain the gatekeepers of local legal and linguistic particularities. This RFC proposes *intent alignment only* — never paste foreign statute text across borders.

See `00_CORE/INTENT_REGISTRY.md` and `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.

---

## 2. Proposed Solution

1. Validate against concordance / language bots for this jurisdiction.
2. Update INTENT_MAP rows if labels/refs drifted.
3. If the change was actually universal, re-open as core_candidate via a main RFC in 04_RFC/.


---

## 3. Supporting Evidence

Surface hash changed on 2026-10-25.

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
| *[Description]* | *intent-bot (automated)* | *[Section reference]* | Open / Resolved / Overruled |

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
