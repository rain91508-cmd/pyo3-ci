# Nova CI Regression Report

- **Nova SHA:** `494e119da10125f80b914b76dba56810ca6dc625`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52376620338
- **Selected suites:** riscv-tests=`False`, ACT4=`True` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`False` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`failure`, benchmarks=`skipped`, random=`skipped`, block=`skipped`

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 150 | 3 |
| 2 | FAIL | 150 | 2 |
| 3 | FAIL | 150 | 3 |
| 4 | FAIL | 150 | 4 |
| 5 | FAIL | 150 | 5 |
| 6 | FAIL | 150 | 4 |
| 7 | FAIL | 149 | 2 |
| 8 | FAIL | 149 | 3 |
| 9 | FAIL | 149 | 3 |
| 10 | FAIL | 149 | 3 |
| 11 | FAIL | 149 | 2 |
| 12 | FAIL | 149 | 2 |
| 13 | FAIL | 149 | 3 |
| 14 | FAIL | 149 | 4 |
| 15 | FAIL | 149 | 3 |
| 16 | FAIL | 149 | 3 |
| 17 | FAIL | 149 | 3 |
| 18 | FAIL | 149 | 3 |
| 19 | FAIL | 149 | 3 |
| 20 | FAIL | 149 | 3 |

**ACT4 ELF cases:** 2986 | **Failed:** 61

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 116 | 0 |
| `F` | 84 | 84 | 0 |
| `I` | 51 | 51 | 0 |
| `M` | 13 | 13 | 0 |
| `Sv` | 57 | 47 | 10 |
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
| `Zcmop` | 8 | 0 | 8 |
| `Zfa` | 42 | 42 | 0 |
| `Zfh` | 123 | 123 | 0 |
| `Zfhmin` | 14 | 14 | 0 |
| `Zicbom` | 3 | 3 | 0 |
| `Zicbop` | 3 | 0 | 3 |
| `Zicboz` | 1 | 1 | 0 |
| `Zicclsm` | 20 | 20 | 0 |
| `Zicntr` | 2 | 2 | 0 |
| `Zicond` | 2 | 2 | 0 |
| `Zicsr` | 6 | 6 | 0 |
| `Zifencei` | 1 | 1 | 0 |
| `Zihpm` | 2 | 2 | 0 |
| `Zimop` | 40 | 0 | 40 |
| `Zknd` | 5 | 5 | 0 |
| `Zkne` | 4 | 4 | 0 |
| `Zknh` | 8 | 8 | 0 |
| `Zksed` | 2 | 2 | 0 |
| `Zksh` | 2 | 2 | 0 |
| `Zmmul` | 5 | 5 | 0 |

## Failed ACT4 ELFs (61)

<details>
<summary>61 failed ACT4 ELFs (click to expand)</summary>

- `priv/Sv/Sv_ExceptionsZaamoSm_sv39_exceptions_Zaamo_mprv_S_Mmode-00.elf`
- `priv/Sv/Sv_ExceptionsZaamo_sv39_exceptions_Zaamo_Smode-00.elf`
- `priv/Sv/Sv_ExceptionsZaamo_sv39_exceptions_Zaamo_Umode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrscSm_sv39_exceptions_Zalrsc_mprv_S_Mmode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrsc_sv39_exceptions_Zalrsc_Smode-00.elf`
- `priv/Sv/Sv_ExceptionsZalrsc_sv39_exceptions_Zalrsc_Umode-00.elf`
- `priv/Sv/Sv_Zicbo_sv39_zicbom_exceptions_Smode-00.elf`
- `priv/Sv/Sv_Zicbo_sv39_zicbom_exceptions_Umode-00.elf`
- `priv/Sv/Sv_Zicbo_sv39_zicbop_Smode-00.elf`
- `priv/Sv/Sv_Zicbo_sv39_zicbop_Umode-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.1-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.11-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.13-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.15-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.3-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.5-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.7-00.elf`
- `rv64i/Zcmop/Zcmop-c.mop.9-00.elf`
- `rv64i/Zicbop/Zicbop-prefetch.i-00.elf`
- `rv64i/Zicbop/Zicbop-prefetch.r-00.elf`
- `rv64i/Zicbop/Zicbop-prefetch.w-00.elf`
- `rv64i/Zimop/Zimop-mop.r.0-00.elf`
- `rv64i/Zimop/Zimop-mop.r.1-00.elf`
- `rv64i/Zimop/Zimop-mop.r.10-00.elf`
- `rv64i/Zimop/Zimop-mop.r.11-00.elf`
- `rv64i/Zimop/Zimop-mop.r.12-00.elf`
- `rv64i/Zimop/Zimop-mop.r.13-00.elf`
- `rv64i/Zimop/Zimop-mop.r.14-00.elf`
- `rv64i/Zimop/Zimop-mop.r.15-00.elf`
- `rv64i/Zimop/Zimop-mop.r.16-00.elf`
- `rv64i/Zimop/Zimop-mop.r.17-00.elf`
- `rv64i/Zimop/Zimop-mop.r.18-00.elf`
- `rv64i/Zimop/Zimop-mop.r.19-00.elf`
- `rv64i/Zimop/Zimop-mop.r.2-00.elf`
- `rv64i/Zimop/Zimop-mop.r.20-00.elf`
- `rv64i/Zimop/Zimop-mop.r.21-00.elf`
- `rv64i/Zimop/Zimop-mop.r.22-00.elf`
- `rv64i/Zimop/Zimop-mop.r.23-00.elf`
- `rv64i/Zimop/Zimop-mop.r.24-00.elf`
- `rv64i/Zimop/Zimop-mop.r.25-00.elf`
- `rv64i/Zimop/Zimop-mop.r.26-00.elf`
- `rv64i/Zimop/Zimop-mop.r.27-00.elf`
- `rv64i/Zimop/Zimop-mop.r.28-00.elf`
- `rv64i/Zimop/Zimop-mop.r.29-00.elf`
- `rv64i/Zimop/Zimop-mop.r.3-00.elf`
- `rv64i/Zimop/Zimop-mop.r.30-00.elf`
- `rv64i/Zimop/Zimop-mop.r.31-00.elf`
- `rv64i/Zimop/Zimop-mop.r.4-00.elf`
- `rv64i/Zimop/Zimop-mop.r.5-00.elf`
- `rv64i/Zimop/Zimop-mop.r.6-00.elf`
- `rv64i/Zimop/Zimop-mop.r.7-00.elf`
- `rv64i/Zimop/Zimop-mop.r.8-00.elf`
- `rv64i/Zimop/Zimop-mop.r.9-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.0-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.1-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.2-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.3-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.4-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.5-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.6-00.elf`
- `rv64i/Zimop/Zimop-mop.rr.7-00.elf`

</details>
