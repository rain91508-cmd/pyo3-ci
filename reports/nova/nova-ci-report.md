# Nova CI Regression Report

- **Nova SHA:** `83c097fa74da71194a08c524d0356738dc07d419`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52325885867
- **Selected suites:** riscv-tests=`False`, ACT4=`True` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`False` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`success`, benchmarks=`skipped`, random=`skipped`, block=`skipped`

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 142 | 0 |
| 2 | PASS | 142 | 0 |
| 3 | PASS | 142 | 0 |
| 4 | PASS | 142 | 0 |
| 5 | PASS | 142 | 0 |
| 6 | PASS | 142 | 0 |
| 7 | PASS | 142 | 0 |
| 8 | PASS | 142 | 0 |
| 9 | PASS | 142 | 0 |
| 10 | PASS | 142 | 0 |
| 11 | PASS | 142 | 0 |
| 12 | PASS | 142 | 0 |
| 13 | PASS | 142 | 0 |
| 14 | PASS | 142 | 0 |
| 15 | PASS | 142 | 0 |
| 16 | PASS | 142 | 0 |
| 17 | PASS | 142 | 0 |
| 18 | PASS | 142 | 0 |
| 19 | PASS | 142 | 0 |
| 20 | PASS | 141 | 0 |

**ACT4 ELF cases:** 2839 | **Failed:** 0

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 116 | 0 |
| `F` | 84 | 84 | 0 |
| `I` | 51 | 51 | 0 |
| `M` | 13 | 13 | 0 |
| `Vf32` | 101 | 101 | 0 |
| `Vf64` | 66 | 66 | 0 |
| `Vls16` | 310 | 310 | 0 |
| `Vls32` | 310 | 310 | 0 |
| `Vls64` | 310 | 310 | 0 |
| `Vls8` | 310 | 310 | 0 |
| `Vx16` | 218 | 218 | 0 |
| `Vx32` | 220 | 220 | 0 |
| `Vx64` | 177 | 177 | 0 |
| `Vx8` | 216 | 216 | 0 |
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

## Failed ACT4 ELFs (0)

None.
