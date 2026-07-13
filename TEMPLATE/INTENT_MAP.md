# INTENT_MAP — [JURISDICTION]

**jurisdiction:** [COUNTRY/REGION]
**schema_version:** 1.0
**last_reviewed:** YYYY-MM-DD
**core_intents_ref:** 00_CORE/core_intents.json

> Maps universal Core intent IDs → local expression.  
> **Local statute always wins.** This map never overrides the law of this place.  
> Bots use it for top-down / bottom-up / lateral propagation of *intent*, not foreign law text.

---

## Registry

| intent_id | local_label | local_refs | binding | notes |
|---|---|---|---|---|
| mission.single | [purpose / objects / objet / but] | STATUTS_TYPE.md | mandatory | Legal synonym for filings if any |
| decisions.evidence | [local label] | REGLEMENT_REGIE_INTERNE.md | recommended | |
| neutrality.institutional | [local label] | REGLEMENT_REGIE_INTERNE.md | recommended | |
| governance.rational | [local label] | CONCORDANCE.md | mandatory | Roles map |
| deliberation.cooling | [e.g. 72h internal rule] | REGLEMENT_REGIE_INTERNE.md | supplements | Law may not require it — COOP-OS adds |
| economy.reserves | [reserve rule] | STATUTS_TYPE.md ; CONCORDANCE.md | mandatory | Floor = local law minimum |
| anti.capture | [safeguards] | REGLEMENT_REGIE_INTERNE.md | recommended | |

**binding values:** `mandatory` (law requires equivalent) · `recommended` (COOP-OS) · `supplements` (extra on top of law)

---

## Propagation notes

- When you improve a row here, run / expect `intent_propagation_bot` to:
  1. Record a bottom-up signal for that `intent_id`
  2. Open sibling RFCs in **other** jurisdictions (adapt intent under *their* law)
  3. Open a main `04_RFC/` only if the change is truly universal Core intent
- Concordance and language bots for **this** jurisdiction remain the gatekeepers of legal and linguistic particularities.
