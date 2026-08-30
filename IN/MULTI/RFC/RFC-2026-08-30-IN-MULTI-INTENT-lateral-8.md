# RFC AUTO-IN-MULTI-INTENT: [BOT] INTENT change detected — IN/MULTI (lateral)

**Proposer:** intent-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-08-30
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

**Lateral signal:** jurisdiction **AU/TAS** improved expression of intent(s) `mission.single`, `decisions.evidence`, `neutrality.institutional`, `governance.rational`, `deliberation.cooling`, `economy.reserves`, `anti.capture`.

Please review whether **IN/MULTI** should adapt the **same intent** under **IN/MULTI local law**.

**Do not** copy AU/TAS statute or civil/common-law wording blindly.

**Priority (never reverse):** local statute > Core intent > jurisdiction module > adopter docs.

Concordance and language-compliance bots for each jurisdiction remain the gatekeepers of local legal and linguistic particularities. This RFC proposes *intent alignment only* — never paste foreign statute text across borders.

See `00_CORE/INTENT_REGISTRY.md` and `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.

---

## 2. Proposed Solution

1. Compare `AU/TAS/INTENT_MAP.md` rows for `mission.single`, `decisions.evidence`, `neutrality.institutional`, `governance.rational`, `deliberation.cooling`, `economy.reserves`, `anti.capture` with this module.
2. If the *intent* is already well expressed here → note and close.
3. If a clearer local expression is needed → update INTENT_MAP + local templates only as allowed by this jurisdiction’s law.
4. Defer to concordance_bot / language_compliance_bot for legal/linguistic gates.


---

## 3. Supporting Evidence

Peer jurisdiction change: AU/TAS.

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
