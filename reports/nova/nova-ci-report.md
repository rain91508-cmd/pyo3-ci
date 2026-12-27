# Nova CI Regression Report

- **Nova SHA:** `439f6cc2d1c8b262c07f0ff967bb2a232b0b84e4`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52037182549
- **Selected suites:** riscv-tests=`False`, ACT4=`False` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`True` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`skipped`, benchmarks=`skipped`, random=`failure`, block=`skipped`

## Random Generated Cosim Shards (uncached, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 4 | 0 |
| 2 | PASS | 4 | 0 |
| 3 | FAIL | 4 | 1 |
| 4 | PASS | 4 | 0 |
| 5 | PASS | 4 | 0 |
| 6 | FAIL | 4 | 1 |
| 7 | FAIL | 4 | 1 |
| 8 | PASS | 4 | 0 |
| 9 | PASS | 4 | 0 |
| 10 | PASS | 4 | 0 |
| 11 | PASS | 4 | 0 |
| 12 | PASS | 4 | 0 |
| 13 | PASS | 4 | 0 |
| 14 | PASS | 4 | 0 |
| 15 | FAIL | 4 | 1 |
| 16 | PASS | 4 | 0 |
| 17 | PASS | 4 | 0 |
| 18 | PASS | 3 | 0 |
| 19 | FAIL | 3 | 1 |

**Random ELF cases:** 74 | **Failed:** 5

## Failed Random ELFs (5)

- `rand_atomic_s520371825490002.elf`
- `rand_atomic_s520371825490018.elf`
- `aapg_rv64gc_s520371825495018.elf`
- `aapg_rv64gc_s520371825495027.elf`
- `aapg_rv64gc_s520371825495028.elf`
