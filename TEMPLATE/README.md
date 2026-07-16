# New Jurisdiction Template

This folder is the **canonical template** for creating a new Mutua jurisdiction module.
Copy its contents to `03_JURISDICTIONS/<COUNTRY>/<REGION>/` and fill in every `[PLACEHOLDER]`.

---

## What a jurisdiction module is

A jurisdiction module adapts the universal Mutua framework to a specific legal system.
It does **not** modify the Core — it maps Core concepts onto local law equivalents
and provides locally-compliant document templates for adopting cooperatives.

**Top-down rule:** local law → Core intent → this module → adopter docs.  
Work done in one jurisdiction should be *reproducible* elsewhere by adapting
expression (statutes, concordance, language), never by contradicting Core or
copy-pasting another country’s statute. See `07_AUTOMATION/TOP_DOWN_ADAPTATION.md`.

**Required for intent bots:** copy `TEMPLATE/INTENT_MAP.md` → `INTENT_MAP.md` and
map every ID from `00_CORE/core_intents.json` to local labels/refs.

Examples:
- `CA/QC` — Quebec, Canada (civil law, Loi sur les coopératives, Charte de la langue française)
- `CA/ON` — Ontario, Canada (common law, Co-operative Corporations Act)
- `FR` — France (Loi n° 47-1775 sur les coopératives)
- `QC/FN` — First Nations in Quebec (Indigenous governance, hybrid legal frameworks)

---

## Step-by-step creation guide

### Step 1 — Define the jurisdiction path

Choose a `COUNTRY/REGION` slug (e.g. `CA/QC`, `FR`, `US/CA`).
Create the folder at `03_JURISDICTIONS/<COUNTRY>/<REGION>/`.

### Step 2 — Fill `REF/BLUEPRINT.json`

Copy `TEMPLATE/BLUEPRINT.json.template` to `REF/BLUEPRINT.json` in your new folder.
Fill every field. This is the machine-readable entry point for bots and AI tools.

Key decisions:
- `primary_language` — the language of all governance docs in this jurisdiction.
- `monitored_laws` — at minimum, the main cooperative law and any language law.
- `cooperative_type` — the legal entity type used in this jurisdiction.

### Step 3 — Create governance documents

Minimum required files (use CA/QC as reference):

| File | Description | Language |
|---|---|---|
| `CONCORDANCE.md` | Human-readable Mutua ↔ local law mapping | jurisdiction language |
| `CONCORDANCE_BOT.md` | Machine-readable bot config + law registries | **English title**, jurisdiction language for values |
| `CONFORMITE_[TOPIC].md` | Any compliance document (language, accessibility, etc.) | jurisdiction language |
| `LANGUAGE_COMPLIANCE_BOT.md` | Machine-readable language law obligations (if applicable) | **English title** |
| `REFERENCE_LEGALE.md` | Key legal articles for quick reference | jurisdiction language |
| `LEXIQUE.md` | Mutua term ↔ local equivalent glossary | jurisdiction language |
| `STATUTS_TYPE.md` | Incorporation document template | jurisdiction language |
| `REGLEMENT_REGIE_INTERNE.md` | Internal governance rules template | jurisdiction language |
| `RELEASE_BOT.md` | Release bot config | **English title** |

### Step 4 — Cross-reference governance docs and _BOT.md files

**This is mandatory.** Each governance doc must reference its `_BOT.md` counterpart,
and each `_BOT.md` must reference its human-readable governance doc.

Pattern (governance doc):
> **Automated monitoring:** This document is coupled to `CONCORDANCE_BOT.md`.
> That file contains the machine-readable registries and bot configuration.
> (Example actual link in a real jurisdiction: [`CONCORDANCE_BOT.md`](../CA/QC/CONCORDANCE_BOT.md))

Pattern (_BOT.md footer):
> **Human-readable counterpart:** `CONCORDANCE.md` contains the
> human-readable narrative; this file contains the machine-readable registries.
> (Example: [`CONCORDANCE.md`](../CA/QC/CONCORDANCE.md))

### Step 5 — Create the RFC/ subdirectory

```
mkdir RFC/
# Add RFC/README.md (copy from CA/QC/RFC/README.md and translate)
```

### Step 6 — Create the REF/ subdirectory

