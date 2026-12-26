# Nova Co-Sim Regression Report

- **Nova SHA:** `75d306857db39456cfd971fd9ad46da9201de892`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/51987335723
- **Job results:** build=`success`, shards=`failure`, block=`success`

## Dynamic Cosim Shards (4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 25 | 0 |
| 2 | PASS | 24 | 0 |
| 3 | FAIL | 24 | 1 |
| 4 | PASS | 24 | 0 |
| 5 | PASS | 24 | 0 |
| 6 | FAIL | 24 | 1 |
| 7 | PASS | 24 | 0 |
| 8 | PASS | 24 | 0 |
| 9 | PASS | 24 | 0 |
| 10 | PASS | 24 | 0 |
| 11 | PASS | 24 | 0 |
| 12 | PASS | 24 | 0 |
| 13 | PASS | 24 | 0 |
| 14 | PASS | 24 | 0 |
| 15 | PASS | 24 | 0 |
| 16 | PASS | 24 | 0 |
| 17 | PASS | 24 | 0 |
| 18 | FAIL | 24 | 1 |
| 19 | PASS | 24 | 0 |
| 20 | PASS | 24 | 0 |

## Block-Level Tests (Consolidated)

- `block status=PASS fail=0 rc=0`

**Total ELF cases:** 481 | **Failed ELF cases:** 3

## Failed ELF Tests (3)

<details>
<summary>3 failed ELF tests (click to expand)</summary>

- `rv64mi-p-illegal`
- `rv64uzbs-v-bset`
- `rv64uziccid-v-ziccid`

</details>

## Failed Block Tests (0)

None.
