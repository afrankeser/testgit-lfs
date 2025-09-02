# Merge Request: {{TITEL/KURZBESCHREIBUNG}}

## Ziel
- {{1 Satz: Was ändert sich und warum?}}

## Scope
- **Enthalten:** {{}}  
- **Nicht enthalten:** {{}}

## Änderungen (Übersicht)
- {{Stichpunkte, 3–7}}

## Definition of Done
- [ ] Lint/CI grün
- [ ] Dry-Run ok (falls Skript)
- [ ] Keine neuen Warnungen/Findings od. dokumentiert
- [ ] README/Runbook aktualisiert
- [ ] Rollback-Pfad dokumentiert

## Tests/Validierung
- **Lokal:** {{Befehle/Ergebnis}}  
- **CI:** {{Jobs/Artefakte}}  
- **Messwerte:** {{vorher/nachher, falls relevant}}

## Risiken & Rollback
- **Risiken:** {{kurz}}  
- **Rollback:** `git revert {{SHA}}` oder Feature-Flag `{{FLAG}}`

## Auswirkungen
- **Runner/Tags:** {{}}  
- **Artefakte/Pfade:** {{}}  
- **Secrets/Variablen (Namen):** {{}}

## Tickets/Referenzen
- Jira: {{KEY-123}}  
- ADR: {{ADR-xyz}}  
- Kontext: {{Link}}
