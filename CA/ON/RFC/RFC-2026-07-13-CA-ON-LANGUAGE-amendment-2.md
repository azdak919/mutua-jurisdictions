> **Maintenance note (2026-07-13):** This RFC may be a *false positive* from hash algorithm migration / dynamic page chrome. Prefer the later `amendment` or re-baseline after `CONTENT_HASH_ALGO_VERSION=2`. Close if no real law change.

# RFC AUTO-CA-ON-LANGUAGE: [BOT] LANGUAGE change detected — CA/ON (amendment)

**Proposer:** language-bot (automated)
**Status:** Draft
**Date Submitted:** 2026-07-13
**Cooling-Off End Date:** YYYY-MM-DD *(72 hours after submission)*
**Decision Date:** YYYY-MM-DD *(to be filled upon finalization)*

---

## 1. Problem Statement

The language law **French Language Services Act (RSO 1990, c F.32)** (CA/ON) appears to have changed.

- Source: https://www.ontario.ca/laws/statute/90f32
- Previous hash: `507d008deaa9d865f28f930f075fa0988ff565ea6ed2aa0ae11e9d1133164ad8`
- New hash: `40dd341157f2070d759341b0c0de2eb362cf2856c14cec26579668486dce2222`
- Detected: 2026-07-13

Review all obligation registry entries to confirm whether any obligations have been added, amended, or repealed.

---

## 2. Proposed Solution

1. Fetch and review the updated text of **French Language Services Act (RSO 1990, c F.32)** at https://www.ontario.ca/laws/statute/90f32.
2. Compare each obligation in `03_JURISDICTIONS/CA/ON/LANGUAGE_COMPLIANCE_BOT.md`.
3. Update `status`, `obligation`, and `notes` fields for affected rows.
4. Update `law_version` and `last_verified` in the LANGUAGE_COMPLIANCE_BOT.md file.
5. Communicate any new obligations to members and Domain Maintainer (Legal).
6. If this is only site chrome noise, re-baseline the hash and close the RFC.

---

## 3. Supporting Evidence

Stabilized content hash comparison of https://www.ontario.ca/laws/statute/90f32 since 2026-07-13.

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

*This proposal is governed by the [Decision Process](../01_GOVERNANCE/DECISION_PROCESS.md) and the [Mutua licensing](https://github.com/azdak919/mutua/blob/main/LICENSING.md).*


---

## Affected Obligation IDs (preliminary)

- OBL-ON-LNG-001


---

## Hierarchy reminder (Mutua top-down)

1. **Local statute / public law** always prevails.
2. **Mutua Core** (`00_CORE/`) holds universal intent (mission, evidence, neutrality, deliberation, reserves).
3. **Jurisdiction modules** adapt Core expression to local law — they do not invent cross-jurisdiction mixes.
4. Prefer changing *local expression* in this jurisdiction; if universal intent must change, open a **main** RFC in `04_RFC/` and update Core after review.
5. After a local improvement, bots should re-scan **sibling** jurisdictions for the same Core intent (adapted wording), never copy-paste foreign statute text.

See `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.
