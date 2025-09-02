# Commit Messages — Konvention (angepasst)
Format (Conventional Commits):
```
type(scope)!: kurze Beschreibung
```
**type:** feat | fix | refactor | perf | build | ci | docs | test | chore  
**scope:** modul/komponente (z. B. vegas, hse, pipeline)  
`!` bei Breaking Change.

**Beispiele**
- `feat(vegas): add category to Serilog output`
- `ci(pipeline): add manual system tests matrix`
- `fix(hse): thumbnail generation nullref`

**Body (optional)**
- Kontext/Grund, Links zu Tickets/MRs
