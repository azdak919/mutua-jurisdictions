# Optimized Prompt: Add a New Jurisdiction (Low Token Usage)

**Goal:** Add support for a new jurisdiction (e.g. CA/AB, CA/BC, FR, etc.) while consuming as few LLM tokens as possible.

## Hard Rules (enforce these)
- NEVER paste entire existing jurisdiction folders (QC or ON) into the prompt.
- Only reference:
  - `03_JURISDICTIONS/TEMPLATE/README.md`
  - `03_JURISDICTIONS/TEMPLATE/BLUEPRINT.json.template`
  - `03_JURISDICTIONS/CA/ON/` (or the closest common-law example) — but only the 2-3 smallest files (STATUTS_TYPE.md + CONCORDANCE.md)
  - The scaffolded folder created by `scripts/bootstrap_jurisdiction.py`
  - `00_CORE/MISSION_AND_PRINCIPLES.md` (English reference)
  - `00_CORE/CONSTITUTIONAL_CHARTER.md` (English reference)
- Use the `scripts/bootstrap_jurisdiction.py` first — it already creates 80% of the skeleton with tiny context.
- Prefer producing diffs or small complete files rather than full rewrites.
- For the web generator: propose *only the configuration differences* or a small JSON schema. Do not duplicate the full HTML/JS.

## Minimal Context You Should Send

1. The output of running `python scripts/bootstrap_jurisdiction.py ...`
2. The small `REF/raw_law_snippet.txt` (if fetched)
3. This prompt file
4. The 4-5 tiny files listed in the Rules above

## Task Checklist (ask the model to do only what is needed)

- Complete `REF/BLUEPRINT.json`
- Flesh out `CONCORDANCE.md` with accurate local law mappings (use the raw law snippet + your knowledge)
- Produce a solid first draft of `STATUTS_TYPE.md` (base it on the ON template structure)
- Produce a first draft of `REGLEMENT_REGIE_INTERNE.md`
- If a web survey/generator is required:
  - Either describe the minimal JSON config that would drive the existing generator, **or**
  - Provide only a small patch file showing what labels, legal references, and default articles change for the new jurisdiction.
- Update `CONCORDANCE_BOT.md` with the real section IDs once known.
- Create a minimal `RFC/` initial scan file.

## Output Format (token efficient)

Return only changed files as clean markdown code blocks with the full new content (or clear diffs when small).

Example header for each file:

```markdown
### 03_JURISDICTIONS/CA/AB/CONCORDANCE.md
```

Do not add extra explanation outside the files unless asked.

## Why This Prompt Is Token-Efficient

- The bootstrap script + this prompt + one small example jurisdiction typically stays under 8-12k tokens for the first pass.
- Follow-up iterations can be done with even smaller diffs.
- This is the recommended workflow for scaling COOP-OS to many jurisdictions without exploding context costs.

---

**Run this first (one-time):**

```bash
python scripts/bootstrap_jurisdiction.py \
  --jurisdiction CA/AB \
  --name "Alberta, Canada" \
  --primary-language en \
  --law-name "Cooperatives Act" \
  --law-url "https://www.alberta.ca/cooperatives-act" \
  --country CA \
  --legal-system common_law
```

Then feed the printed minimal prompt + the files it created into your LLM.