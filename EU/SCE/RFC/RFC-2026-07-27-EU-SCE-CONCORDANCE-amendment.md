# RFC AUTO-EU-SCE-CONCORDANCE: [BOT] CONCORDANCE change detected — EU/SCE (amendment)

**Proposer:** concordance-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-07-27
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The source law **Council Regulation (EC) No 1435/2003 on the Statute for a European Cooperative Society (SCE)** (EU/SCE) appears to have changed.

- Source: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003R1435
- Previous hash: `bf692a7e00e07cf3ad7ec32c285c1a49ad0fc4841eadbdb622780e55a0f86144`
- New hash: `bc74bf86fbc31be6dd4708f2ef0eb52541c5fe408ca2ae30e9964813588040f0`
- Detected: 2026-07-27
- Inferred type: `amendment` (heuristic — confirm manually; pages often mention historical repeals)

Review the CONCORDANCE registry entries to confirm whether any mapped articles, roles, processes, member categories, or economic mechanisms are affected.

**Note:** the bot does **not** advance human-facing `last_verified` until a maintainer confirms the mapped articles (focus-group 2026-07-23).

---

## 2. Proposed Solution

1. Fetch and review the updated text of **Council Regulation (EC) No 1435/2003 on the Statute for a European Cooperative Society (SCE)** at https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003R1435.
2. Compare each article referenced in `EU/SCE/CONCORDANCE_BOT.md`.
3. Update the CONCORDANCE registry rows where the legal text has changed.
4. **Only then** update `law_version` and `last_verified` in the CONCORDANCE_BOT.md file (human verification stamp).
5. If mandatory provisions changed, update dependent governance documents.
6. If this is only site chrome noise, keep the new hash baseline and close the RFC without advancing human `last_verified`.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003R1435. Prior human last_verified: 2026-07-15.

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
