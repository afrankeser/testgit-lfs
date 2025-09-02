// Beispiel: Anzahl **unique** Tests pro Build (version_build)
// Messdatensatz muss Spalten: _time, test_name, version_build haben

from(bucket: "{{BUCKET}}")
  |> range(start: -30d)
  |> filter(fn: (r) => r._measurement == "{{MEASUREMENT}}")
  |> filter(fn: (r) => exists r.version_build and exists r.test_name)
  |> group(columns: ["version_build"])
  |> keep(columns: ["_time","test_name","version_build"])
  |> distinct(column: "test_name")
  |> group(columns: ["version_build"])
  |> count(column: "test_name")
  |> rename(columns: {_value: "unique_tests"})
  |> yield(name: "unique_tests_per_build")
