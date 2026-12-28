# Nova CI Regression Report

- **Nova SHA:** `31200adffb903a124da4d0fe20a3463e69383eeb`
- **Testbench:** `bare_metal`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52386235215
- **Selected suites:** riscv-tests=`False`, ACT4=`True` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`False` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`failure`, benchmarks=`skipped`, random=`skipped`, block=`skipped`

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | PASS | 150 | 0 |
| 2 | PASS | 150 | 0 |
| 3 | PASS | 150 | 0 |
| 4 | PASS | 150 | 0 |
| 5 | FAIL | 150 | 1 |
| 6 | PASS | 150 | 0 |
| 7 | PASS | 149 | 0 |
| 8 | FAIL | 149 | 1 |
| 9 | FAIL | 149 | 1 |
| 10 | FAIL | 149 | 1 |
| 11 | PASS | 149 | 0 |
| 12 | PASS | 149 | 0 |
| 13 | FAIL | 149 | 1 |
| 14 | FAIL | 149 | 1 |
| 15 | PASS | 149 | 0 |
| 16 | PASS | 149 | 0 |
| 17 | PASS | 149 | 0 |
| 18 | PASS | 149 | 0 |
| 19 | PASS | 149 | 0 |
| 20 | PASS | 149 | 0 |

**ACT4 ELF cases:** 2986 | **Failed:** 6

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 116 | 0 |
| `F` | 84 | 84 | 0 |
| `I` | 51 | 51 | 0 |
| `M` | 13 | 13 | 0 |
| `Sv` | 57 | 51 | 6 |
| `Svbare` | 3 | 3 | 0 |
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
| `Zcb` | 12 | 12 | 0 |
| `Zcd` | 4 | 4 | 0 |
| `Zcmop` | 8 | 8 | 0 |
| `Zfa` | 42 | 42 | 0 |
| `Zfh` | 123 | 123 | 0 |
| `Zfhmin` | 14 | 14 | 0 |
| `Zicbom` | 3 | 3 | 0 |
| `Zicbop` | 3 | 3 | 0 |
| `Zicboz` | 1 | 1 | 0 |
| `Zicclsm` | 20 | 20 | 0 |
| `Zicntr` | 2 | 2 | 0 |
| `Zicond` | 2 | 2 | 0 |
| `Zicsr` | 6 | 6 | 0 |
| `Zifencei` | 1 | 1 | 0 |
| `Zihpm` | 2 | 2 | 0 |
| `Zimop` | 40 | 40 | 0 |
| `Zknd` | 5 | 5 | 0 |
| `Zkne` | 4 | 4 | 0 |
| `Zknh` | 8 | 8 | 0 |
| `Zksed` | 2 | 2 | 0 |
| `Zksh` | 2 | 2 | 0 |
| `Zmmul` | 5 | 5 | 0 |

## Failed ACT4 ELFs (6)

<details>
<summary>6 failed ACT4 ELFs (click to expand)</summary>

- `priv/Sv/Sv_ExceptionsZaamoSm_sv39_exceptions_Zaamo_mprv_S_Mmode-00.elf`
- `priv/Sv/Sv_ExceptionsZaamo_sv39_exceptions_Zaamo_Smode-00.elf`
- `priv/Sv/Sv_ExceptionsZaamo_sv39_exceptions_Zaamo_Umode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrscSm_sv39_exceptions_Zalrsc_mprv_S_Mmode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrsc_sv39_exceptions_Zalrsc_Smode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrsc_sv39_exceptions_Zalrsc_Umode-00.elf`

</details>
