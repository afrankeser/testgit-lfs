# Commit Messages — GitLab‑kompatible Konvention (Changelog‑Generator)

Ziel: Commit‑Nachrichten so strukturieren, dass **GitLab aus Commits einen CHANGELOG** generieren kann. GitLab nutzt dafür **Git trailers**; relevante Einträge werden per Trailer `Changelog: <Kategorie>` erkannt und nach Kategorien gruppiert.

---

## 1) Format (Conventional Commits + GitLab Trailer)

**Kopfzeile**  
```
type(scope)!: kurze Beschreibung im Imperativ
```
**Body (optional)**  
- Kontext, Motivation, Breaking‑Hinweis, Links
- **Pflicht für Changelog:** `Changelog: <Kategorie>` (siehe Liste unten)

**Beispiel**
```
feat(vegas): add structured logging category to Serilog output

Motivation: Make log filtering by category consistent across services.
Refs: VEGA-123, MR!456

Changelog: added
```

**Wichtig:** Ein Commit wird **nur** berücksichtigt, wenn ein gültiger `Changelog:`‑Trailer vorhanden ist. Der **Titel** des Commits wird im Changelog angezeigt; die **Kategorie** stammt aus dem Trailer.

---

## 2) Zulässige Kategorien für `Changelog:`

Verwende **genau** eine dieser Kategorien (Kleinschreibung):
- `added` – neue Funktionalität  
- `fixed` – Bugfix  
- `changed` – verändertes Verhalten/Anpassung  
- `deprecated` – neue Deprecation‑Ankündigung  
- `removed` – Entfernung/Breaking Removal  
- `security` – Sicherheitsfix  
- `performance` – Performance‑Verbesserung  
- `other` – sonstige Änderungen

---

## 3) Mapping von Conventional Commit **type → Changelog**

| type             | empfohlene `Changelog:`‑Kategorie |
|------------------|-----------------------------------|
| `feat`           | `added`                           |
| `fix`            | `fixed`                           |
| `refactor`       | `changed` *(falls sichtbar)* / `other` |
| `perf`           | `performance`                     |
| `docs`           | `other`                           |
| `build`/`ci`     | `other`                           |
| `test`           | `other`                           |
| `chore`          | `other`                           |

> Faustregel: **User‑sichtbare Änderung** ⇒ `added`/`fixed`/`changed`; interne/Meta‑Änderung ⇒ `other`.

---

## 4) Hinweise für Merge Requests (Squash)

- Füge den `Changelog:`‑Trailer **im ersten Commit** des MRs ein. Beim Squash‑Merge stellt das die korrekte Erzeugung des Eintrags sicher.
- Ein MR kann mehrere relevante Commits enthalten; **pro Commit** mit `Changelog:` entsteht ein Eintrag.

---

## 5) Optionale Trailer (nützlich für Templates)

Du kannst weitere Trailer in den Commit‑Body aufnehmen; sie sind im Template verfügbar, z. B.:  
```
Issue: https://gitlab.com/gruppe/projekt/-/issues/1234
Status: important
```
Diese Trailer stehen im Template als `commit.trailers.Issue` / `commit.trailers.Status` zur Verfügung.

---

## 6) Reverts korrekt kennzeichnen

Wird ein Commit **revertiert**, kennzeichne den Revert‑Commit automatisch oder manuell so:  
```
This reverts commit <SHA>
```
Bei der Changelog‑Erzeugung werden Commits, die im selben Bereich hinzugefügt **und** wieder reverted wurden, ignoriert (sofern der Revert **keinen eigenen** `Changelog:`‑Trailer hat).

---

## 7) (Optional) Changelog erzeugen & anpassen

- **CLI (glab ≥ 1.30):**  
  ```bash
  glab changelog generate > CHANGELOG.md
  ```
  Wichtige Optionen: `--version`, `--from/--to`, `--trailer` (Standard: `Changelog`).

- **Template/Format anpassen:** Lege `.gitlab/changelog_config.yml` im Repo an, z. B.:
  ```yaml
  date_format: '%Y-%m-%d'
  categories:
    added: Features
    fixed: Bug fixes
    changed: Changes
    deprecated: Deprecations
    removed: Removals
    security: Security
    performance: Performance improvements
    other: Other
  # optional: eigenes Rendering via 'template:'
  ```
  Kategoriennamen/Template lassen sich frei mappen; GitLab gruppiert anhand der `Changelog:`‑Werte.

---

## 8) Beispiele (Copy‑Paste)

**Fix mit Issue‑Referenz**
```
fix(hse): prevent NRE in thumbnail generator on zero-length input

Root cause: null source image when decoder fails initialization
Issue: https://gitlab.com/acme/hse/-/issues/42

Changelog: fixed
```

**Breaking Removal**
```
refactor(vegas): drop legacy XmlSerializer config

BREAKING: removes deprecated 'vegas.xmlCompat' flag
Docs: updated migration guide

Changelog: removed
```

**Performance**
```
perf(mastering): parallelize checksum creation for assets
Changelog: performance
```

**Interne CI‑Anpassung (trotzdem tracken)**
```
ci(pipeline): add windows pwsh runner tag

Changelog: other
```

---

## 9) Kurzregeln (Poster)

1. **Immer**: `type(scope)!: subject` + `Changelog: <Kategorie>`  
2. **User‑sichtbar?** `added|fixed|changed` (sonst `other`)  
3. **MR‑Squash?** Trailer im **ersten Commit** setzen  
4. **Revert?** „This reverts commit <SHA>“ notieren  
5. **Optional**: `Issue:`/`Status:` Trailer für Links/Flags
