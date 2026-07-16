# Mutua Jurisdictions (`mutua-jurisdictions`)

All local-law modules for Mutua in **one repository**. Each leaf (e.g. `CA/QC`) remains an isolated unit for LLM work packages.

**GitHub owner:** `azdak919`

## History and provenance

Extracted with **`git filter-repo`** from [`azdak919/mutua`](https://github.com/azdak919/mutua)
(original project: `coop-os-draft` → renamed `mutua`).

- Extraction tip: monorepo commit tagged `legacy-monorepo-final` on `mutua`
- Preserved paths: former `03_JURISDICTIONS/**` (now repo root), `releases/`, `PROMPTS/`
- Full monorepo history also at tag `legacy-monorepo-final` and [`mutua-legacy`](https://github.com/azdak919/mutua-legacy)

## Layout

Jurisdiction leaves at repository root (`CA/QC`, `FR`, …), plus:

- `G20_REGISTRY.json` — machine map
- `TEMPLATE/` — new leaf skeleton
- `releases/` — versioned jurisdiction release notes
- `PROMPTS/` — low-token maintainer prompts

## Grades (S0–S3)

Studio and the hub must display grades honestly. S0/S1 are never “ready to file”.

## Ecosystem

- Hub + SOUL: https://github.com/azdak919/mutua  
- Standard: https://github.com/azdak919/mutua-spec  
- Studio: https://github.com/azdak919/mutua-studio  
- Ops: https://github.com/azdak919/mutua-ops  
