# Nova Co-Sim Regression Report

- **Nova SHA:** `9fc550c97e647f676e811bd535976f7d029c5d47`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/51970675932
- **Job results:** build=`success`, shards=`failure`, block=`success`

## Dynamic Cosim Shards (4x parallel)

| Shard | Status | Total | Failures |
| :--- | :--- | ---: | ---: |
| 1 | FAIL | 25 | 1 |
| 2 | FAIL | 24 | 3 |
| 3 | FAIL | 24 | 5 |
| 4 | FAIL | 24 | 2 |
| 5 | FAIL | 24 | 2 |
| 6 | FAIL | 24 | 2 |
| 7 | FAIL | 24 | 2 |
| 8 | FAIL | 24 | 2 |
| 9 | FAIL | 24 | 3 |
| 10 | FAIL | 24 | 1 |
| 11 | FAIL | 24 | 1 |
| 12 | FAIL | 24 | 1 |
| 13 | FAIL | 24 | 2 |
| 14 | FAIL | 24 | 3 |
| 15 | FAIL | 24 | 3 |
| 16 | FAIL | 24 | 3 |
| 17 | FAIL | 24 | 3 |
| 18 | FAIL | 24 | 3 |
| 19 | FAIL | 24 | 3 |
| 20 | FAIL | 24 | 1 |

## Block-Level Tests (Consolidated)

- `block status=PASS fail=0 rc=0`

**Total ELF cases:** 481 | **Failed ELF cases:** 46

## Failed ELF Tests (46)

<details>
<summary>46 failed ELF tests (click to expand)</summary>

- `rv64mi-p-illegal`
- `rv64ua-v-lrsc`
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
