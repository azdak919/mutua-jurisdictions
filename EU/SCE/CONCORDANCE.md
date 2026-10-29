# Concordance — European Cooperative Society (SCE)

**Status:** Draft scaffold  
**Jurisdiction:** EU/SCE

> Map Mutua Core concepts to **local** co-operative law. Do not copy foreign statute text.

## Law pointer

- Council Regulation (EC) No 1435/2003 on the Statute for a European Cooperative Society (SCE)
- URL (verify): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003R1435

## TODO

- [ ] Roles table (Lead Maintainer ↔ local board office)
- [ ] Processes (RFC ↔ members’ meeting / board)
- [ ] Member classes
- [ ] Economic mechanisms (reserves, patronage)
- [ ] Norm hierarchy (local statute always first)

**Automated monitoring:** configured in [`REF/BLUEPRINT.json`](./REF/BLUEPRINT.json)

## Survival clauses: Mutua default vs law

| Clause | Mutua default | Law | Rule applied |
|---|---|---|---|
| Indivisible reserve | 10% of surplus, up to 50% of capital | Regulation (EC) No 1435/2003, art. 65: at least 15% until the reserve equals the minimum capital | 15% minimum (law) |
| Asset lock, conversion at 3/4 | yes | where the law forbids it or sets another destination, the law applies | Mutua default unless the law says otherwise |
| Share redemption | par value, 3 years, 10%/year, suspension | the law may set other deadlines or limits | the stricter rule |
| Annual meeting, training, disputes, conflicts of interest | see REGLEMENT_REGIE_INTERNE.md | legal deadlines if shorter | the stricter rule |

Research sources: `mutua-studio/docs/SOURCES-SURVIE.md`.
