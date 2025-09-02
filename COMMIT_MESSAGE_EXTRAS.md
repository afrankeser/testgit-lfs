# Commit Message Extras — GitLab Changelog

This file complements the short convention. It collects examples and advanced options.

## A) Minimal examples
```
feat(vegas): add logging category to Serilog

Changelog: added
```
```
fix(hse): prevent NRE in thumbnail generator on zero-length input

Changelog: fixed
```

## B) Merge requests & squashed commits
- When a MR has multiple commits and is squashed, add the `Changelog: …` trailer to the **first commit** of the MR so the final entry is kept.

## C) Reverts
- GitLab ignores a change that is **added and then reverted in the same range** if the revert commit contains the string:
  `This reverts commit <SHA>`
- If the revert commit also contains a `Changelog:` trailer, the revert **is listed** in the changelog.

## D) Optional trailers you can use
- `Issue: https://gitlab.example.com/group/proj/-/issues/1234`
- `Status: important`
- These are accessible in templates as `commit.trailers.Issue`, `commit.trailers.Status`.

## E) Generating a changelog
- **GitLab CLI (glab):**
  ```bash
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