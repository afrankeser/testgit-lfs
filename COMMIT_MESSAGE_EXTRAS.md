# Commit Message Extras — GitLab Changelog

This file complements the short convention. It collects examples and advanced options.

- Keep commit body focused (motivation, context, links).

## 1) Allowed categories for `Changelog:`

Use **exactly** one of this categories (lower case):
- `added` – new functionality
- `fixed` – bug fix  
- `changed` – changed behaviour
- `deprecated` – new deprecated feature
- `removed` – breaking removal  
- `security` – security fix  
- `performance` – performance improvement
- `other` – other changes

## 2) Existing type values:
- feat – new feature or functional enhancement.
- fix – bug fix; fixes a defect/error.
- refactor – internal restructuring without changing functional behavior.
- perf – performance improvement (faster, less memory).
- build – changes to the build system/dependencies (msbuild, nuget, cmake, package.json).
- ci – adjustments to CI/CD (GitLab jobs, pipelines, runner tags).
- docs – Pure documentation changes (README, runbooks, ADRs).
- test – Add/change tests (unit/integration/system), no production logic.
- chore – Maintenance work/housekeeping without production code changes (formatting, renaming, script maintenance).
- sec - security fix; fixes a security breach/violation

## 3) Mapping from conventional Commit **type → Changelog**

| type             | `Changelog:` category                   |
|------------------|-----------------------------------------|
| `feat`           | `added`/`changed`/`removed`|`deprecated`|
| `fix`            | `fixed`                                 |
| `refactor`       | `changed` *(if visible)* / `other`      |
| `perf`           | `performance`                           |
| `ci`/`build`     | `other`                                 |
| `docs`           | `other`                                 |
| `test`           | `other`                                 |
| `chore`          | `other`                                 |
| `sec`            | `security`                              |

## 8) Examples (copy and paste)

**Fix with issue reference**
```
fix(hse): Prevents NRE in thumbnail generator for zero-length inputs.

Root cause: Null source image when decoder fails during initialization.
Issue: https://dev.azure.com/magix/Magix.Hub/_workitems/edit/5029

Changelog: Fixed.
```

**Breaking Removal**
```
refactor(export): Remove obsolete XmlSerializer configuration.

BREAKING: Removes obsolete “vegas.xmlCompat” flag.
Documentation: Updated migration guide.

Changelog: Removed.
```

**Feature**
```
feat(vegas): add structured logging category to Serilog output

Motivation: Make log filtering by category consistent across services.
Refs: DVP-12345

Changelog: added
```

**Internal CI adjustment (track anyway)**
```
ci(pipeline): Added Windows pwsh runner tag.

Refs: DVP-11475

Changelog: Miscellaneous
```

## B) Merge requests & squashed commits
- When a MR has multiple commits and is squashed, add the `Changelog: …` trailer to the **first commit** of the MR so the final entry is kept.

## C) Reverts
- GitLab ignores a change that is **added and then reverted in the same range** if the revert commit contains the string:
  `This reverts commit <SHA>`
- If the revert commit also contains a `Changelog:` trailer, the revert **is listed** in the changelog.

## D) Optional trailers you can use
- `Issue: https://dev.azure.com/magix/Magix.Hub/_workitems/edit/5029`
- `Status: important`
- These are accessible in templates as `commit.trailers.Issue`, `commit.trailers.Status`.

## E) Generating a changelog
- **GitLab CLI (glab):**
  ```pwsh
  glab changelog generate --config-file .gitlab/changelog_config.yml > CHANGELOG.md
  ```
- **REST API:** Use the repositories changelog endpoint (see GitLab docs).

## F) Customizing output (optional)
Create `.gitlab/changelog_config.yml` to change titles, date format, and template.
Example (rename category headings, keep raw categories as-is in commits):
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
# template: |  # (optional) provide a custom rendering template
#   {% if categories %}
#   {% each categories %}
#   ### {{ title }} ({{ count }} changes)
#   {% each entries %}
#   - [{{ title }}]({{ commit.web_url }})
#   {% end %}
#   {% end %}
#   {% else %}
#   No changes.
#   {% end %}
```
## G) Style notes
- Imperative subject, present tense, <= 72 chars subject line.
- One `Changelog:` trailer per commit.
- Keep commit body focused (motivation, context, links).

## 9) Quick rules (poster)

1. **Always**: `type(scope)!: subject` + `Changelog: <category>`  
2. **Visible to users?** `added|fixed|changed` (otherwise `other`)  
3. **MR squash?** Set trailer in **first commit**  
4. **Revert?** Note “This reverts commit <SHA>”  
5. **Optional**: `Issue:`/`Status:` trailer for links/flags