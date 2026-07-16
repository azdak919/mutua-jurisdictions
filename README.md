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

## License and reuse

- **License:** COSL-1.0 Draft — [`LICENSE.md`](./LICENSE.md)
- **Matrix (hub):** https://github.com/azdak919/mutua/blob/main/LICENSING.md

Jurisdiction modules are local expressions of Mutua. COSL-1.0 is preserved as the primary license for this normative/jurisdictional content. Attribution §3.1 and share-alike §3.2 are especially relevant for adaptations. Grade (S0–S3) is maturity, not a license change.

## Registry (Mutua Atlas catalogue)

Canonical catalogue: [`registry/registry.json`](./registry/registry.json) + [`registry/schema.json`](./registry/schema.json).

This is **not** a source of legal rules. Legal truth remains in each leaf folder.
