# Nova CI Regression Report

- **Nova SHA:** `06d36b4c7ace8bad49521f5f03e22e811930a094`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52292242984
- **Selected suites:** riscv-tests=`False`, ACT4=`True` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`False` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`failure`, benchmarks=`skipped`, random=`skipped`, block=`skipped`

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 142 | 13 |
| 2 | FAIL | 142 | 12 |
| 3 | FAIL | 142 | 15 |
| 4 | FAIL | 142 | 8 |
| 5 | FAIL | 142 | 9 |
| 6 | FAIL | 142 | 10 |
| 7 | FAIL | 142 | 8 |
| 8 | FAIL | 142 | 11 |
| 9 | FAIL | 142 | 16 |
| 10 | FAIL | 142 | 10 |
| 11 | FAIL | 142 | 16 |
| 12 | FAIL | 142 | 11 |
| 13 | FAIL | 142 | 18 |
| 14 | FAIL | 142 | 11 |
| 15 | FAIL | 142 | 14 |
| 16 | FAIL | 142 | 9 |
| 17 | FAIL | 142 | 13 |
| 18 | FAIL | 142 | 10 |
| 19 | FAIL | 142 | 14 |
| 20 | FAIL | 141 | 9 |

**ACT4 ELF cases:** 2839 | **Failed:** 237

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 116 | 0 |
| `F` | 84 | 84 | 0 |
| `I` | 51 | 51 | 0 |
| `M` | 13 | 13 | 0 |
| `Vf32` | 101 | 101 | 0 |
| `Vf64` | 66 | 65 | 1 |
| `Vls16` | 310 | 224 | 86 |
| `Vls32` | 310 | 257 | 53 |
| `Vls64` | 310 | 308 | 2 |
| `Vls8` | 310 | 218 | 92 |
| `Vx16` | 218 | 218 | 0 |
| `Vx32` | 220 | 219 | 1 |
| `Vx64` | 177 | 176 | 1 |
| `Vx8` | 216 | 215 | 1 |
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

## Failed ACT4 ELFs (237)

<details>
<summary>237 failed ACT4 ELFs (click to expand)</summary>

- `rv64i/Vf64/Vf64-vfslide1down.vf-00.elf`
- `rv64i/Vls16/Vls16-vloxseg2ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg3ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg4ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg4ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg5ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg5ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg6ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg6ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg7ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg7ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg8ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vloxseg8ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vluxseg2ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vluxseg4ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vluxseg4ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vluxseg8ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vluxseg8ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg2ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg2ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg2ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg3ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg3ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg3ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg4ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg4ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg4ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg4ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg5ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg5ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg5ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg5ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg6ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg6ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg6ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg6ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg7ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg7ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg7ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg7ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg8ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg8ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsoxseg8ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg4e16.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg4e32.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg4e8.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg6e16.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg7e16.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg8e16.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg8e32.v-00.elf`
- `rv64i/Vls16/Vls16-vsseg8e8.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg2e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg2e32.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg2e8.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg3e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg4e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg4e32.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg4e8.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg5e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg6e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg6e32.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg7e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg8e16.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg8e32.v-00.elf`
- `rv64i/Vls16/Vls16-vssseg8e8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg2ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg2ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg3ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg3ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg4ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg4ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg4ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg4ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg5ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg5ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg6ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg6ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg7ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg7ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg7ei8.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg8ei16.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg8ei32.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg8ei64.v-00.elf`
- `rv64i/Vls16/Vls16-vsuxseg8ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg2ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg4ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg5ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg6ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg7ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vloxseg8ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vluxseg2ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vluxseg4ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vluxseg8ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxei16.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg2ei16.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg2ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg2ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg2ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg3ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg4ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg4ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg4ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg5ei16.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg5ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg6ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg6ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg7ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg7ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg7ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg8ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsoxseg8ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsseg4e32.v-00.elf`
- `rv64i/Vls32/Vls32-vsseg8e16.v-00.elf`
- `rv64i/Vls32/Vls32-vsseg8e32.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg2e16.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg3e16.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg4e16.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg4e32.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg4e8.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg6e32.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg8e16.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg8e32.v-00.elf`
- `rv64i/Vls32/Vls32-vssseg8e8.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg2ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg3ei16.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg3ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg3ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg4ei16.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg4ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg4ei64.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg4ei8.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg7ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg8ei32.v-00.elf`
- `rv64i/Vls32/Vls32-vsuxseg8ei64.v-00.elf`
- `rv64i/Vls64/Vls64-vsseg4e32.v-00.elf`
- `rv64i/Vls64/Vls64-vssseg4e32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg2ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg2ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg3ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg3ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg4ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg4ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg4ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg5ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg5ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg5ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg6ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg6ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg6ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg7ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg7ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg7ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg8ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg8ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vloxseg8ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg2ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg4ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg4ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg8ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg8ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vluxseg8ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg2ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg2ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg2ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg2ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg3ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg3ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg3ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg4ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg4ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg4ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg4ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg5ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg5ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg5ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg5ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg6ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg6ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg6ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg6ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg7ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg7ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg7ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg8ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg8ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg8ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsoxseg8ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg4e16.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg4e32.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg4e8.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg6e16.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg6e8.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg7e16.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg8e16.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg8e32.v-00.elf`
- `rv64i/Vls8/Vls8-vsseg8e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg2e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg2e32.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg2e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg3e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg3e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg4e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg4e32.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg4e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg5e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg6e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg6e32.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg6e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg7e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg7e8.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg8e16.v-00.elf`
- `rv64i/Vls8/Vls8-vssseg8e8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg2ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg2ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg3ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg4ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg4ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg4ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg5ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg6ei8.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg8ei16.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg8ei32.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg8ei64.v-00.elf`
- `rv64i/Vls8/Vls8-vsuxseg8ei8.v-00.elf`
- `rv64i/Vx32/Vx32-vslide1down.vx-00.elf`
- `rv64i/Vx64/Vx64-vslide1down.vx-00.elf`
- `rv64i/Vx8/Vx8-vslide1down.vx-00.elf`

</details>
