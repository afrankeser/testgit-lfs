# Commit Messages — GitLab compatible (Concise)
**Goal:** Enable GitLab to generate a changelog from commits.

## 1) Format 
```
type(scope): short imperative subject <= 72 chars subject line.
```
- Body (optional): focused (motivation, context, links)

- **Required trailer:** `Changelog: <category>`

## 2) <category> (exact values)
`added`, `fixed`, `changed`, `deprecated`, `removed`, `security`, `performance`, `other`

## 3) Mapping from conventional Commit **type → Changelog**

| type             | `Changelog:` category                   |
|------------------|-----------------------------------------|
| `feat`           | `added`/`changed`/`removed`|`deprecated`|
| `fix`            | `fixed`                                 |
| `refactor`       | `changed` *(if visible)* / `other`      |
| `perf`           | `performance`                           |
| `sec`            | `security`                              |
| `ci`             | `other`                                 |
| `test`           | `other`                                 |
| `clean`          | `other`                                 |
| `docs`           | `other`                                 |

## 4) Example
```
fix(hse): prevent NRE in thumbnail generator on zero-length input

Root cause: null source image when decoder fails initialization
Refs: DVP-12345

Changelog: fixed
```

> Details, further examples, and advanced options: see `COMMIT_MESSAGE_EXTRAS.md`.
