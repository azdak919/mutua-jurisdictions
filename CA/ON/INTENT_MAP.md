# INTENT_MAP — Ontario (CA/ON)

**jurisdiction:** CA/ON
**schema_version:** 1.0
**last_reviewed:** 2026-07-13
**core_intents_ref:** 00_CORE/core_intents.json

> Maps universal Core intent IDs → Ontario expression.  
> **Co-operative Corporations Act (RSO 1990, c. C.35) always wins.**

---

## Registry

| intent_id | local_label | local_refs | binding | notes |
|---|---|---|---|---|
| mission.single | Purpose / objects | STATUTS_TYPE.md | mandatory | Handbooks: purpose/mission; statutes often “objects” |
| decisions.evidence | Evidence-based decisions | REGLEMENT_REGIE_INTERNE.md | recommended | |
| neutrality.institutional | Institutional neutrality | REGLEMENT_REGIE_INTERNE.md | recommended | |
| governance.rational | Competence-based governance | CONCORDANCE.md | mandatory | |
| deliberation.cooling | 72-hour cooling-off | REGLEMENT_REGIE_INTERNE.md | supplements | Internal; not forced by CCA |
| economy.reserves | Reserves / surplus rules | STATUTS_TYPE.md ; CONCORDANCE.md | mandatory | Floor = Act + bylaws |
| anti.capture | Anti-capture safeguards | REGLEMENT_REGIE_INTERNE.md | recommended | |

---

## Propagation notes

Sibling of CA/QC. When QC improves an intent row, review **Ontario** expression under the CCA — do not import Québec civil-law wording.
