# Nova CI Regression Report

- **Nova SHA:** `960e78e412522668303e9272e736f915fedd9d92`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52196821200
- **Selected suites:** riscv-tests=`True`, ACT4=`True` (filter=`all`, cosim=`True`), benchmarks=`True` (cosim=`True`), random=`True` (uncached), block=`True`
- **Job results:** build=`success`, riscv-tests=`success`, act4=`success`, benchmarks=`success`, random=`failure`, block=`success`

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

## Random Generated Cosim Shards (uncached, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 4 | 0 |
| 2 | PASS | 4 | 0 |
| 3 | PASS | 4 | 0 |
| 4 | PASS | 4 | 0 |
| 5 | PASS | 4 | 0 |
| 6 | PASS | 4 | 0 |
| 7 | PASS | 4 | 0 |
| 8 | PASS | 4 | 0 |
| 9 | FAIL | 4 | 1 |
| 10 | FAIL | 4 | 1 |
| 11 | FAIL | 4 | 1 |
| 12 | FAIL | 4 | 1 |
| 13 | FAIL | 4 | 1 |
| 14 | FAIL | 4 | 1 |
| 15 | FAIL | 4 | 1 |
| 16 | FAIL | 4 | 1 |
| 17 | FAIL | 4 | 1 |
| 18 | FAIL | 4 | 1 |
| 19 | FAIL | 4 | 1 |
| 20 | FAIL | 4 | 1 |

**Random ELF cases:** 80 | **Failed:** 12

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

## Failed riscv-tests ELFs (0)

None.

## Failed ACT4 ELFs (0)

None.

## Failed Benchmarks (0)

None.

## Failed Random ELFs (12)

- `rand_vec_s521968212000009.elf`
- `rand_vec_s521968212000014.elf`
- `rand_vec_s521968212000019.elf`
- `rand_vec_s521968212000024.elf`
- `rand_vec_s521968212000029.elf`
- `rand_vec_s521968212000034.elf`
- `rand_vec_s521968212000039.elf`
- `rand_vec_s521968212000044.elf`
- `rand_vec_s521968212000049.elf`
- `rand_vec_s521968212000054.elf`
- `rand_vec_s521968212000059.elf`
- `rand_vec_s521968212000004.elf`

## Failed Block Tests (0)

None.
