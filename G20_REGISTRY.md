# G20 co-operative jurisdictions — COOP-OS map

**Machine source:** [`G20_REGISTRY.json`](./G20_REGISTRY.json)  
**Updated:** 2026-07-13

This catalogue answers: *which legal systems in the G20 govern co-operatives, and at what level?*

Like **Canada** (provincial co-op statutes + optional federal multi-provincial charter), several G20 members are **not** single national co-op codes.

## Status legend

| Status | Meaning |
|---|---|
| `live` | Handbook compiler + filled concordance/bots |
| `scaffold` | Folder + INTENT_MAP + bot stubs (needs legal fill-in) |
| `planned` | Registry only — run scaffold when ready |

## Hierarchy reminder

```
Local co-op statute (national or subnational)
        ↓
COOP-OS Core intents
        ↓
Jurisdiction module (this tree)
        ↓
Adopter documents
```

## By G20 member

| G20 | Level of co-op law | COOP-OS leaves (examples) |
|---|---|---|
| **Argentina** | National | `AR` |
| **Australia** | **State / territory** (Co-operatives National Law + application acts) | `AU/NSW`, `AU/VIC`, `AU/QLD`, … |
| **Brazil** | National | `BR` |
| **Canada** | **Provincial** (+ optional federal multi-provincial) | `CA/QC`, `CA/ON`, `CA/MB`, `CA/BC` (live); more planned |
| **China** | National (multiple co-op vehicle types) | `CN` |
| **France** | National | `FR` |
| **Germany** | National GenG (Länder administer) | `DE` |
| **India** | **Mixed** — multi-state federal + **state** co-op acts | `IN/MULTI`, `IN/MH`, … |
| **Indonesia** | National | `ID` |
| **Italy** | National (Civil Code + special) | `IT` |
| **Japan** | National **sectoral** acts (not one general code) | `JP` |
| **Korea** | National framework + sectoral | `KR` |
| **Mexico** | National LGSC | `MX` |
| **Russia** | National federal acts | `RU` |
| **Saudi Arabia** | National (verify framework) | `SA` |
| **South Africa** | National Co-operatives Act | `ZA` |
| **Türkiye** | National | `TR` |
| **United Kingdom** | UK societies act (+ nations nuances) | `GB/EWS`, `GB/SCT`… |
| **United States** | **State** statutes (+ limited federal sectoral) | `US/NY`, `US/CA`, … |
| **European Union** | Optional **SCE** regulation — not a substitute for national law | `EU/SCE` |
| **African Union** | Coordination only — use national leaves (e.g. `ZA`) | `AU` (planned pointer) |

## How to add or promote a leaf

```bash
# 1. Ensure leaf is status=scaffold in G20_REGISTRY.json
python3 scripts/scaffold_g20_jurisdictions.py

# 2. Or bootstrap one custom path
python3 scripts/bootstrap_jurisdiction.py --jurisdiction XX/YY ...

# 3. Fill CONCORDANCE + INTENT_MAP from the real statute (human / RFC)
# 4. Add compiler pack when ready for handbook UI
# 5. Set status to live in G20_REGISTRY.json
```

## Bots

- `concordance_bot` / `language_compliance_bot` discover any `*_BOT.md` under `03_JURISDICTIONS/**` (including new G20 scaffolds).
- Empty `source_url` → bot skips fetch (no false alarms).
- `intent_propagation_bot` uses INTENT_MAP surfaces once files exist.
- `repo_health_bot` expects INTENT_MAP + concordance bots on every leaf that has `*_BOT.md`.

## Integrity rules

1. **Do not invent** statutory text for scaffolds.  
2. **Do not copy** C-67.2 / CCA wording into foreign modules.  
3. Subnational leaves (AU, US, IN, CA…) are first-class — not “lesser” than national ones.  
4. Supranational forms (SCE) never override member-state co-op law for domestic co-ops.
