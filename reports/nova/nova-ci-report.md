# Nova Co-Sim Regression Report

- **Nova SHA:** `7943d413d4afad0c092515f0274ace5d8f9cc629`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/51971419970
- **Job results:** build=`success`, shards=`failure`, block=`success`

## Dynamic Cosim Shards (4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 25 | 3 |
| 2 | FAIL | 24 | 6 |
| 3 | FAIL | 24 | 9 |
| 4 | FAIL | 24 | 5 |
| 5 | FAIL | 24 | 5 |
| 6 | FAIL | 24 | 4 |
| 7 | FAIL | 24 | 4 |
| 8 | FAIL | 24 | 4 |
| 9 | FAIL | 24 | 3 |
| 10 | FAIL | 24 | 5 |
| 11 | FAIL | 24 | 4 |
| 12 | FAIL | 24 | 3 |
| 13 | FAIL | 24 | 5 |
| 14 | FAIL | 24 | 7 |
| 15 | FAIL | 24 | 5 |
| 16 | FAIL | 24 | 5 |
| 17 | FAIL | 24 | 6 |
| 18 | FAIL | 24 | 6 |
| 19 | FAIL | 24 | 6 |
| 20 | FAIL | 24 | 2 |

## Block-Level Tests (Consolidated)

- `block status=PASS fail=0 rc=0`

**Total ELF cases:** 481 | **Failed ELF cases:** 97

## Failed ELF Tests (97)

<details>
<summary>97 failed ELF tests (click to expand)</summary>

- `rv64mi-p-illegal`
- `rv64mi-p-ma_addr`
- `rv64ua-v-lrsc`
- `rv64ud-p-fcvt`
- `rv64ud-p-ldst`
- `rv64ud-p-move`
- `rv64ud-p-recoding`
- `rv64ud-v-fcvt`
- `rv64ud-v-fcvt_w`
- `rv64ud-v-ldst`
- `rv64ud-v-move`
- `rv64ud-v-recoding`
- `rv64uf-p-fadd`
- `rv64uf-p-fcmp`
- `rv64uf-p-fcvt_w`
- `rv64uf-p-fdiv`
- `rv64uf-p-fmadd`
- `rv64uf-p-fmin`
- `rv64uf-p-ldst`
- `rv64uf-p-recoding`
- `rv64uf-v-fadd`
- `rv64uf-v-fcmp`
- `rv64uf-v-fcvt_w`
- `rv64uf-v-fdiv`
- `rv64uf-v-fmadd`
- `rv64uf-v-fmin`
- `rv64uf-v-ldst`
- `rv64uf-v-recoding`
- `rv64ui-p-ma_data`
- `rv64ui-v-ld_st`
- `rv64ui-v-ma_data`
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
- `rv64uzbs-v-bset`
- `rv64uzfa-p-fcmp`
- `rv64uzfa-p-fminm`
- `rv64uzfa-p-fround`
- `rv64uzfa-v-fcmp`
- `rv64uzfa-v-fminm`
- `rv64uzfa-v-fround`
- `rv64uzfh-p-fadd`
- `rv64uzfh-p-fcmp`
- `rv64uzfh-p-fcvt`
- `rv64uzfh-p-fcvt_w`
- `rv64uzfh-p-fdiv`
- `rv64uzfh-p-fmadd`
- `rv64uzfh-p-fmin`
- `rv64uzfh-p-ldst`
- `rv64uzfh-p-recoding`
- `rv64uzfh-v-fadd`
- `rv64uzfh-v-fcmp`
- `rv64uzfh-v-fcvt`
- `rv64uzfh-v-fcvt_w`
- `rv64uzfh-v-fdiv`
- `rv64uzfh-v-fmadd`
- `rv64uzfh-v-fmin`
- `rv64uzfh-v-ldst`
- `rv64uzfh-v-recoding`
- `rv64uziccid-v-ziccid`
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

## Failed Block Tests (0)

None.
