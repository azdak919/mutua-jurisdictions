# RFC AUTO-IN-MULTI-INTENT: [BOT] INTENT change detected — IN/MULTI (top-down)

**Proposer:** intent-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-08-09
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

**Top-down signal:** Core intent sources changed.

Affected intent IDs: `mission.single`, `decisions.evidence`, `neutrality.institutional`, `governance.rational`, `deliberation.cooling`, `economy.reserves`, `anti.capture`

Jurisdiction **IN/MULTI** must review local expression so Core intent is preserved **without contradicting local law**.

**Priority (never reverse):** local statute > Core intent > jurisdiction module > adopter docs.

Concordance and language-compliance bots for each jurisdiction remain the gatekeepers of local legal and linguistic particularities. This RFC proposes *intent alignment only* — never paste foreign statute text across borders.

See `00_CORE/INTENT_REGISTRY.md` and `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.

---

## 2. Proposed Solution

1. Open `INTENT_MAP.md` for this jurisdiction.
2. For each affected intent_id, update `local_label` / `local_refs` / notes so expression matches Core intent under **this** statute.
3. Update STATUTS_TYPE / REGLEMENT / CONCORDANCE only as needed for local law.
4. Run concordance_bot / language_compliance_bot review if law text is involved.
5. Do **not** weaken a `must_not_weaken` intent below legal minimum integrity.


---

## 3. Supporting Evidence

Core bundle hash change detected on 2026-08-09. Source of truth: `00_CORE/core_intents.json`.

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
