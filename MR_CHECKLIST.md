# MR Checkliste (Kurz)
1. Annahmen + DoD oben gepflegt
2. CI-Lint ok (`glab ci lint -f .gitlab-ci.yml`)
3. Artefakte **physisch** im `CI_PROJECT_DIR`
4. `rules`/`needs` minimal, DAG sinnvoll
5. Runner-Tags/Plattformen korrekt (amd/intel/nvidia/windows)
6. Pfade/Encoding getestet (Leerzeichen/UTF-8)
7. Keine Secrets im Klartext
8. Rollback dokumentiert