```
mkdir REF/
# Copy TEMPLATE/BLUEPRINT.json.template → REF/BLUEPRINT.json (fill it in)
# Create REF/README.md (in the jurisdiction's primary language)
# Create REF/AI_PROMPT.md (in the jurisdiction's primary language)
```

### Step 7 — Configure bot files

Fill in `CONCORDANCE_BOT.md` with:
- `jurisdiction:` — your jurisdiction path (e.g. `CA/QC`)
- `law:` — the main cooperative law name
- `source_url:` — the official law source URL to monitor
- `schema_version: 1.0`

### Step 8 — Register in `08_ADOPTERS/README.md`

Once your jurisdiction module is complete and validated, add it to the adopters registry.

---

## Naming conventions

| Convention | Rule |
|---|---|
| Folder names | UPPERCASE (e.g. `CA/QC`, `FR`, `TEMPLATE`) |
| Governance document names | UPPERCASE, jurisdiction language (e.g. `CONCORDANCE.md`, `STATUTS_TYPE.md`) |
| Bot config file names | UPPERCASE + `_BOT.md` suffix, English title inside |
| REF/ file names | UPPERCASE (e.g. `BLUEPRINT.json`, `AI_PROMPT.md`) |

---

## Language policy

| File type | Language rule |
|---|---|
| `*_BOT.md` files | **English title and section headings** — for bot compatibility. Field values and registry content in the jurisdiction's primary language. |
| Governance docs (`.md`) | Jurisdiction's primary language |
| `REF/BLUEPRINT.json` | English keys, jurisdiction-language values |
| `REF/AI_PROMPT.md` | Jurisdiction's primary language |
| `REF/README.md` | Jurisdiction's primary language |
| `RFC/README.md` | Jurisdiction's primary language |

---

## Files in this template folder

| File | Description |
|---|---|
| `README.md` | This guide |
| `BLUEPRINT.json.template` | Template for `REF/BLUEPRINT.json` |
| `generator_config.example.json` | Future data-driven web generator config (see below) |

## Token-efficient workflow for adding jurisdictions (highly recommended)

When using an LLM (Grok, Claude, GPT, etc.) to help create a new jurisdiction:

1. **Always run first**:
   ```bash
   python scripts/bootstrap_jurisdiction.py \
     --jurisdiction CA/XX \
     --name "..." \
     --primary-language en \
     --law-name "..." \
     --law-url "https://..."
   ```
   This creates the skeleton + a tiny raw law snippet using only the TEMPLATE.

2. Use the optimized prompt in `PROMPTS/add_new_jurisdiction.md`.  
   It explicitly forbids pasting full QC or ON folders. The total context usually stays well under 10-12k tokens for the first good draft.

3. Future improvement (big win): We are moving toward a single config-driven generator.  
   Adding a jurisdiction will then mean creating only a small `generator_config.json` (see `generator_config.example.json`) instead of copying/duplicating 50+ KB of HTML + JS. This is the single biggest lever for long-term token + maintenance efficiency.

## Recommended open-source additions for efficiency (2026)

- `instructor` or `outlines` (structured/typed LLM output) → dramatically fewer retries and wasted tokens when drafting legal text.
- `tiktoken` → measure and optimize every AI-assisted prompt you use.
- `beautifulsoup4` + `readability-lxml` (already partially used in bootstrap) for cleaner law scraping in bots.
- Lightweight local RAG (even just `rank-bm25` + the existing files) so the LLM only retrieves relevant sections instead of you manually selecting context.

## New: Extremely simple survey for people with no prior experience

Each jurisdiction now has a `REF/form_options.json` (see TEMPLATE for the base).

This powers friendly dropdowns and suggested lists in the web generators for:
- Mission / object (pre-written, legally safe templates + custom)
- Common fields of activity / services
- Board size and term length (recommended values)
- Territory suggestions
- Member commitments / vision ideas

Instead of staring at blank textareas, users pick from jurisdiction-approved options. "Custom" always reveals a free text field.

The generators for QC and ON have been updated with these guided selects.

A dedicated bot `scripts/form_options_catalog_bot.py` helps generate and keep these option lists in sync with the STATUTS_TYPE.md + CONCORDANCE.md when you add or update a jurisdiction.

---

*This template is part of Mutua framework. Governed under [Mutua licensing](https://github.com/azdak919/mutua/blob/main/LICENSING.md).*
