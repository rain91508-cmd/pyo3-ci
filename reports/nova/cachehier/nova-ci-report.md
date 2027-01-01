# Nova CI Regression Report

- **Nova SHA:** `4e55cc87de9970f5cdb91029c4938f035c3dafa5`
- **Testbench:** `cachehier`
- **BPU mode:** `l2-tage`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/53167780256
- **Selected suites:** riscv-tests=`True`, ACT4=`False` (filter=`all`, cosim=`True`), benchmarks=`False` (cosim=`True`), random=`False` (uncached), block=`False`
- **Job results:** build=`success`, riscv-tests=`failure`, act4=`skipped`, benchmarks=`skipped`, random=`skipped`, block=`skipped`

## riscv-tests Cosim Shards (4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 25 | 12 |
| 2 | FAIL | 24 | 13 |
| 3 | FAIL | 24 | 14 |
| 4 | FAIL | 24 | 12 |
| 5 | FAIL | 24 | 12 |
| 6 | FAIL | 24 | 10 |
| 7 | FAIL | 24 | 11 |
| 8 | FAIL | 24 | 7 |
| 9 | FAIL | 24 | 8 |
| 10 | FAIL | 24 | 8 |
| 11 | FAIL | 24 | 10 |
| 12 | FAIL | 24 | 9 |
| 13 | FAIL | 24 | 10 |
| 14 | FAIL | 24 | 12 |
| 15 | FAIL | 24 | 12 |
| 16 | FAIL | 24 | 12 |
| 17 | FAIL | 24 | 14 |
| 18 | FAIL | 24 | 13 |
| 19 | FAIL | 24 | 13 |
| 20 | FAIL | 24 | 11 |

**riscv-tests ELF cases:** 481 | **Failed:** 223

## Failed riscv-tests ELFs (223)

<details>
<summary>223 failed riscv-tests ELFs (click to expand)</summary>

