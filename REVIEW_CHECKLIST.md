# Code Review Checkliste
## Allgemein
- [ ] Verständlicher Scope, kein Scope-Drift
- [ ] Tests vorhanden/angepasst
- [ ] Fehlerfälle behandeln (non-zero exit / Exceptions)

## C++
- [ ] Toolchain kompatibel (MSVC/SDK/C++20/23)
- [ ] Warnings neu? Falls ja: Begründung
- [ ] Headers/Defines stabil (keine impliziten Annahmen)

## C#
- [ ] Nullability/Async sauber
- [ ] Logging mit Kategorie/Korrelation

## PowerShell
- [ ] `Set-StrictMode -Version Latest`, `$ErrorActionPreference='Stop'`
- [ ] `CmdletBinding(SupportsShouldProcess)` für -WhatIf/-Confirm
- [ ] Idempotenz: Mehrfachlauf ohne Seiteneffekte
