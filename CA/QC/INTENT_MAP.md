# INTENT_MAP — Québec (CA/QC)

**jurisdiction:** CA/QC
**schema_version:** 1.0
**last_reviewed:** 2026-07-13
**core_intents_ref:** 00_CORE/core_intents.json

> Maps universal Core intent IDs → expression québécoise.  
> **Loi sur les coopératives (C-67.2) and Charte de la langue française always win.**

---

## Registry

| intent_id | local_label | local_refs | binding | notes |
|---|---|---|---|---|
| mission.single | But / mission (légal : « objet ») | STATUTS_TYPE.md ; handbook generator §2–3.3 | mandatory | Manuals use but/mission; filings may say objet (C-67.2) |
| decisions.evidence | Décisions fondées sur des preuves | REGLEMENT_REGIE_INTERNE.md ; GOVERNANCE | recommended | Compatible with CA/board duties |
| neutrality.institutional | Neutralité institutionnelle | REGLEMENT_REGIE_INTERNE.md | recommended | No equivalent forced by C-67.2 — COOP-OS supplement |
| governance.rational | Gouvernance par compétence / rôles | CONCORDANCE.md §1 | mandatory | Maps to CA / administrateurs |
| deliberation.cooling | Délai de réflexion 72 h | REGLEMENT_REGIE_INTERNE.md | supplements | Not required by C-67.2; internal procedure |
| economy.reserves | Réserve générale impartageable | STATUTS_TYPE.md ; CONCORDANCE.md §4 | mandatory | Floor = art. 146–149 C-67.2 |
| anti.capture | Garde-fous anti-capture | REGLEMENT_REGIE_INTERNE.md ; handbook §4 | recommended | Freeloaders + virtuous hijacks |

---

## Propagation notes

Improvements to mission wording, reserves, or cooling-off here should trigger **lateral** review RFCs for CA/ON, CA/MB, CA/BC (same intent, their statutes). Do not copy C-67.2 text into common-law modules.
