# Nova CI Regression Report

- **Nova SHA:** `2a6896ba8c7366f0bf300126a1a07f662344494e`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52014707004
- **Selected suites:** riscv-tests=`False`, ACT4=`False` (filter=`all`, cosim=`True`), benchmarks=`True` (cosim=`True`), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`skipped`, benchmarks=`success`, block=`skipped`

## Benchmarks Summary (cosim=`True`)

| Benchmark | Status | Cycles | Insts / Commits | IPC |
| :--- | :--- | ---: | ---: | ---: |
| `dhrystone.riscv` | PASS | - | 10636 | - |
| `median.riscv` | PASS | - | 6804 | - |
| `memcpy.riscv` | PASS | - | 25673 | - |
| `mm.riscv` | PASS | - | 94408 | - |
| `multiply.riscv` | PASS | - | 27477 | - |
| `qsort.riscv` | PASS | - | 134315 | - |
| `rsort.riscv` | PASS | - | 182560 | - |
| `spmv.riscv` | PASS | - | 37155 | - |
| `towers.riscv` | PASS | - | 3728 | - |
| `vvadd.riscv` | PASS | - | 4069 | - |

**Benchmark cases:** 10 | **Failed:** 0

## Failed Benchmarks (0)

None.
