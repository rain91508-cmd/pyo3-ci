# Nova CI Regression Report

- **Nova SHA:** `0d0cc7ce22057f939bfa4a764592430a1165fd4d`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52000283191
- **Selected suites:** riscv-tests=`False`, ACT4=`True` (filter=`all`, cosim=`True`), block=`False`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`failure`, block=`skipped`

## ACT4 Shards (filter=`all`, cosim=`True`, 4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 31 | 7 |
| 2 | FAIL | 30 | 6 |
| 3 | FAIL | 30 | 7 |
| 4 | FAIL | 30 | 6 |
| 5 | FAIL | 30 | 9 |
| 6 | FAIL | 30 | 8 |
| 7 | FAIL | 30 | 5 |
| 8 | FAIL | 30 | 9 |
| 9 | FAIL | 30 | 10 |
| 10 | FAIL | 30 | 11 |
| 11 | FAIL | 30 | 6 |
| 12 | FAIL | 30 | 8 |
| 13 | FAIL | 30 | 7 |
| 14 | FAIL | 30 | 9 |
| 15 | FAIL | 30 | 10 |
| 16 | FAIL | 30 | 9 |
| 17 | FAIL | 30 | 9 |
| 18 | FAIL | 30 | 10 |
| 19 | FAIL | 30 | 6 |
| 20 | FAIL | 30 | 3 |

**ACT4 ELF cases:** 601 | **Failed:** 155

### ACT4 Per-Extension Summary

| Extension | Total | Passed | Failed |
| :--- | ---: | ---: | ---: |
| `D` | 116 | 85 | 31 |
| `F` | 84 | 56 | 28 |
| `I` | 51 | 43 | 8 |
| `M` | 13 | 13 | 0 |
| `Zaamo` | 18 | 14 | 4 |
| `Zalrsc` | 4 | 0 | 4 |
| `Zba` | 8 | 8 | 0 |
| `Zbb` | 24 | 24 | 0 |
| `Zbc` | 3 | 3 | 0 |
| `Zbkb` | 14 | 14 | 0 |
| `Zbkc` | 2 | 2 | 0 |
| `Zbkx` | 2 | 2 | 0 |
| `Zbs` | 8 | 8 | 0 |
| `Zca` | 32 | 25 | 7 |
| `Zcd` | 4 | 4 | 0 |
| `Zfa` | 42 | 17 | 25 |
| `Zfh` | 123 | 88 | 35 |
| `Zfhmin` | 14 | 10 | 4 |
| `Zicboz` | 1 | 1 | 0 |
| `Zicclsm` | 20 | 11 | 9 |
| `Zicntr` | 2 | 2 | 0 |
| `Zicond` | 2 | 2 | 0 |
| `Zicsr` | 6 | 6 | 0 |
| `Zifencei` | 1 | 1 | 0 |
| `Zihpm` | 2 | 2 | 0 |
| `Zmmul` | 5 | 5 | 0 |

## Failed ACT4 ELFs (155)

<details>
<summary>155 failed ACT4 ELFs (click to expand)</summary>

