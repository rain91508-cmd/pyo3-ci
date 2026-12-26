# Nova CI Regression Report

- **Nova SHA:** `e55684da3b2df073de20bd3df76ec3a054ebb136`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52007966796
- **Selected suites:** riscv-tests=`False`, ACT4=`False` (filter=`all`, cosim=`True`), benchmarks=`True` (cosim=`True`), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`skipped`, benchmarks=`failure`, block=`skipped`

## Benchmarks Summary (cosim=`True`)

| Benchmark | Status | Cycles | Insts / Commits | IPC |
| :--- | :--- | ---: | ---: | ---: |
| `dhrystone.riscv` | FAIL | - | 8908 | - |
| `median.riscv` | PASS | - | 6804 | - |
| `memcpy.riscv` | PASS | - | 25673 | - |
| `mm.riscv` | FAIL | - | 35612 | - |
| `multiply.riscv` | FAIL | - | 449 | - |
| `qsort.riscv` | PASS | - | 134315 | - |
| `rsort.riscv` | PASS | - | 182560 | - |
| `spmv.riscv` | PASS | - | 37155 | - |
| `towers.riscv` | FAIL | - | 3691 | - |
| `vvadd.riscv` | PASS | - | 4069 | - |

**Benchmark cases:** 10 | **Failed:** 4

## Failed Benchmarks (4)

- `dhrystone.riscv`
- `mm.riscv`
- `multiply.riscv`
- `towers.riscv`
