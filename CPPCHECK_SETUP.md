# cppcheck Setup (stabil, reproduzierbar)

## Methode
**Bevorzugt:** `compile_commands.json` (aus Buildsystem)  
**Alternative:** `--project=solution.sln` **nur** mit ergänzten `--defines/--includes`

## Schritte (Beispiel)
1. Compile DB erzeugen (MSBuild/VS):
   - `cmake -S . -B build -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`
   - oder `bear -- msbuild solution.sln /t:Rebuild /p:Configuration=Release`
2. cppcheck ausführen:
   ```pwsh
   cppcheck --project=build/compile_commands.json `
     --enable=warning,style,performance,portability `
     --inline-suppr --suppressions-list=cppcheck.suppress `
     --library=windows `
     -i external/ -i build/ -i out/
   ```

## Excludes
- `-i` für generierte/3rd-Party/Build-Ordner

## Suppressions
- Datei `cppcheck.suppress` im Repo versionieren

## Reproduzierbarkeit
- Version pinnen (`cppcheck --version` ins Log)
- Defines/Includes aus Compile DB übernehmen