- `rv64i/D/D-fadd.d-00.elf`
- `rv64i/D/D-fcvt.d.l-00.elf`
- `rv64i/D/D-fcvt.d.lu-00.elf`
- `rv64i/D/D-fcvt.d.s-00.elf`
- `rv64i/D/D-fcvt.l.d-00.elf`
- `rv64i/D/D-fcvt.lu.d-00.elf`
- `rv64i/D/D-fcvt.s.d-00.elf`
- `rv64i/D/D-fcvt.w.d-00.elf`
- `rv64i/D/D-fcvt.wu.d-00.elf`
- `rv64i/D/D-fdiv.d-00.elf`
- `rv64i/D/D-feq.d-00.elf`
- `rv64i/D/D-feq.s-00.elf`
- `rv64i/D/D-fle.d-00.elf`
- `rv64i/D/D-fle.s-00.elf`
- `rv64i/D/D-flt.d-00.elf`
- `rv64i/D/D-flt.s-00.elf`
- `rv64i/D/D-fmadd.d-00.elf`
- `rv64i/D/D-fmadd.d-04.elf`
- `rv64i/D/D-fmadd.d-08.elf`
- `rv64i/D/D-fmax.d-00.elf`
- `rv64i/D/D-fmin.d-00.elf`
- `rv64i/D/D-fmsub.d-00.elf`
- `rv64i/D/D-fmsub.d-04.elf`
- `rv64i/D/D-fmsub.d-08.elf`
- `rv64i/D/D-fmul.d-00.elf`
- `rv64i/D/D-fnmadd.d-00.elf`
- `rv64i/D/D-fnmadd.d-02.elf`
- `rv64i/D/D-fnmsub.d-00.elf`
- `rv64i/D/D-fnmsub.d-02.elf`
- `rv64i/D/D-fsqrt.d-00.elf`
- `rv64i/D/D-fsub.d-00.elf`
- `rv64i/F/F-fadd.s-00.elf`
- `rv64i/F/F-fcvt.l.s-00.elf`
- `rv64i/F/F-fcvt.lu.s-00.elf`
- `rv64i/F/F-fcvt.s.l-00.elf`
- `rv64i/F/F-fcvt.s.lu-00.elf`
- `rv64i/F/F-fcvt.s.w-00.elf`
- `rv64i/F/F-fcvt.s.wu-00.elf`
- `rv64i/F/F-fcvt.w.s-00.elf`
- `rv64i/F/F-fcvt.wu.s-00.elf`
- `rv64i/F/F-fdiv.s-00.elf`
- `rv64i/F/F-feq.s-00.elf`
- `rv64i/F/F-fle.s-00.elf`
- `rv64i/F/F-flt.s-00.elf`
- `rv64i/F/F-fmadd.s-00.elf`
- `rv64i/F/F-fmax.s-00.elf`
- `rv64i/F/F-fmin.s-00.elf`
- `rv64i/F/F-fmsub.s-00.elf`
- `rv64i/F/F-fmul.s-00.elf`
- `rv64i/F/F-fnmadd.s-00.elf`
- `rv64i/F/F-fnmadd.s-02.elf`
- `rv64i/F/F-fnmadd.s-04.elf`
- `rv64i/F/F-fnmadd.s-08.elf`
- `rv64i/F/F-fnmsub.s-00.elf`
- `rv64i/F/F-fnmsub.s-02.elf`
- `rv64i/F/F-fnmsub.s-04.elf`
- `rv64i/F/F-fnmsub.s-08.elf`
- `rv64i/F/F-fsqrt.s-00.elf`
- `rv64i/F/F-fsub.s-00.elf`
- `rv64i/I/I-beq-00.elf`
- `rv64i/I/I-bge-00.elf`
- `rv64i/I/I-bgeu-00.elf`
- `rv64i/I/I-blt-00.elf`
- `rv64i/I/I-bltu-00.elf`
- `rv64i/I/I-bne-00.elf`
- `rv64i/I/I-jal-00.elf`
- `rv64i/I/I-lui-00.elf`
- `rv64i/Zaamo/Zaamo-amoadd.w-00.elf`
- `rv64i/Zaamo/Zaamo-amoand.w-00.elf`
- `rv64i/Zaamo/Zaamo-amoor.d-00.elf`
- `rv64i/Zaamo/Zaamo-amoxor.w-00.elf`
- `rv64i/Zalrsc/Zalrsc-lr.d-00.elf`
- `rv64i/Zalrsc/Zalrsc-lr.w-00.elf`
- `rv64i/Zalrsc/Zalrsc-sc.d-00.elf`
- `rv64i/Zalrsc/Zalrsc-sc.w-00.elf`
- `rv64i/Zca/Zca-c.addi16sp-00.elf`
- `rv64i/Zca/Zca-c.beqz-00.elf`
- `rv64i/Zca/Zca-c.bnez-00.elf`
- `rv64i/Zca/Zca-c.j-00.elf`
- `rv64i/Zca/Zca-c.nop-00.elf`
- `rv64i/Zca/Zca-c.srai-00.elf`
- `rv64i/Zca/Zca-c.srli-00.elf`
- `rv64i/Zfa/Zfa-fleq.s-00.elf`
- `rv64i/Zfa/Zfa-fltq.s-00.elf`
- `rv64i/Zfa/Zfa-fmaxm.s-00.elf`
- `rv64i/Zfa/Zfa-fminm.s-00.elf`
- `rv64i/Zfa/Zfa-fround.s-00.elf`
- `rv64i/Zfa/Zfa-froundnx.s-00.elf`
- `rv64i/Zfa/ZfaD-fcvtmod.w.d-00.elf`
- `rv64i/Zfa/ZfaD-fleq.d-00.elf`
- `rv64i/Zfa/ZfaD-fltq.d-00.elf`
- `rv64i/Zfa/ZfaD-fmaxm.d-00.elf`
- `rv64i/Zfa/ZfaD-fmaxm.s-00.elf`
- `rv64i/Zfa/ZfaD-fminm.d-00.elf`
- `rv64i/Zfa/ZfaD-fminm.s-00.elf`
- `rv64i/Zfa/ZfaD-fround.d-00.elf`
- `rv64i/Zfa/ZfaD-froundnx.d-00.elf`
- `rv64i/Zfa/ZfaZfh-fleq.h-00.elf`
- `rv64i/Zfa/ZfaZfh-fltq.h-00.elf`
- `rv64i/Zfa/ZfaZfh-fmaxm.h-00.elf`
- `rv64i/Zfa/ZfaZfh-fmaxm.h-01.elf`
- `rv64i/Zfa/ZfaZfh-fminm.h-00.elf`
- `rv64i/Zfa/ZfaZfh-fminm.h-01.elf`
- `rv64i/Zfa/ZfaZfh-fround.h-00.elf`
- `rv64i/Zfa/ZfaZfh-froundnx.h-00.elf`
- `rv64i/Zfa/ZfaZfhD-fleq.h-00.elf`
- `rv64i/Zfa/ZfaZfhD-fltq.h-00.elf`
- `rv64i/Zfh/Zfh-fadd.h-00.elf`
- `rv64i/Zfh/Zfh-fcvt.h.l-00.elf`
- `rv64i/Zfh/Zfh-fcvt.h.lu-00.elf`
- `rv64i/Zfh/Zfh-fcvt.h.s-00.elf`
- `rv64i/Zfh/Zfh-fcvt.h.w-00.elf`
- `rv64i/Zfh/Zfh-fcvt.h.wu-00.elf`
- `rv64i/Zfh/Zfh-fcvt.l.h-00.elf`
- `rv64i/Zfh/Zfh-fcvt.lu.h-00.elf`
- `rv64i/Zfh/Zfh-fcvt.s.h-00.elf`
- `rv64i/Zfh/Zfh-fcvt.w.h-00.elf`
- `rv64i/Zfh/Zfh-fcvt.wu.h-00.elf`
- `rv64i/Zfh/Zfh-fdiv.h-00.elf`
- `rv64i/Zfh/Zfh-feq.h-00.elf`
- `rv64i/Zfh/Zfh-fle.h-00.elf`
- `rv64i/Zfh/Zfh-flt.h-00.elf`
- `rv64i/Zfh/Zfh-fmadd.h-00.elf`
- `rv64i/Zfh/Zfh-fmax.h-00.elf`
- `rv64i/Zfh/Zfh-fmin.h-00.elf`
- `rv64i/Zfh/Zfh-fmsub.h-00.elf`
- `rv64i/Zfh/Zfh-fmul.h-00.elf`
- `rv64i/Zfh/Zfh-fnmadd.h-00.elf`
- `rv64i/Zfh/Zfh-fnmsub.h-00.elf`
- `rv64i/Zfh/Zfh-fsqrt.h-00.elf`
- `rv64i/Zfh/Zfh-fsub.h-00.elf`
- `rv64i/Zfh/ZfhD-fadd.h-00.elf`
- `rv64i/Zfh/ZfhD-fcvt.d.h-00.elf`
- `rv64i/Zfh/ZfhD-fcvt.h.d-00.elf`
- `rv64i/Zfh/ZfhD-fdiv.h-00.elf`
- `rv64i/Zfh/ZfhD-fmax.h-00.elf`
- `rv64i/Zfh/ZfhD-fmin.h-00.elf`
- `rv64i/Zfh/ZfhD-fmul.h-00.elf`
- `rv64i/Zfh/ZfhD-fsgnj.h-00.elf`
- `rv64i/Zfh/ZfhD-fsgnjn.h-00.elf`
- `rv64i/Zfh/ZfhD-fsgnjx.h-00.elf`
- `rv64i/Zfh/ZfhD-fsub.h-00.elf`
- `rv64i/Zfhmin/Zfhmin-fcvt.h.s-00.elf`
- `rv64i/Zfhmin/Zfhmin-fcvt.s.h-00.elf`
- `rv64i/Zfhmin/ZfhminD-fcvt.d.h-00.elf`
- `rv64i/Zfhmin/ZfhminD-fcvt.h.d-00.elf`
- `rv64i/Zicclsm/Zicclsm-ld-00.elf`
- `rv64i/Zicclsm/Zicclsm-lh-00.elf`
- `rv64i/Zicclsm/Zicclsm-lhu-00.elf`
- `rv64i/Zicclsm/Zicclsm-lw-00.elf`
- `rv64i/Zicclsm/Zicclsm-lwu-00.elf`
- `rv64i/Zicclsm/ZicclsmF-flw-00.elf`
- `rv64i/Zicclsm/ZicclsmZca-c.ld-00.elf`
- `rv64i/Zicclsm/ZicclsmZca-c.ldsp-00.elf`
- `rv64i/Zicclsm/ZicclsmZca-c.lwsp-00.elf`

</details>
