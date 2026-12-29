# Nova CI Reports

This directory holds the aggregated regression report and TSV artifacts published by
`.github/workflows/nova-ci.yaml` (using `GITHUB_TOKEN` to push strictly to `reports/nova/`,
leaving `reports/latest/` reserved for `pyo3-ci`).

Each newly generated run publishes `nova-ci-results.tsv` and
`nova-ci-results.csv` with the same columns:

| Column | Description |
| --- | --- |
| `status` | Case pass/fail status (unchanged) |
| `case` | ELF or block-test name |
| `source` | Shard or block-test source |
| `cycles` | Actual Nova DUT cycles at completion or runtime failure |
| `instructions` | Actual Nova DUT committed-instruction count |
| `ipc` | Instructions divided by cycles, rounded to 3 decimal places |

The counters are collected from the final Nova runner log for every ELF
suite (riscv-tests, ACT4, benchmarks, random) in either testbench. Co-simulation
requires a Nova revision that emits the DUT counters in its `RESULT` line;
Sail comparison steps are not a substitute. A dash means not available
(for example, a block-level test, older co-simulation runner, missing log,
or failure before counters are emitted). Failed simulations may report
partial counts. Zero cycles produces an unavailable IPC.
