# Monitoring Notes — VEGAS/HSE
## KPIs
- Builddauer (p50/p95), Fehlerquote, Testanzahl, Flakes
- Startzeit VEGAS (ms), Crashrate, Feature-Usage (falls vorhanden)

## Panels-Checkliste
- Titel + Beschreibung (Ziel)
- Query + Legende nachvollziehbar
- Zeitaggregation (binning) konsistent
- Thresholds/Alerts dokumentiert (Owner, Kanal)

## Alerting
- Kanal: {{Teams/Slack/Email}}  
- Rule: {{Wenn Metrik X > Y für Z Zeit}}  
- Runbook-Link: {{…}}
