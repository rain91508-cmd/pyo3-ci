# Nova CI Regression Report

- **Nova SHA:** `e55684da3b2df073de20bd3df76ec3a054ebb136`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52005662089
- **Selected suites:** riscv-tests=`True`, ACT4=`True` (filter=`all`, cosim=`True`), block=`True`
- **Job results:** build=`success`, riscv-tests=`success`, act4=`success`, block=`success`

## riscv-tests Cosim Shards (4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 25 | 0 |
| 2 | PASS | 24 | 0 |
| 3 | PASS | 24 | 0 |
| 4 | PASS | 24 | 0 |
| 5 | PASS | 24 | 0 |
| 6 | PASS | 24 | 0 |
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
| 18 | PASS | 24 | 0 |
| 19 | PASS | 24 | 0 |
| 20 | PASS | 24 | 0 |

**riscv-tests ELF cases:** 481 | **Failed:** 0

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 31 | 0 |
| 2 | PASS | 30 | 0 |
| 3 | PASS | 30 | 0 |
| 4 | PASS | 30 | 0 |
| 5 | PASS | 30 | 0 |
| 6 | PASS | 30 | 0 |
| 7 | PASS | 30 | 0 |
| 8 | PASS | 30 | 0 |
| 9 | PASS | 30 | 0 |
| 10 | PASS | 30 | 0 |
| 11 | PASS | 30 | 0 |
| 12 | PASS | 30 | 0 |
| 13 | PASS | 30 | 0 |
| 14 | PASS | 30 | 0 |
| 15 | PASS | 30 | 0 |
| 16 | PASS | 30 | 0 |
| 17 | PASS | 30 | 0 |
| 18 | PASS | 30 | 0 |
| 19 | PASS | 30 | 0 |
| 20 | PASS | 30 | 0 |

**ACT4 ELF cases:** 601 | **Failed:** 0

## Block-Level Tests (Consolidated)

- `block status=PASS fail=0 rc=0`

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 116 | 0 |
| `F` | 84 | 84 | 0 |
| `I` | 51 | 51 | 0 |
| `M` | 13 | 13 | 0 |
| `Zaamo` | 18 | 18 | 0 |
| `Zalrsc` | 4 | 4 | 0 |
| `Zba` | 8 | 8 | 0 |
| `Zbb` | 24 | 24 | 0 |
| `Zbc` | 3 | 3 | 0 |
| `Zbkb` | 14 | 14 | 0 |
| `Zbkc` | 2 | 2 | 0 |
| `Zbkx` | 2 | 2 | 0 |
| `Zbs` | 8 | 8 | 0 |
| `Zca` | 32 | 32 | 0 |
| `Zcd` | 4 | 4 | 0 |
| `Zfa` | 42 | 42 | 0 |
| `Zfh` | 123 | 123 | 0 |
| `Zfhmin` | 14 | 14 | 0 |
| `Zicboz` | 1 | 1 | 0 |
| `Zicclsm` | 20 | 20 | 0 |
| `Zicntr` | 2 | 2 | 0 |
| `Zicond` | 2 | 2 | 0 |
| `Zicsr` | 6 | 6 | 0 |
| `Zifencei` | 1 | 1 | 0 |
| `Zihpm` | 2 | 2 | 0 |
| `Zmmul` | 5 | 5 | 0 |

## Failed riscv-tests ELFs (0)

None.

## Failed ACT4 ELFs (0)

None.

## Failed Block Tests (0)

None.