- `rv64ua-p-lrsc`
- `rv64ua-v-amoadd_d`
- `rv64ua-v-amoadd_w`
- `rv64ua-v-amoand_d`
- `rv64ua-v-amoand_w`
- `rv64ua-v-amomax_d`
- `rv64ua-v-amomax_w`
- `rv64ua-v-amomaxu_d`
- `rv64ua-v-amomaxu_w`
- `rv64ua-v-amomin_d`
- `rv64ua-v-amomin_w`
- `rv64ua-v-amominu_d`
- `rv64ua-v-amominu_w`
- `rv64ua-v-amoor_d`
- `rv64ua-v-amoor_w`
- `rv64ua-v-amoswap_d`
- `rv64ua-v-amoswap_w`
- `rv64ua-v-amoxor_d`
- `rv64ua-v-amoxor_w`
- `rv64ua-v-lrsc`
- `rv64uc-v-rvc`
- `rv64ud-v-fadd`
- `rv64ud-v-fclass`
- `rv64ud-v-fcmp`
- `rv64ud-v-fcvt`
- `rv64ud-v-fcvt_w`
- `rv64ud-v-fdiv`
- `rv64ud-v-fmadd`
- `rv64ud-v-fmin`
- `rv64ud-v-ldst`
- `rv64ud-v-move`
- `rv64ud-v-recoding`
- `rv64ud-v-structural`
- `rv64uf-v-fadd`
- `rv64uf-v-fclass`
- `rv64uf-v-fcmp`
- `rv64uf-v-fcvt`
- `rv64uf-v-fcvt_w`
- `rv64uf-v-fdiv`
- `rv64uf-v-fmadd`
- `rv64uf-v-fmin`
- `rv64uf-v-ldst`
- `rv64uf-v-move`
- `rv64uf-v-recoding`
- `rv64ui-p-ma_data`
- `rv64ui-v-add`
- `rv64ui-v-addi`
- `rv64ui-v-addiw`
- `rv64ui-v-addw`
- `rv64ui-v-and`
- `rv64ui-v-andi`
- `rv64ui-v-auipc`
- `rv64ui-v-beq`
- `rv64ui-v-bge`
- `rv64ui-v-bgeu`
- `rv64ui-v-blt`
- `rv64ui-v-bltu`
- `rv64ui-v-bne`
- `rv64ui-v-fence`
- `rv64ui-v-fence_i`
- `rv64ui-v-jal`
- `rv64ui-v-jalr`
- `rv64ui-v-lb`
- `rv64ui-v-lbu`
- `rv64ui-v-ld`
- `rv64ui-v-ld_st`
- `rv64ui-v-lh`
- `rv64ui-v-lhu`
- `rv64ui-v-lui`
- `rv64ui-v-lw`
- `rv64ui-v-lwu`
- `rv64ui-v-ma_data`
- `rv64ui-v-or`
- `rv64ui-v-ori`
- `rv64ui-v-sb`
- `rv64ui-v-sd`
- `rv64ui-v-sh`
- `rv64ui-v-simple`
- `rv64ui-v-sll`
- `rv64ui-v-slli`
- `rv64ui-v-slliw`
- `rv64ui-v-sllw`
- `rv64ui-v-slt`
- `rv64ui-v-slti`
- `rv64ui-v-sltiu`
- `rv64ui-v-sltu`
- `rv64ui-v-sra`
- `rv64ui-v-srai`
- `rv64ui-v-sraiw`
- `rv64ui-v-sraw`
- `rv64ui-v-srl`
- `rv64ui-v-srli`
- `rv64ui-v-srliw`
- `rv64ui-v-srlw`
- `rv64ui-v-st_ld`
- `rv64ui-v-sub`
- `rv64ui-v-subw`
- `rv64ui-v-sw`
- `rv64ui-v-xor`
- `rv64ui-v-xori`
- `rv64um-v-div`
- `rv64um-v-divu`
- `rv64um-v-divuw`
- `rv64um-v-divw`
- `rv64um-v-mul`
- `rv64um-v-mulh`
- `rv64um-v-mulhsu`
- `rv64um-v-mulhu`
- `rv64um-v-mulw`
- `rv64um-v-rem`
- `rv64um-v-remu`
- `rv64um-v-remuw`
- `rv64um-v-remw`
- `rv64uzabha-v-amoadd_b`
- `rv64uzabha-v-amoadd_h`
- `rv64uzabha-v-amoand_b`
- `rv64uzabha-v-amoand_h`
- `rv64uzabha-v-amomax_b`
- `rv64uzabha-v-amomax_h`
- `rv64uzabha-v-amomaxu_b`
- `rv64uzabha-v-amomaxu_h`
- `rv64uzabha-v-amomin_b`
- `rv64uzabha-v-amomin_h`
- `rv64uzabha-v-amominu_b`
- `rv64uzabha-v-amominu_h`
- `rv64uzabha-v-amoor_b`
- `rv64uzabha-v-amoor_h`
- `rv64uzabha-v-amoswap_b`
- `rv64uzabha-v-amoswap_h`
- `rv64uzabha-v-amoxor_b`
- `rv64uzabha-v-amoxor_h`
- `rv64uzabha_zacas-v-amocas_b`
- `rv64uzabha_zacas-v-amocas_h`
- `rv64uzacas-v-amocas_d`
- `rv64uzacas-v-amocas_q`
- `rv64uzacas-v-amocas_w`
- `rv64uzba-v-add_uw`
- `rv64uzba-v-sh1add`
- `rv64uzba-v-sh1add_uw`
- `rv64uzba-v-sh2add`
- `rv64uzba-v-sh2add_uw`
- `rv64uzba-v-sh3add`
- `rv64uzba-v-sh3add_uw`
- `rv64uzba-v-slli_uw`
- `rv64uzbb-v-andn`
- `rv64uzbb-v-clz`
- `rv64uzbb-v-clzw`
- `rv64uzbb-v-cpop`
- `rv64uzbb-v-cpopw`
- `rv64uzbb-v-ctz`
- `rv64uzbb-v-ctzw`
- `rv64uzbb-v-max`
- `rv64uzbb-v-maxu`
- `rv64uzbb-v-min`
- `rv64uzbb-v-minu`
- `rv64uzbb-v-orc_b`
- `rv64uzbb-v-orn`
- `rv64uzbb-v-rev8`
- `rv64uzbb-v-rol`
- `rv64uzbb-v-rolw`
- `rv64uzbb-v-ror`
- `rv64uzbb-v-rori`
- `rv64uzbb-v-roriw`
- `rv64uzbb-v-rorw`
- `rv64uzbb-v-sext_b`
- `rv64uzbb-v-sext_h`
- `rv64uzbb-v-xnor`
- `rv64uzbb-v-zext_h`
- `rv64uzbc-v-clmul`
- `rv64uzbc-v-clmulh`
- `rv64uzbc-v-clmulr`
- `rv64uzbkb-v-brev8`
- `rv64uzbkb-v-pack`
- `rv64uzbkb-v-packh`
- `rv64uzbkb-v-packw`
- `rv64uzbkx-v-xperm4`
- `rv64uzbkx-v-xperm8`
- `rv64uzbs-v-bclr`
- `rv64uzbs-v-bclri`
- `rv64uzbs-v-bext`
- `rv64uzbs-v-bexti`
- `rv64uzbs-v-binv`
- `rv64uzbs-v-binvi`
- `rv64uzbs-v-bset`
- `rv64uzbs-v-bseti`
- `rv64uzcb-v-zcb`
- `rv64uzfa-v-fcmp`
- `rv64uzfa-v-fcvtmod`
- `rv64uzfa-v-fli`
- `rv64uzfa-v-fminm`
- `rv64uzfa-v-fround`
- `rv64uzfh-v-fadd`
- `rv64uzfh-v-fclass`
- `rv64uzfh-v-fcmp`
- `rv64uzfh-v-fcvt`
- `rv64uzfh-v-fcvt_w`
- `rv64uzfh-v-fdiv`
- `rv64uzfh-v-fmadd`
- `rv64uzfh-v-fmin`
- `rv64uzfh-v-ldst`
- `rv64uzfh-v-move`
- `rv64uzfh-v-recoding`
- `rv64uziccid-p-ziccid`
- `rv64uziccid-v-ziccid`
- `rv64uzicond-v-czero_eqz`
- `rv64uzicond-v-czero_nez`
- `rv64uzknd-v-aes64ds`
- `rv64uzknd-v-aes64dsm`
- `rv64uzknd-v-aes64im`
- `rv64uzknd-v-aes64ks1i`
- `rv64uzknd-v-aes64ks2`
- `rv64uzkne-v-aes64es`
- `rv64uzkne-v-aes64esm`
- `rv64uzkne-v-aes64ks1i`
- `rv64uzkne-v-aes64ks2`
- `rv64uzknh-v-sha256sig0`
- `rv64uzknh-v-sha256sig1`
- `rv64uzknh-v-sha256sum0`
- `rv64uzknh-v-sha256sum1`
- `rv64uzknh-v-sha512sig0`
- `rv64uzknh-v-sha512sig1`
- `rv64uzknh-v-sha512sum0`
- `rv64uzknh-v-sha512sum1`

</details>
