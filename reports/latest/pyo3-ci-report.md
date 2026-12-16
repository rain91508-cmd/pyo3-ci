# pyo3 CI report

|  |  |
|---|---|
| **Result** | **FAIL** -- 370 of 370 tests not passing |
| Run | [rain91508-cmd/pyo3-ci#49727214636](https://github.com/rain91508-cmd/pyo3-ci/actions/runs/49727214636) |
| Commit | `4b8ddd0cb9` (pycpu) |
| Triggered by | rain91508-cmd |
| Base seed | 1797399516, 1797399521, 1797399547, 1797399548, 1797399550, 1797399554, 1797399558, 1797399560, 1797399561, 1797399562, 1797399564, 1797399579, 1797399584, 1797399588, 1797399590, 1797399603, 1797399645, 1797399655 |
| Testbench | default |
| Generated | 2026-12-16 05:41 UTC |

## Suites

| Suite | Shard | TB | PASS | FAIL | TIMEOUT | ERROR | MISSING | XFAIL-NOTRUN | Total | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| cosim-p | none | default | 0 | 0 | 0+0 | 198 | 0 | 0 | 198 | FAIL |
| cosim-v | 1/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 10/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 11/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 12/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 13/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 14/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 15/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 16/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 17/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 18/18 | default | 0 | 0 | 0+0 | 9 | 0 | 0 | 9 | FAIL |
| cosim-v | 2/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 3/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 4/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 5/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 6/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 7/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 8/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| cosim-v | 9/18 | default | 0 | 0 | 0+0 | 10 | 0 | 0 | 10 | FAIL |
| **all** |  |  | 0 | 0 | 0+0 | 370 | 0 | 0 | 370 | FAIL |

## Failures

| Test | Suite | TB | Status | exit | cycles | wall | perm | detail |
|---|---|---|---|---|---|---|---|---|
| `rv64mi-p-breakpoint` | cosim-p | default | ERROR | - | - | 3s | 480361053 | ERROR order=b9edc078eefc |
| `rv64mi-p-csr` | cosim-p | default | ERROR | - | - | 3s | 158765480 | ERROR order=b5b1f5ea5463 |
| `rv64mi-p-illegal` | cosim-p | default | ERROR | - | - | 3s | 177215462 | ERROR order=1b019dc5ba95 |
| `rv64mi-p-instret_overflow` | cosim-p | default | ERROR | - | - | 3s | 958675560 | ERROR order=c3898bd0f9c4 |
| `rv64mi-p-ld-misaligned` | cosim-p | default | ERROR | - | - | 2s | 44974606 | ERROR order=c2b9b38e6e47 |
| `rv64mi-p-lh-misaligned` | cosim-p | default | ERROR | - | - | 2s | 221923452 | ERROR order=959d9716c6ec |
| `rv64mi-p-lw-misaligned` | cosim-p | default | ERROR | - | - | 2s | 774159233 | ERROR order=36abd23da27f |
| `rv64mi-p-ma_addr` | cosim-p | default | ERROR | - | - | 2s | 815024124 | ERROR order=b90769e45df8 |
| `rv64mi-p-ma_fetch` | cosim-p | default | ERROR | - | - | 2s | 167545380 | ERROR order=4b9025900caf |
| `rv64mi-p-mcsr` | cosim-p | default | ERROR | - | - | 2s | 398651773 | ERROR order=ccfa6e35a3d9 |
| `rv64mi-p-pmpaddr` | cosim-p | default | ERROR | - | - | 2s | 426400839 | ERROR order=f1eb124c9308 |
| `rv64mi-p-sbreak` | cosim-p | default | ERROR | - | - | 2s | 783152770 | ERROR order=13db49584948 |
| `rv64mi-p-scall` | cosim-p | default | ERROR | - | - | 1s | 17445700 | ERROR order=edf2d18463d3 |
| `rv64mi-p-sd-misaligned` | cosim-p | default | ERROR | - | - | 1s | 750796233 | ERROR order=0843f25ea2c4 |
| `rv64mi-p-sh-misaligned` | cosim-p | default | ERROR | - | - | 1s | 222516884 | ERROR order=8b99c835bc1b |
| `rv64mi-p-sw-misaligned` | cosim-p | default | ERROR | - | - | 1s | 68272022 | ERROR order=b3e3401bef8b |
| `rv64mi-p-zicntr` | cosim-p | default | ERROR | - | - | 2s | 140374410 | ERROR order=29d1a4de1dce |
| `rv64mzicbo-p-zero` | cosim-p | default | ERROR | - | - | 2s | 246990426 | ERROR order=d7bb8ab15f46 |
| `rv64si-p-csr` | cosim-p | default | ERROR | - | - | 2s | 136868037 | ERROR order=3e4a3093ac11 |
| `rv64si-p-dirty` | cosim-p | default | ERROR | - | - | 2s | 37644745 | ERROR order=c95a433a8355 |
| `rv64si-p-icache-alias` | cosim-p | default | ERROR | - | - | 2s | 341616145 | ERROR order=6d724d9f5e33 |
| `rv64si-p-ma_fetch` | cosim-p | default | ERROR | - | - | 2s | 169458850 | ERROR order=3f708c04ec7d |
| `rv64si-p-sbreak` | cosim-p | default | ERROR | - | - | 2s | 576966199 | ERROR order=12448f9f2f02 |
| `rv64si-p-scall` | cosim-p | default | ERROR | - | - | 2s | 587418672 | ERROR order=67d2914cb428 |
| `rv64si-p-wfi` | cosim-p | default | ERROR | - | - | 1s | 125777318 | ERROR order=d8ce4bb9e961 |
| `rv64ssvnapot-p-napot` | cosim-p | default | ERROR | - | - | 2s | 821158387 | ERROR order=ef4fbb92d225 |
| `rv64ua-p-amoadd_d` | cosim-p | default | ERROR | - | - | 2s | 27484545 | ERROR order=da94a83eda8d |
| `rv64ua-p-amoadd_w` | cosim-p | default | ERROR | - | - | 2s | 664982202 | ERROR order=52fb2d89ad8f |
| `rv64ua-p-amoand_d` | cosim-p | default | ERROR | - | - | 2s | 522472328 | ERROR order=ea8d1e825668 |
| `rv64ua-p-amoand_w` | cosim-p | default | ERROR | - | - | 1s | 959762639 | ERROR order=714bde889a25 |
| `rv64ua-p-amomax_d` | cosim-p | default | ERROR | - | - | 2s | 811567605 | ERROR order=b7d410f83360 |
| `rv64ua-p-amomax_w` | cosim-p | default | ERROR | - | - | 2s | 310082606 | ERROR order=a3db1a9d2354 |
| `rv64ua-p-amomaxu_d` | cosim-p | default | ERROR | - | - | 2s | 256890344 | ERROR order=d813e09746ec |
| `rv64ua-p-amomaxu_w` | cosim-p | default | ERROR | - | - | 2s | 822825121 | ERROR order=a228e21e3df2 |
| `rv64ua-p-amomin_d` | cosim-p | default | ERROR | - | - | 1s | 651363813 | ERROR order=1248ff256a79 |
| `rv64ua-p-amomin_w` | cosim-p | default | ERROR | - | - | 1s | 141380261 | ERROR order=805a06cf2097 |
| `rv64ua-p-amominu_d` | cosim-p | default | ERROR | - | - | 2s | 587106586 | ERROR order=fa26bfb9bd30 |
| `rv64ua-p-amominu_w` | cosim-p | default | ERROR | - | - | 2s | 937058664 | ERROR order=1c4b69b5f760 |
| `rv64ua-p-amoor_d` | cosim-p | default | ERROR | - | - | 2s | 150565594 | ERROR order=058dbedd2964 |
| `rv64ua-p-amoor_w` | cosim-p | default | ERROR | - | - | 1s | 642449825 | ERROR order=b31bba91ec3d |
| `rv64ua-p-amoswap_d` | cosim-p | default | ERROR | - | - | 1s | 74076815 | ERROR order=de1f2383bfc4 |
| `rv64ua-p-amoswap_w` | cosim-p | default | ERROR | - | - | 2s | 423174621 | ERROR order=fc8c1654a2e1 |
| `rv64ua-p-amoxor_d` | cosim-p | default | ERROR | - | - | 2s | 636930379 | ERROR order=c63b9c96d883 |
| `rv64ua-p-amoxor_w` | cosim-p | default | ERROR | - | - | 2s | 121734411 | ERROR order=6ef9827065c1 |
| `rv64ua-p-lrsc` | cosim-p | default | ERROR | - | - | 1s | 557186624 | ERROR order=88cf380b9ab1 |
| `rv64uc-p-rvc` | cosim-p | default | ERROR | - | - | 1s | 322182826 | ERROR order=2079e6199ee2 |
| `rv64ud-p-fadd` | cosim-p | default | ERROR | - | - | 1s | 155207582 | ERROR order=bcb5e6d432f6 |
| `rv64ud-p-fclass` | cosim-p | default | ERROR | - | - | 2s | 897839169 | ERROR order=08ea2970f493 |
| `rv64ud-p-fcmp` | cosim-p | default | ERROR | - | - | 2s | 587778785 | ERROR order=4c80a5605a9c |
| `rv64ud-p-fcvt` | cosim-p | default | ERROR | - | - | 2s | 849739008 | ERROR order=52a337eb1115 |
| `rv64ud-p-fcvt_w` | cosim-p | default | ERROR | - | - | 2s | 164482214 | ERROR order=bb32d671e2b1 |
| `rv64ud-p-fdiv` | cosim-p | default | ERROR | - | - | 2s | 561770155 | ERROR order=f38e8ff8b411 |
| `rv64ud-p-fmadd` | cosim-p | default | ERROR | - | - | 2s | 757695055 | ERROR order=49eba5bde459 |
| `rv64ud-p-fmin` | cosim-p | default | ERROR | - | - | 2s | 525052861 | ERROR order=342c852cdae1 |
| `rv64ud-p-ldst` | cosim-p | default | ERROR | - | - | 2s | 209698120 | ERROR order=08e745e43d55 |
| `rv64ud-p-move` | cosim-p | default | ERROR | - | - | 1s | 880573884 | ERROR order=1141e18330c6 |
| `rv64ud-p-recoding` | cosim-p | default | ERROR | - | - | 1s | 429161735 | ERROR order=ea9a4e34d443 |
| `rv64ud-p-structural` | cosim-p | default | ERROR | - | - | 2s | 205126501 | ERROR order=984553855081 |
| `rv64uf-p-fadd` | cosim-p | default | ERROR | - | - | 2s | 614127680 | ERROR order=4d59b571e9b9 |
| `rv64uf-p-fclass` | cosim-p | default | ERROR | - | - | 2s | 128362673 | ERROR order=99112a5ec7d6 |
| `rv64uf-p-fcmp` | cosim-p | default | ERROR | - | - | 1s | 112080901 | ERROR order=3546567ef1c4 |
| `rv64uf-p-fcvt` | cosim-p | default | ERROR | - | - | 1s | 521496038 | ERROR order=2864a210f3b3 |
| `rv64uf-p-fcvt_w` | cosim-p | default | ERROR | - | - | 2s | 857095252 | ERROR order=d6a65a4bad43 |
| `rv64uf-p-fdiv` | cosim-p | default | ERROR | - | - | 2s | 12298036 | ERROR order=e957f307c61a |
| `rv64uf-p-fmadd` | cosim-p | default | ERROR | - | - | 2s | 839501704 | ERROR order=7a6ba8fa200f |
| `rv64uf-p-fmin` | cosim-p | default | ERROR | - | - | 1s | 213620513 | ERROR order=95ff59371989 |
| `rv64uf-p-ldst` | cosim-p | default | ERROR | - | - | 1s | 464166031 | ERROR order=d37779d51272 |
| `rv64uf-p-move` | cosim-p | default | ERROR | - | - | 2s | 126657834 | ERROR order=54f0bdf44e24 |
| `rv64uf-p-recoding` | cosim-p | default | ERROR | - | - | 2s | 293667493 | ERROR order=3e0a5a05aa70 |
| `rv64ui-p-add` | cosim-p | default | ERROR | - | - | 2s | 317800514 | ERROR order=d535ccaeb641 |
| `rv64ui-p-addi` | cosim-p | default | ERROR | - | - | 2s | 4398865 | ERROR order=846c2be7eb85 |
| `rv64ui-p-addiw` | cosim-p | default | ERROR | - | - | 2s | 2028939 | ERROR order=aa554b9c8bb8 |
| `rv64ui-p-addw` | cosim-p | default | ERROR | - | - | 2s | 3397696 | ERROR order=5fed242998c5 |
| `rv64ui-p-and` | cosim-p | default | ERROR | - | - | 2s | 130379088 | ERROR order=c0b7771ca3e2 |
| `rv64ui-p-andi` | cosim-p | default | ERROR | - | - | 2s | 975709036 | ERROR order=58cc43441fec |
| `rv64ui-p-auipc` | cosim-p | default | ERROR | - | - | 1s | 597824613 | ERROR order=2b70573e0c8e |
| `rv64ui-p-beq` | cosim-p | default | ERROR | - | - | 1s | 684650190 | ERROR order=7af9dbb16dae |
| `rv64ui-p-bge` | cosim-p | default | ERROR | - | - | 2s | 976049769 | ERROR order=f2031a287121 |
| `rv64ui-p-bgeu` | cosim-p | default | ERROR | - | - | 2s | 436072625 | ERROR order=7e2ea07da934 |
| `rv64ui-p-blt` | cosim-p | default | ERROR | - | - | 2s | 968438646 | ERROR order=7223994a863c |
| `rv64ui-p-bltu` | cosim-p | default | ERROR | - | - | 2s | 544808468 | ERROR order=d56bdde0a38b |
| `rv64ui-p-bne` | cosim-p | default | ERROR | - | - | 1s | 756059596 | ERROR order=a39a5a16d5ad |
| `rv64ui-p-fence_i` | cosim-p | default | ERROR | - | - | 1s | 168340454 | ERROR order=d1741ff92129 |
| `rv64ui-p-jal` | cosim-p | default | ERROR | - | - | 2s | 533738213 | ERROR order=94a4357a7d90 |
| `rv64ui-p-jalr` | cosim-p | default | ERROR | - | - | 2s | 747874712 | ERROR order=91970be6c0f5 |
| `rv64ui-p-lb` | cosim-p | default | ERROR | - | - | 2s | 567791330 | ERROR order=64a52545edc8 |
| `rv64ui-p-lbu` | cosim-p | default | ERROR | - | - | 2s | 226443179 | ERROR order=895340a6536f |
| `rv64ui-p-ld` | cosim-p | default | ERROR | - | - | 1s | 215819827 | ERROR order=1ebeca46cb05 |
| `rv64ui-p-ld_st` | cosim-p | default | ERROR | - | - | 2s | 218092217 | ERROR order=7016c64ac8d7 |
| `rv64ui-p-lh` | cosim-p | default | ERROR | - | - | 2s | 142680623 | ERROR order=ba4ebe97e286 |
| `rv64ui-p-lhu` | cosim-p | default | ERROR | - | - | 2s | 412291713 | ERROR order=305a7705edc0 |
| `rv64ui-p-lui` | cosim-p | default | ERROR | - | - | 1s | 520810403 | ERROR order=6fa8a26d801a |
| `rv64ui-p-lw` | cosim-p | default | ERROR | - | - | 1s | 637416442 | ERROR order=5ce26656d1d2 |
| `rv64ui-p-lwu` | cosim-p | default | ERROR | - | - | 2s | 105901270 | ERROR order=7a97da76f88a |
| `rv64ui-p-ma_data` | cosim-p | default | ERROR | - | - | 2s | 956463066 | ERROR order=2cfc49dbc2d4 |
| `rv64ui-p-or` | cosim-p | default | ERROR | - | - | 2s | 805287276 | ERROR order=9216a5667a0d |
| `rv64ui-p-ori` | cosim-p | default | ERROR | - | - | 2s | 940190643 | ERROR order=2fd232b24953 |
| `rv64ui-p-sb` | cosim-p | default | ERROR | - | - | 1s | 739981487 | ERROR order=537c51dd9242 |
| `rv64ui-p-sd` | cosim-p | default | ERROR | - | - | 1s | 513359096 | ERROR order=3315a369fb3e |
| `rv64ui-p-sh` | cosim-p | default | ERROR | - | - | 2s | 382074210 | ERROR order=6f60c4830ebc |
| `rv64ui-p-simple` | cosim-p | default | ERROR | - | - | 2s | 337927476 | ERROR order=d715c59eb977 |
| `rv64ui-p-sll` | cosim-p | default | ERROR | - | - | 2s | 34547769 | ERROR order=036cd2a74fce |
| `rv64ui-p-slli` | cosim-p | default | ERROR | - | - | 2s | 568723957 | ERROR order=5d12e1dea0b0 |
| `rv64ui-p-slliw` | cosim-p | default | ERROR | - | - | 2s | 332102615 | ERROR order=06264c670140 |
| `rv64ui-p-sllw` | cosim-p | default | ERROR | - | - | 1s | 729849671 | ERROR order=d91bb1c45fd5 |
| `rv64ui-p-slt` | cosim-p | default | ERROR | - | - | 2s | 616553578 | ERROR order=82a11afa472b |
| `rv64ui-p-slti` | cosim-p | default | ERROR | - | - | 2s | 312126909 | ERROR order=3bc4e150b36c |
| `rv64ui-p-sltiu` | cosim-p | default | ERROR | - | - | 1s | 487405387 | ERROR order=28f382e3f75f |
| `rv64ui-p-sltu` | cosim-p | default | ERROR | - | - | 2s | 292749724 | ERROR order=2677e8263bf1 |
| `rv64ui-p-sra` | cosim-p | default | ERROR | - | - | 2s | 191188140 | ERROR order=037a53db744b |
| `rv64ui-p-srai` | cosim-p | default | ERROR | - | - | 2s | 458653510 | ERROR order=0ff161eb6f5f |
| `rv64ui-p-sraiw` | cosim-p | default | ERROR | - | - | 2s | 724337330 | ERROR order=4f38334ce651 |
| `rv64ui-p-sraw` | cosim-p | default | ERROR | - | - | 2s | 549085746 | ERROR order=d3c33912a813 |
| `rv64ui-p-srl` | cosim-p | default | ERROR | - | - | 1s | 377155475 | ERROR order=2127141bf7e0 |
| `rv64ui-p-srli` | cosim-p | default | ERROR | - | - | 1s | 328172775 | ERROR order=a63b8be5a9e5 |
| `rv64ui-p-srliw` | cosim-p | default | ERROR | - | - | 2s | 222897500 | ERROR order=117ae1d2dd8d |
| `rv64ui-p-srlw` | cosim-p | default | ERROR | - | - | 2s | 677457041 | ERROR order=34c8f12db42f |
| `rv64ui-p-st_ld` | cosim-p | default | ERROR | - | - | 2s | 347425787 | ERROR order=035aa8cac5be |
| `rv64ui-p-sub` | cosim-p | default | ERROR | - | - | 2s | 950017657 | ERROR order=12eb0ec2aa83 |
| `rv64ui-p-subw` | cosim-p | default | ERROR | - | - | 2s | 903175504 | ERROR order=de4ae4bcb346 |
| `rv64ui-p-sw` | cosim-p | default | ERROR | - | - | 1s | 2031928 | ERROR order=900ab0286460 |
| `rv64ui-p-xor` | cosim-p | default | ERROR | - | - | 2s | 712558140 | ERROR order=03b39ab03aed |
| `rv64ui-p-xori` | cosim-p | default | ERROR | - | - | 2s | 814485143 | ERROR order=e1611517bbf4 |
| `rv64um-p-div` | cosim-p | default | ERROR | - | - | 1s | 163376806 | ERROR order=943bc06af7c8 |
| `rv64um-p-divu` | cosim-p | default | ERROR | - | - | 2s | 261759927 | ERROR order=aef59d305879 |
| `rv64um-p-divuw` | cosim-p | default | ERROR | - | - | 2s | 89644887 | ERROR order=d305a97c638c |
| `rv64um-p-divw` | cosim-p | default | ERROR | - | - | 2s | 949102004 | ERROR order=7574b1146b1f |
| `rv64um-p-mul` | cosim-p | default | ERROR | - | - | 2s | 75381055 | ERROR order=c0253d4938c0 |
| `rv64um-p-mulh` | cosim-p | default | ERROR | - | - | 2s | 606190099 | ERROR order=76953ac21c2f |
| `rv64um-p-mulhsu` | cosim-p | default | ERROR | - | - | 1s | 269620129 | ERROR order=b47092b32a70 |
| `rv64um-p-mulhu` | cosim-p | default | ERROR | - | - | 1s | 532079585 | ERROR order=8c1d5daf930b |
| `rv64um-p-mulw` | cosim-p | default | ERROR | - | - | 2s | 169708570 | ERROR order=195698784098 |
| `rv64um-p-rem` | cosim-p | default | ERROR | - | - | 1s | 650256265 | ERROR order=e4df93454c0b |
| `rv64um-p-remu` | cosim-p | default | ERROR | - | - | 2s | 861984512 | ERROR order=db4d31559adf |
| `rv64um-p-remuw` | cosim-p | default | ERROR | - | - | 2s | 531797376 | ERROR order=7d8fa4ae2606 |
| `rv64um-p-remw` | cosim-p | default | ERROR | - | - | 1s | 180679947 | ERROR order=75612698dde2 |
| `rv64uzba-p-add_uw` | cosim-p | default | ERROR | - | - | 1s | 958524055 | ERROR order=1157c3f994d2 |
| `rv64uzba-p-sh1add` | cosim-p | default | ERROR | - | - | 2s | 982245830 | ERROR order=cdd97cf896d5 |
| `rv64uzba-p-sh1add_uw` | cosim-p | default | ERROR | - | - | 2s | 825540979 | ERROR order=c9c4ce924fbd |
| `rv64uzba-p-sh2add` | cosim-p | default | ERROR | - | - | 2s | 556945683 | ERROR order=89d3a36e5cf6 |
| `rv64uzba-p-sh2add_uw` | cosim-p | default | ERROR | - | - | 2s | 578575006 | ERROR order=f8e27bc77a38 |
| `rv64uzba-p-sh3add` | cosim-p | default | ERROR | - | - | 1s | 366098583 | ERROR order=3b9b92fd8848 |
| `rv64uzba-p-sh3add_uw` | cosim-p | default | ERROR | - | - | 1s | 255845329 | ERROR order=f7cd24ef1122 |
| `rv64uzba-p-slli_uw` | cosim-p | default | ERROR | - | - | 2s | 914737507 | ERROR order=78a1e1e3d11e |
| `rv64uzbb-p-andn` | cosim-p | default | ERROR | - | - | 2s | 321878435 | ERROR order=79c0eb6aae00 |
| `rv64uzbb-p-clz` | cosim-p | default | ERROR | - | - | 2s | 531504105 | ERROR order=1b4861974540 |
| `rv64uzbb-p-clzw` | cosim-p | default | ERROR | - | - | 2s | 78323879 | ERROR order=d369fc974b53 |
| `rv64uzbb-p-cpop` | cosim-p | default | ERROR | - | - | 2s | 777441644 | ERROR order=642090d93ea3 |
| `rv64uzbb-p-cpopw` | cosim-p | default | ERROR | - | - | 1s | 300682419 | ERROR order=4b5b3064f072 |
| `rv64uzbb-p-ctz` | cosim-p | default | ERROR | - | - | 2s | 217219105 | ERROR order=6e0e26d93bda |
| `rv64uzbb-p-ctzw` | cosim-p | default | ERROR | - | - | 2s | 971781895 | ERROR order=f740f0732c4c |
| `rv64uzbb-p-max` | cosim-p | default | ERROR | - | - | 1s | 107726845 | ERROR order=27c91ea64354 |
| `rv64uzbb-p-maxu` | cosim-p | default | ERROR | - | - | 2s | 926166152 | ERROR order=3f380e1cff94 |
| `rv64uzbb-p-min` | cosim-p | default | ERROR | - | - | 1s | 987605621 | ERROR order=3179697097c0 |
| `rv64uzbb-p-minu` | cosim-p | default | ERROR | - | - | 2s | 307973479 | ERROR order=9e2792c603c2 |
| `rv64uzbb-p-orc_b` | cosim-p | default | ERROR | - | - | 2s | 479825869 | ERROR order=dcf1a2a7e981 |
| `rv64uzbb-p-orn` | cosim-p | default | ERROR | - | - | 2s | 488034187 | ERROR order=cecf3c4b3c25 |
| `rv64uzbb-p-rev8` | cosim-p | default | ERROR | - | - | 1s | 640421426 | ERROR order=32de77d6944a |
| `rv64uzbb-p-rol` | cosim-p | default | ERROR | - | - | 1s | 129368008 | ERROR order=3f495e0c407e |
| `rv64uzbb-p-rolw` | cosim-p | default | ERROR | - | - | 2s | 69899825 | ERROR order=2d421c160724 |
| `rv64uzbb-p-ror` | cosim-p | default | ERROR | - | - | 1s | 874230194 | ERROR order=d73037b2e87f |
| `rv64uzbb-p-rori` | cosim-p | default | ERROR | - | - | 2s | 541256837 | ERROR order=5b9ab4e6c398 |
| `rv64uzbb-p-roriw` | cosim-p | default | ERROR | - | - | 2s | 699107128 | ERROR order=98f66f62e1b7 |
| `rv64uzbb-p-rorw` | cosim-p | default | ERROR | - | - | 2s | 462345447 | ERROR order=b280c431ab99 |
| `rv64uzbb-p-sext_b` | cosim-p | default | ERROR | - | - | 1s | 828780321 | ERROR order=16bd9c0feb54 |
| `rv64uzbb-p-sext_h` | cosim-p | default | ERROR | - | - | 2s | 452002300 | ERROR order=6571066d4eec |
| `rv64uzbb-p-xnor` | cosim-p | default | ERROR | - | - | 2s | 388972756 | ERROR order=faa2cb93979e |
| `rv64uzbb-p-zext_h` | cosim-p | default | ERROR | - | - | 1s | 521860491 | ERROR order=8f7ce133306b |
| `rv64uzbc-p-clmul` | cosim-p | default | ERROR | - | - | 2s | 106674150 | ERROR order=7bee7e0c5e76 |
| `rv64uzbc-p-clmulh` | cosim-p | default | ERROR | - | - | 1s | 421650101 | ERROR order=aa95c2af5331 |
| `rv64uzbc-p-clmulr` | cosim-p | default | ERROR | - | - | 2s | 869081327 | ERROR order=3fc7f3844d93 |
| `rv64uzbkb-p-brev8` | cosim-p | default | ERROR | - | - | 2s | 475896157 | ERROR order=22e408bdab8b |
| `rv64uzbkb-p-pack` | cosim-p | default | ERROR | - | - | 2s | 82766777 | ERROR order=f6dc367226e3 |
| `rv64uzbkb-p-packh` | cosim-p | default | ERROR | - | - | 2s | 945545839 | ERROR order=2056422d5435 |
| `rv64uzbkb-p-packw` | cosim-p | default | ERROR | - | - | 1s | 834543173 | ERROR order=f43a9b718deb |
| `rv64uzbkx-p-xperm4` | cosim-p | default | ERROR | - | - | 2s | 318248867 | ERROR order=d2557f039b13 |
| `rv64uzbkx-p-xperm8` | cosim-p | default | ERROR | - | - | 1s | 23528133 | ERROR order=6b1cc60d8321 |
| `rv64uzbs-p-bclr` | cosim-p | default | ERROR | - | - | 2s | 874268533 | ERROR order=2f2464d09c10 |
| `rv64uzbs-p-bclri` | cosim-p | default | ERROR | - | - | 2s | 29258106 | ERROR order=8ffdeebdb4ae |
| `rv64uzbs-p-bext` | cosim-p | default | ERROR | - | - | 2s | 208397919 | ERROR order=c19a9d531d64 |
| `rv64uzbs-p-bexti` | cosim-p | default | ERROR | - | - | 1s | 19692956 | ERROR order=67bced1dcc2a |
| `rv64uzbs-p-binv` | cosim-p | default | ERROR | - | - | 2s | 817893249 | ERROR order=42c35e33b50c |
| `rv64uzbs-p-binvi` | cosim-p | default | ERROR | - | - | 2s | 293384911 | ERROR order=c99a09d57923 |
| `rv64uzbs-p-bset` | cosim-p | default | ERROR | - | - | 1s | 778673339 | ERROR order=2b9fef172fd4 |
| `rv64uzbs-p-bseti` | cosim-p | default | ERROR | - | - | 2s | 681625620 | ERROR order=2e6c49dfaf9a |
| `rv64uzfh-p-fadd` | cosim-p | default | ERROR | - | - | 1s | 534455070 | ERROR order=cb7a4a47514a |
| `rv64uzfh-p-fclass` | cosim-p | default | ERROR | - | - | 2s | 165633911 | ERROR order=5fa20eeb29df |
| `rv64uzfh-p-fcmp` | cosim-p | default | ERROR | - | - | 2s | 29977954 | ERROR order=73056e95ba95 |
| `rv64uzfh-p-fcvt` | cosim-p | default | ERROR | - | - | 2s | 620796312 | ERROR order=acb5cccb509d |
| `rv64uzfh-p-fcvt_w` | cosim-p | default | ERROR | - | - | 2s | 896753490 | ERROR order=e19a9360d6a5 |
| `rv64uzfh-p-fdiv` | cosim-p | default | ERROR | - | - | 2s | 127826451 | ERROR order=4e021fb40eae |
| `rv64uzfh-p-fmadd` | cosim-p | default | ERROR | - | - | 2s | 853261506 | ERROR order=370bb3a6b97a |
| `rv64uzfh-p-fmin` | cosim-p | default | ERROR | - | - | 2s | 946268253 | ERROR order=daf576812ce2 |
| `rv64uzfh-p-ldst` | cosim-p | default | ERROR | - | - | 2s | 704074463 | ERROR order=7cad798ca5c5 |
| `rv64uzfh-p-move` | cosim-p | default | ERROR | - | - | 1s | 33460269 | ERROR order=99ccb172fa71 |
| `rv64uzfh-p-recoding` | cosim-p | default | ERROR | - | - | 1s | 421134978 | ERROR order=b46929c41d92 |
| `rv64uzicond-p-czero_eqz` | cosim-p | default | ERROR | - | - | 1s | 221259608 | ERROR order=3d17c88e310f |
| `rv64uzicond-p-czero_nez` | cosim-p | default | ERROR | - | - | 1s | 125463406 | ERROR order=c7ca0bfd2222 |
| `rv64ua-v-amoadd_d` | cosim-v | default | ERROR | - | - | 3s | 371399977 | ERROR order=1a0cc0ed2233 |
| `rv64ua-v-amoadd_w` | cosim-v | default | ERROR | - | - | 4s | 46654876 | ERROR order=b3bbc2079e89 |
| `rv64ua-v-amoand_d` | cosim-v | default | ERROR | - | - | 3s | 289837980 | ERROR order=5822daa8376e |
| `rv64ua-v-amoand_w` | cosim-v | default | ERROR | - | - | 3s | 735274034 | ERROR order=f11f00d3b3d4 |
| `rv64ua-v-amomax_d` | cosim-v | default | ERROR | - | - | 3s | 19266828 | ERROR order=ab05cbdb0571 |
| `rv64ua-v-amomax_w` | cosim-v | default | ERROR | - | - | 3s | 502538926 | ERROR order=d96b51e208d9 |
| `rv64ua-v-amomaxu_d` | cosim-v | default | ERROR | - | - | 4s | 559773126 | ERROR order=33d7ff9cc322 |
| `rv64ua-v-amomaxu_w` | cosim-v | default | ERROR | - | - | 4s | 134294270 | ERROR order=587a57815e2b |
| `rv64ua-v-amomin_d` | cosim-v | default | ERROR | - | - | 3s | 190969276 | ERROR order=0106f076e1c8 |
| `rv64ua-v-amomin_w` | cosim-v | default | ERROR | - | - | 3s | 678742860 | ERROR order=d65bc0c7c2f0 |
| `rv64ua-v-amominu_d` | cosim-v | default | ERROR | - | - | 2s | 855800933 | ERROR order=33736b318d5b |
| `rv64ua-v-amominu_w` | cosim-v | default | ERROR | - | - | 4s | 236756571 | ERROR order=83b43440928b |
| `rv64ua-v-amoor_d` | cosim-v | default | ERROR | - | - | 3s | 123149677 | ERROR order=061133f3c492 |
| `rv64ua-v-amoor_w` | cosim-v | default | ERROR | - | - | 4s | 644630435 | ERROR order=20de5b0ad2e4 |
| `rv64ua-v-amoswap_d` | cosim-v | default | ERROR | - | - | 4s | 902065503 | ERROR order=8786edfa713b |
| `rv64ua-v-amoswap_w` | cosim-v | default | ERROR | - | - | 3s | 164836522 | ERROR order=6529a78196ff |
| `rv64ua-v-amoxor_d` | cosim-v | default | ERROR | - | - | 4s | 189293548 | ERROR order=599b3308e462 |
| `rv64ua-v-amoxor_w` | cosim-v | default | ERROR | - | - | 3s | 662340416 | ERROR order=2d6bf08fbcf3 |
| `rv64ua-v-lrsc` | cosim-v | default | ERROR | - | - | 3s | 70994836 | ERROR order=f6605bfb5afd |
| `rv64uc-v-rvc` | cosim-v | default | ERROR | - | - | 4s | 149402496 | ERROR order=f40adf88a67f |
| `rv64ud-v-fadd` | cosim-v | default | ERROR | - | - | 3s | 492632311 | ERROR order=edea50c45cd9 |
| `rv64ud-v-fclass` | cosim-v | default | ERROR | - | - | 3s | 407417028 | ERROR order=d322b0d05b8b |
| `rv64ud-v-fcmp` | cosim-v | default | ERROR | - | - | 3s | 257926332 | ERROR order=8b1a4a473b33 |
| `rv64ud-v-fcvt` | cosim-v | default | ERROR | - | - | 3s | 375361469 | ERROR order=1ffec63b05e6 |
| `rv64ud-v-fcvt_w` | cosim-v | default | ERROR | - | - | 4s | 814966882 | ERROR order=60a9674809d6 |
| `rv64ud-v-fdiv` | cosim-v | default | ERROR | - | - | 4s | 973175136 | ERROR order=c5add409ce5a |
| `rv64ud-v-fmadd` | cosim-v | default | ERROR | - | - | 3s | 913306690 | ERROR order=5db59439d85c |
| `rv64ud-v-fmin` | cosim-v | default | ERROR | - | - | 3s | 163439912 | ERROR order=d9f08028a068 |
| `rv64ud-v-ldst` | cosim-v | default | ERROR | - | - | 2s | 406073189 | ERROR order=6b92e691acb0 |
| `rv64ud-v-move` | cosim-v | default | ERROR | - | - | 4s | 243715167 | ERROR order=eb71970dcaec |
| `rv64ud-v-recoding` | cosim-v | default | ERROR | - | - | 3s | 91774729 | ERROR order=261254e1d109 |
| `rv64ud-v-structural` | cosim-v | default | ERROR | - | - | 4s | 816163849 | ERROR order=86d375ddcc1c |
| `rv64uf-v-fadd` | cosim-v | default | ERROR | - | - | 4s | 301807582 | ERROR order=59075a0f4a19 |
| `rv64uf-v-fclass` | cosim-v | default | ERROR | - | - | 3s | 600688472 | ERROR order=8f680f1020b9 |
| `rv64uf-v-fcmp` | cosim-v | default | ERROR | - | - | 4s | 581974745 | ERROR order=e6898cd359c9 |
| `rv64uf-v-fcvt` | cosim-v | default | ERROR | - | - | 3s | 839922375 | ERROR order=e1ea7a5d434f |
| `rv64uf-v-fcvt_w` | cosim-v | default | ERROR | - | - | 3s | 254842120 | ERROR order=9686332e6bc7 |
| `rv64uf-v-fdiv` | cosim-v | default | ERROR | - | - | 4s | 657965021 | ERROR order=73021fd7327c |
| `rv64uf-v-fmadd` | cosim-v | default | ERROR | - | - | 3s | 782301602 | ERROR order=5a26629f297e |
| `rv64uf-v-fmin` | cosim-v | default | ERROR | - | - | 3s | 587744457 | ERROR order=cf42ff8df5ed |
| `rv64uf-v-ldst` | cosim-v | default | ERROR | - | - | 3s | 40287425 | ERROR order=16f09fe0064c |
| `rv64uf-v-move` | cosim-v | default | ERROR | - | - | 3s | 822536167 | ERROR order=1f645b3d0602 |
| `rv64uf-v-recoding` | cosim-v | default | ERROR | - | - | 4s | 392033181 | ERROR order=e9fc83e8e262 |
| `rv64ui-v-add` | cosim-v | default | ERROR | - | - | 4s | 537455523 | ERROR order=11f9b9cfff53 |
| `rv64ui-v-addi` | cosim-v | default | ERROR | - | - | 3s | 641616186 | ERROR order=c97bb5a57ccb |
| `rv64ui-v-addiw` | cosim-v | default | ERROR | - | - | 2s | 724401736 | ERROR order=d0a2bb1edb8e |
| `rv64ui-v-addw` | cosim-v | default | ERROR | - | - | 2s | 667046458 | ERROR order=2e7561286673 |
| `rv64ui-v-and` | cosim-v | default | ERROR | - | - | 4s | 618746175 | ERROR order=c250e2df6abe |
| `rv64ui-v-andi` | cosim-v | default | ERROR | - | - | 3s | 507376411 | ERROR order=0b02348d9614 |
| `rv64ui-v-auipc` | cosim-v | default | ERROR | - | - | 4s | 229301447 | ERROR order=063fa3e47ce1 |
| `rv64ui-v-beq` | cosim-v | default | ERROR | - | - | 4s | 870523042 | ERROR order=ce1242f6f166 |
| `rv64ui-v-bge` | cosim-v | default | ERROR | - | - | 3s | 629832787 | ERROR order=1820507f79e7 |
| `rv64ui-v-bgeu` | cosim-v | default | ERROR | - | - | 4s | 64338018 | ERROR order=ea69dc58827d |
| `rv64ui-v-blt` | cosim-v | default | ERROR | - | - | 3s | 798701969 | ERROR order=0bfeb2967a49 |
| `rv64ui-v-bltu` | cosim-v | default | ERROR | - | - | 3s | 960062993 | ERROR order=0c1fef867478 |
| `rv64ui-v-bne` | cosim-v | default | ERROR | - | - | 4s | 789488276 | ERROR order=f29f55de0651 |
| `rv64ui-v-fence_i` | cosim-v | default | ERROR | - | - | 3s | 897338508 | ERROR order=174027a9ed98 |
| `rv64ui-v-jal` | cosim-v | default | ERROR | - | - | 3s | 151698487 | ERROR order=25988e39015e |
| `rv64ui-v-jalr` | cosim-v | default | ERROR | - | - | 3s | 950813718 | ERROR order=ba357e5edd13 |
| `rv64ui-v-lb` | cosim-v | default | ERROR | - | - | 3s | 425818839 | ERROR order=0ccc9f18de0a |
| `rv64ui-v-lbu` | cosim-v | default | ERROR | - | - | 4s | 230174854 | ERROR order=2b334d4c6f1e |
| `rv64ui-v-ld` | cosim-v | default | ERROR | - | - | 4s | 868667458 | ERROR order=aa9da0cf752c |
| `rv64ui-v-ld_st` | cosim-v | default | ERROR | - | - | 3s | 521078961 | ERROR order=3665eb9c6bf7 |
| `rv64ui-v-lh` | cosim-v | default | ERROR | - | - | 2s | 137404475 | ERROR order=ab15b8e4581d |
| `rv64ui-v-lhu` | cosim-v | default | ERROR | - | - | 2s | 104505537 | ERROR order=fd20672decae |
| `rv64ui-v-lui` | cosim-v | default | ERROR | - | - | 4s | 329035648 | ERROR order=41826e44da89 |
| `rv64ui-v-lw` | cosim-v | default | ERROR | - | - | 3s | 261555613 | ERROR order=9cddd4e79953 |
| `rv64ui-v-lwu` | cosim-v | default | ERROR | - | - | 4s | 384252218 | ERROR order=309fd4787bf1 |
| `rv64ui-v-ma_data` | cosim-v | default | ERROR | - | - | 4s | 288400443 | ERROR order=d2c592db22d5 |
| `rv64ui-v-or` | cosim-v | default | ERROR | - | - | 3s | 203437496 | ERROR order=19b23656231e |
| `rv64ui-v-ori` | cosim-v | default | ERROR | - | - | 4s | 876201555 | ERROR order=cb4c983e81ff |
| `rv64ui-v-sb` | cosim-v | default | ERROR | - | - | 3s | 133362492 | ERROR order=bbb3113b0fc7 |
| `rv64ui-v-sd` | cosim-v | default | ERROR | - | - | 2s | 675394587 | ERROR order=533205cb523e |
| `rv64ui-v-sh` | cosim-v | default | ERROR | - | - | 2s | 802876604 | ERROR order=696790154d33 |
| `rv64ui-v-simple` | cosim-v | default | ERROR | - | - | 2s | 748407432 | ERROR order=73e878f0f383 |
| `rv64ui-v-sll` | cosim-v | default | ERROR | - | - | 2s | 356470713 | ERROR order=4dfa24e381e8 |
| `rv64ui-v-slli` | cosim-v | default | ERROR | - | - | 2s | 919082346 | ERROR order=7b2ecdc0b5cd |
| `rv64ui-v-slliw` | cosim-v | default | ERROR | - | - | 2s | 306941011 | ERROR order=df5f0a62e567 |
| `rv64ui-v-sllw` | cosim-v | default | ERROR | - | - | 2s | 136819736 | ERROR order=64a2d0345217 |
| `rv64ui-v-slt` | cosim-v | default | ERROR | - | - | 2s | 137162745 | ERROR order=dacd54b718a8 |
| `rv64ui-v-slti` | cosim-v | default | ERROR | - | - | 1s | 631650427 | ERROR order=c7a69b19768e |
| `rv64ui-v-sltiu` | cosim-v | default | ERROR | - | - | 1s | 175340496 | ERROR order=3250305523fd |
| `rv64ui-v-sltu` | cosim-v | default | ERROR | - | - | 2s | 54707981 | ERROR order=3823dc788637 |
| `rv64ui-v-sra` | cosim-v | default | ERROR | - | - | 2s | 261552777 | ERROR order=1f0d6cbbba44 |
| `rv64ui-v-srai` | cosim-v | default | ERROR | - | - | 2s | 162610412 | ERROR order=3ddfe357d521 |
| `rv64ui-v-sraiw` | cosim-v | default | ERROR | - | - | 3s | 107773234 | ERROR order=f100f7a3cbde |
| `rv64ui-v-sraw` | cosim-v | default | ERROR | - | - | 3s | 236995122 | ERROR order=db6190c88005 |
| `rv64ui-v-srl` | cosim-v | default | ERROR | - | - | 2s | 153969515 | ERROR order=daa7362afa80 |
| `rv64ui-v-srli` | cosim-v | default | ERROR | - | - | 2s | 59477018 | ERROR order=263cdca5865b |
| `rv64ui-v-srliw` | cosim-v | default | ERROR | - | - | 2s | 526956945 | ERROR order=8c6e64eaec70 |
| `rv64ui-v-srlw` | cosim-v | default | ERROR | - | - | 2s | 282221392 | ERROR order=7ed9eca0c0d4 |
| `rv64ui-v-st_ld` | cosim-v | default | ERROR | - | - | 2s | 289999068 | ERROR order=8ff315cf13d5 |
| `rv64ui-v-sub` | cosim-v | default | ERROR | - | - | 2s | 609136252 | ERROR order=af6e55f43cac |
| `rv64ui-v-subw` | cosim-v | default | ERROR | - | - | 2s | 538128988 | ERROR order=deba6a49dd0e |
| `rv64ui-v-sw` | cosim-v | default | ERROR | - | - | 2s | 35075292 | ERROR order=c78614b5862b |
| `rv64ui-v-xor` | cosim-v | default | ERROR | - | - | 2s | 206888120 | ERROR order=0f7d90ac226d |
| `rv64ui-v-xori` | cosim-v | default | ERROR | - | - | 2s | 581706956 | ERROR order=d191c8b6f026 |
| `rv64um-v-div` | cosim-v | default | ERROR | - | - | 2s | 765784636 | ERROR order=7490a9f63871 |
| `rv64um-v-divu` | cosim-v | default | ERROR | - | - | 1s | 838471259 | ERROR order=b23078a7a9ca |
| `rv64um-v-divuw` | cosim-v | default | ERROR | - | - | 1s | 577291268 | ERROR order=c6342de0f410 |
| `rv64um-v-divw` | cosim-v | default | ERROR | - | - | 2s | 145461448 | ERROR order=14ea7d51f03f |
| `rv64um-v-mul` | cosim-v | default | ERROR | - | - | 2s | 881507139 | ERROR order=a272892c4e62 |
| `rv64um-v-mulh` | cosim-v | default | ERROR | - | - | 2s | 339172416 | ERROR order=6b638df6352f |
| `rv64um-v-mulhsu` | cosim-v | default | ERROR | - | - | 3s | 869664530 | ERROR order=eaee49946b1f |
| `rv64um-v-mulhu` | cosim-v | default | ERROR | - | - | 3s | 200839116 | ERROR order=25292009d70a |
| `rv64um-v-mulw` | cosim-v | default | ERROR | - | - | 2s | 523066970 | ERROR order=ea2216acecc7 |
| `rv64um-v-rem` | cosim-v | default | ERROR | - | - | 2s | 837942313 | ERROR order=8d076fb2ecf3 |
| `rv64um-v-remu` | cosim-v | default | ERROR | - | - | 2s | 238788961 | ERROR order=f21fffbd711d |
| `rv64um-v-remuw` | cosim-v | default | ERROR | - | - | 2s | 128683790 | ERROR order=d0b439331e88 |
| `rv64um-v-remw` | cosim-v | default | ERROR | - | - | 2s | 969554957 | ERROR order=7a167044f198 |
| `rv64uzba-v-add_uw` | cosim-v | default | ERROR | - | - | 3s | 463200183 | ERROR order=672be07c4539 |
| `rv64uzba-v-sh1add` | cosim-v | default | ERROR | - | - | 2s | 548819950 | ERROR order=614282607c01 |
| `rv64uzba-v-sh1add_uw` | cosim-v | default | ERROR | - | - | 2s | 568663415 | ERROR order=29563d524c9b |
| `rv64uzba-v-sh2add` | cosim-v | default | ERROR | - | - | 2s | 184139888 | ERROR order=1fd4d8039974 |
| `rv64uzba-v-sh2add_uw` | cosim-v | default | ERROR | - | - | 2s | 347208356 | ERROR order=d04292b96d9d |
| `rv64uzba-v-sh3add` | cosim-v | default | ERROR | - | - | 2s | 1575682 | ERROR order=29447fcc32cc |
| `rv64uzba-v-sh3add_uw` | cosim-v | default | ERROR | - | - | 1s | 538572486 | ERROR order=82d3282e830e |
| `rv64uzba-v-slli_uw` | cosim-v | default | ERROR | - | - | 1s | 964382086 | ERROR order=43c8993e447b |
| `rv64uzbb-v-andn` | cosim-v | default | ERROR | - | - | 2s | 755570969 | ERROR order=d978eb9165fb |
| `rv64uzbb-v-clz` | cosim-v | default | ERROR | - | - | 2s | 216662456 | ERROR order=a3f01dc487c3 |
| `rv64uzbb-v-clzw` | cosim-v | default | ERROR | - | - | 2s | 413805561 | ERROR order=4b01654c08f5 |
| `rv64uzbb-v-cpop` | cosim-v | default | ERROR | - | - | 3s | 148944196 | ERROR order=b4840db6229c |
| `rv64uzbb-v-cpopw` | cosim-v | default | ERROR | - | - | 3s | 372446878 | ERROR order=37f6c5dba505 |
| `rv64uzbb-v-ctz` | cosim-v | default | ERROR | - | - | 2s | 474982891 | ERROR order=a1f0f82d45ac |
| `rv64uzbb-v-ctzw` | cosim-v | default | ERROR | - | - | 2s | 267007963 | ERROR order=601cc66b8f5a |
| `rv64uzbb-v-max` | cosim-v | default | ERROR | - | - | 2s | 290974762 | ERROR order=32a77b45cf1c |
| `rv64uzbb-v-maxu` | cosim-v | default | ERROR | - | - | 2s | 303070053 | ERROR order=779d54560069 |
| `rv64uzbb-v-min` | cosim-v | default | ERROR | - | - | 2s | 854654827 | ERROR order=1ac77be812bb |
| `rv64uzbb-v-minu` | cosim-v | default | ERROR | - | - | 2s | 7763229 | ERROR order=61b0bb448337 |
| `rv64uzbb-v-orc_b` | cosim-v | default | ERROR | - | - | 2s | 58559288 | ERROR order=7513c8f60dde |
| `rv64uzbb-v-orn` | cosim-v | default | ERROR | - | - | 2s | 39566490 | ERROR order=5a289c0be3a3 |
| `rv64uzbb-v-rev8` | cosim-v | default | ERROR | - | - | 2s | 38894219 | ERROR order=7d445ca6224f |
| `rv64uzbb-v-rol` | cosim-v | default | ERROR | - | - | 2s | 461688497 | ERROR order=1bc1b9386cfc |
| `rv64uzbb-v-rolw` | cosim-v | default | ERROR | - | - | 2s | 912896458 | ERROR order=f5e887829906 |
| `rv64uzbb-v-ror` | cosim-v | default | ERROR | - | - | 1s | 597205372 | ERROR order=a2cc3c35908e |
| `rv64uzbb-v-rori` | cosim-v | default | ERROR | - | - | 1s | 286329970 | ERROR order=080d3da5e2d4 |
| `rv64uzbb-v-roriw` | cosim-v | default | ERROR | - | - | 2s | 941375355 | ERROR order=2f506dbc1ac2 |
| `rv64uzbb-v-rorw` | cosim-v | default | ERROR | - | - | 2s | 66527111 | ERROR order=3261612ae4e8 |
| `rv64uzbb-v-sext_b` | cosim-v | default | ERROR | - | - | 2s | 203748903 | ERROR order=fcffc2ebd573 |
| `rv64uzbb-v-sext_h` | cosim-v | default | ERROR | - | - | 3s | 18393914 | ERROR order=0f920e92a07f |
| `rv64uzbb-v-xnor` | cosim-v | default | ERROR | - | - | 3s | 924600208 | ERROR order=176b5ae85314 |
| `rv64uzbb-v-zext_h` | cosim-v | default | ERROR | - | - | 2s | 54726802 | ERROR order=e3b9c10dee59 |
| `rv64uzbc-v-clmul` | cosim-v | default | ERROR | - | - | 2s | 575249542 | ERROR order=2537d12df869 |
| `rv64uzbc-v-clmulh` | cosim-v | default | ERROR | - | - | 2s | 62910968 | ERROR order=89aacad71f65 |
| `rv64uzbc-v-clmulr` | cosim-v | default | ERROR | - | - | 2s | 417658311 | ERROR order=b35cead78359 |
| `rv64uzbkb-v-brev8` | cosim-v | default | ERROR | - | - | 2s | 149994560 | ERROR order=967507a3db8c |
| `rv64uzbkb-v-pack` | cosim-v | default | ERROR | - | - | 2s | 816067830 | ERROR order=5f06afc52d31 |
| `rv64uzbkb-v-packh` | cosim-v | default | ERROR | - | - | 1s | 624559031 | ERROR order=86784b8a80c6 |
| `rv64uzbkb-v-packw` | cosim-v | default | ERROR | - | - | 1s | 818794857 | ERROR order=04e55c41e83d |
| `rv64uzbkx-v-xperm4` | cosim-v | default | ERROR | - | - | 1s | 811096311 | ERROR order=552872f93afe |
| `rv64uzbkx-v-xperm8` | cosim-v | default | ERROR | - | - | 1s | 657005277 | ERROR order=40656191bf35 |
| `rv64uzbs-v-bclr` | cosim-v | default | ERROR | - | - | 1s | 540766352 | ERROR order=a0f6065fffe4 |
| `rv64uzbs-v-bclri` | cosim-v | default | ERROR | - | - | 1s | 627080020 | ERROR order=01a3e9ae4b80 |
| `rv64uzbs-v-bext` | cosim-v | default | ERROR | - | - | 1s | 886970060 | ERROR order=a27dcfec3965 |
| `rv64uzbs-v-bexti` | cosim-v | default | ERROR | - | - | 1s | 577214935 | ERROR order=39027f80c4b9 |
| `rv64uzbs-v-binv` | cosim-v | default | ERROR | - | - | 1s | 583211690 | ERROR order=95de317aaa71 |
| `rv64uzbs-v-binvi` | cosim-v | default | ERROR | - | - | 1s | 300298961 | ERROR order=4ce65657844d |
| `rv64uzbs-v-bset` | cosim-v | default | ERROR | - | - | 1s | 407112185 | ERROR order=bdf519970807 |
| `rv64uzbs-v-bseti` | cosim-v | default | ERROR | - | - | 1s | 69102589 | ERROR order=4e5f1762b852 |
| `rv64uzfh-v-fadd` | cosim-v | default | ERROR | - | - | 1s | 954639198 | ERROR order=72344db0390c |
| `rv64uzfh-v-fclass` | cosim-v | default | ERROR | - | - | 1s | 806921016 | ERROR order=d60d1720a5c7 |
| `rv64uzfh-v-fcmp` | cosim-v | default | ERROR | - | - | 1s | 599220528 | ERROR order=865fa018ed88 |
| `rv64uzfh-v-fcvt` | cosim-v | default | ERROR | - | - | 2s | 322039385 | ERROR order=3e51ffc1fe33 |
| `rv64uzfh-v-fcvt_w` | cosim-v | default | ERROR | - | - | 2s | 488398123 | ERROR order=23073afd2400 |
| `rv64uzfh-v-fdiv` | cosim-v | default | ERROR | - | - | 2s | 503031434 | ERROR order=d463ec3633da |
| `rv64uzfh-v-fmadd` | cosim-v | default | ERROR | - | - | 1s | 787435067 | ERROR order=c7e8098a19b8 |
| `rv64uzfh-v-fmin` | cosim-v | default | ERROR | - | - | 1s | 549272342 | ERROR order=5c2f94be7ff6 |
| `rv64uzfh-v-ldst` | cosim-v | default | ERROR | - | - | 1s | 132154904 | ERROR order=9711b1d2dc52 |
| `rv64uzfh-v-move` | cosim-v | default | ERROR | - | - | 1s | 371251459 | ERROR order=d33aa39533ef |
| `rv64uzfh-v-recoding` | cosim-v | default | ERROR | - | - | 1s | 399868932 | ERROR order=8451294e8fb5 |
| `rv64uzicond-v-czero_eqz` | cosim-v | default | ERROR | - | - | 1s | 497661509 | ERROR order=b2eb7ee876c4 |
| `rv64uzicond-v-czero_nez` | cosim-v | default | ERROR | - | - | 1s | 410665252 | ERROR order=7011a8f2c344 |

## All 370 results

<details>
<summary>Full per-test table</summary>

| Test | Suite | TB | Status | cycles | wall |
|---|---|---|---|---|---|
| rv64mi-p-breakpoint | cosim-p | default | ERROR | - | 3 |
| rv64mi-p-csr | cosim-p | default | ERROR | - | 3 |
| rv64mi-p-illegal | cosim-p | default | ERROR | - | 3 |
| rv64mi-p-instret_overflow | cosim-p | default | ERROR | - | 3 |
| rv64mi-p-ld-misaligned | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-lh-misaligned | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-lw-misaligned | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-ma_addr | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-ma_fetch | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-mcsr | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-pmpaddr | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-sbreak | cosim-p | default | ERROR | - | 2 |
| rv64mi-p-scall | cosim-p | default | ERROR | - | 1 |
| rv64mi-p-sd-misaligned | cosim-p | default | ERROR | - | 1 |
| rv64mi-p-sh-misaligned | cosim-p | default | ERROR | - | 1 |
| rv64mi-p-sw-misaligned | cosim-p | default | ERROR | - | 1 |
| rv64mi-p-zicntr | cosim-p | default | ERROR | - | 2 |
| rv64mzicbo-p-zero | cosim-p | default | ERROR | - | 2 |
| rv64si-p-csr | cosim-p | default | ERROR | - | 2 |
| rv64si-p-dirty | cosim-p | default | ERROR | - | 2 |
| rv64si-p-icache-alias | cosim-p | default | ERROR | - | 2 |
| rv64si-p-ma_fetch | cosim-p | default | ERROR | - | 2 |
| rv64si-p-sbreak | cosim-p | default | ERROR | - | 2 |
| rv64si-p-scall | cosim-p | default | ERROR | - | 2 |
| rv64si-p-wfi | cosim-p | default | ERROR | - | 1 |
| rv64ssvnapot-p-napot | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoadd_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoadd_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoand_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoand_w | cosim-p | default | ERROR | - | 1 |
| rv64ua-p-amomax_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amomax_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amomaxu_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amomaxu_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amomin_d | cosim-p | default | ERROR | - | 1 |
| rv64ua-p-amomin_w | cosim-p | default | ERROR | - | 1 |
| rv64ua-p-amominu_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amominu_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoor_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoor_w | cosim-p | default | ERROR | - | 1 |
| rv64ua-p-amoswap_d | cosim-p | default | ERROR | - | 1 |
| rv64ua-p-amoswap_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoxor_d | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-amoxor_w | cosim-p | default | ERROR | - | 2 |
| rv64ua-p-lrsc | cosim-p | default | ERROR | - | 1 |
| rv64uc-p-rvc | cosim-p | default | ERROR | - | 1 |
| rv64ud-p-fadd | cosim-p | default | ERROR | - | 1 |
| rv64ud-p-fclass | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fcmp | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fcvt | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fcvt_w | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fdiv | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fmadd | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-fmin | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-ldst | cosim-p | default | ERROR | - | 2 |
| rv64ud-p-move | cosim-p | default | ERROR | - | 1 |
| rv64ud-p-recoding | cosim-p | default | ERROR | - | 1 |
| rv64ud-p-structural | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fadd | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fclass | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fcmp | cosim-p | default | ERROR | - | 1 |
| rv64uf-p-fcvt | cosim-p | default | ERROR | - | 1 |
| rv64uf-p-fcvt_w | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fdiv | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fmadd | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-fmin | cosim-p | default | ERROR | - | 1 |
| rv64uf-p-ldst | cosim-p | default | ERROR | - | 1 |
| rv64uf-p-move | cosim-p | default | ERROR | - | 2 |
| rv64uf-p-recoding | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-add | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-addi | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-addiw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-addw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-and | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-andi | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-auipc | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-beq | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-bge | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-bgeu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-blt | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-bltu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-bne | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-fence_i | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-jal | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-jalr | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-lb | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-lbu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-ld | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-ld_st | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-lh | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-lhu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-lui | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-lw | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-lwu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-ma_data | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-or | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-ori | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sb | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-sd | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-sh | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-simple | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sll | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-slli | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-slliw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sllw | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-slt | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-slti | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sltiu | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-sltu | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sra | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-srai | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sraiw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sraw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-srl | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-srli | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-srliw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-srlw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-st_ld | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sub | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-subw | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-sw | cosim-p | default | ERROR | - | 1 |
| rv64ui-p-xor | cosim-p | default | ERROR | - | 2 |
| rv64ui-p-xori | cosim-p | default | ERROR | - | 2 |
| rv64um-p-div | cosim-p | default | ERROR | - | 1 |
| rv64um-p-divu | cosim-p | default | ERROR | - | 2 |
| rv64um-p-divuw | cosim-p | default | ERROR | - | 2 |
| rv64um-p-divw | cosim-p | default | ERROR | - | 2 |
| rv64um-p-mul | cosim-p | default | ERROR | - | 2 |
| rv64um-p-mulh | cosim-p | default | ERROR | - | 2 |
| rv64um-p-mulhsu | cosim-p | default | ERROR | - | 1 |
| rv64um-p-mulhu | cosim-p | default | ERROR | - | 1 |
| rv64um-p-mulw | cosim-p | default | ERROR | - | 2 |
| rv64um-p-rem | cosim-p | default | ERROR | - | 1 |
| rv64um-p-remu | cosim-p | default | ERROR | - | 2 |
| rv64um-p-remuw | cosim-p | default | ERROR | - | 2 |
| rv64um-p-remw | cosim-p | default | ERROR | - | 1 |
| rv64uzba-p-add_uw | cosim-p | default | ERROR | - | 1 |
| rv64uzba-p-sh1add | cosim-p | default | ERROR | - | 2 |
| rv64uzba-p-sh1add_uw | cosim-p | default | ERROR | - | 2 |
| rv64uzba-p-sh2add | cosim-p | default | ERROR | - | 2 |
| rv64uzba-p-sh2add_uw | cosim-p | default | ERROR | - | 2 |
| rv64uzba-p-sh3add | cosim-p | default | ERROR | - | 1 |
| rv64uzba-p-sh3add_uw | cosim-p | default | ERROR | - | 1 |
| rv64uzba-p-slli_uw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-andn | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-clz | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-clzw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-cpop | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-cpopw | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-ctz | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-ctzw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-max | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-maxu | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-min | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-minu | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-orc_b | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-orn | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-rev8 | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-rol | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-rolw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-ror | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-rori | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-roriw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-rorw | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-sext_b | cosim-p | default | ERROR | - | 1 |
| rv64uzbb-p-sext_h | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-xnor | cosim-p | default | ERROR | - | 2 |
| rv64uzbb-p-zext_h | cosim-p | default | ERROR | - | 1 |
| rv64uzbc-p-clmul | cosim-p | default | ERROR | - | 2 |
| rv64uzbc-p-clmulh | cosim-p | default | ERROR | - | 1 |
| rv64uzbc-p-clmulr | cosim-p | default | ERROR | - | 2 |
| rv64uzbkb-p-brev8 | cosim-p | default | ERROR | - | 2 |
| rv64uzbkb-p-pack | cosim-p | default | ERROR | - | 2 |
| rv64uzbkb-p-packh | cosim-p | default | ERROR | - | 2 |
| rv64uzbkb-p-packw | cosim-p | default | ERROR | - | 1 |
| rv64uzbkx-p-xperm4 | cosim-p | default | ERROR | - | 2 |
| rv64uzbkx-p-xperm8 | cosim-p | default | ERROR | - | 1 |
| rv64uzbs-p-bclr | cosim-p | default | ERROR | - | 2 |
| rv64uzbs-p-bclri | cosim-p | default | ERROR | - | 2 |
| rv64uzbs-p-bext | cosim-p | default | ERROR | - | 2 |
| rv64uzbs-p-bexti | cosim-p | default | ERROR | - | 1 |
| rv64uzbs-p-binv | cosim-p | default | ERROR | - | 2 |
| rv64uzbs-p-binvi | cosim-p | default | ERROR | - | 2 |
| rv64uzbs-p-bset | cosim-p | default | ERROR | - | 1 |
| rv64uzbs-p-bseti | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fadd | cosim-p | default | ERROR | - | 1 |
| rv64uzfh-p-fclass | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fcmp | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fcvt | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fcvt_w | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fdiv | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fmadd | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-fmin | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-ldst | cosim-p | default | ERROR | - | 2 |
| rv64uzfh-p-move | cosim-p | default | ERROR | - | 1 |
| rv64uzfh-p-recoding | cosim-p | default | ERROR | - | 1 |
| rv64uzicond-p-czero_eqz | cosim-p | default | ERROR | - | 1 |
| rv64uzicond-p-czero_nez | cosim-p | default | ERROR | - | 1 |
| rv64ua-v-amoadd_d | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amoadd_w | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amoand_d | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amoand_w | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amomax_d | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amomax_w | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amomaxu_d | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amomaxu_w | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amomin_d | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amomin_w | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amominu_d | cosim-v | default | ERROR | - | 2 |
| rv64ua-v-amominu_w | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amoor_d | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amoor_w | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amoswap_d | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amoswap_w | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-amoxor_d | cosim-v | default | ERROR | - | 4 |
| rv64ua-v-amoxor_w | cosim-v | default | ERROR | - | 3 |
| rv64ua-v-lrsc | cosim-v | default | ERROR | - | 3 |
| rv64uc-v-rvc | cosim-v | default | ERROR | - | 4 |
| rv64ud-v-fadd | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-fclass | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-fcmp | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-fcvt | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-fcvt_w | cosim-v | default | ERROR | - | 4 |
| rv64ud-v-fdiv | cosim-v | default | ERROR | - | 4 |
| rv64ud-v-fmadd | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-fmin | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-ldst | cosim-v | default | ERROR | - | 2 |
| rv64ud-v-move | cosim-v | default | ERROR | - | 4 |
| rv64ud-v-recoding | cosim-v | default | ERROR | - | 3 |
| rv64ud-v-structural | cosim-v | default | ERROR | - | 4 |
| rv64uf-v-fadd | cosim-v | default | ERROR | - | 4 |
| rv64uf-v-fclass | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-fcmp | cosim-v | default | ERROR | - | 4 |
| rv64uf-v-fcvt | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-fcvt_w | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-fdiv | cosim-v | default | ERROR | - | 4 |
| rv64uf-v-fmadd | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-fmin | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-ldst | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-move | cosim-v | default | ERROR | - | 3 |
| rv64uf-v-recoding | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-add | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-addi | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-addiw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-addw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-and | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-andi | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-auipc | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-beq | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-bge | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-bgeu | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-blt | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-bltu | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-bne | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-fence_i | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-jal | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-jalr | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-lb | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-lbu | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-ld | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-ld_st | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-lh | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-lhu | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-lui | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-lw | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-lwu | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-ma_data | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-or | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-ori | cosim-v | default | ERROR | - | 4 |
| rv64ui-v-sb | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-sd | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sh | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-simple | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sll | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-slli | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-slliw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sllw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-slt | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-slti | cosim-v | default | ERROR | - | 1 |
| rv64ui-v-sltiu | cosim-v | default | ERROR | - | 1 |
| rv64ui-v-sltu | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sra | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-srai | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sraiw | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-sraw | cosim-v | default | ERROR | - | 3 |
| rv64ui-v-srl | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-srli | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-srliw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-srlw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-st_ld | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sub | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-subw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-sw | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-xor | cosim-v | default | ERROR | - | 2 |
| rv64ui-v-xori | cosim-v | default | ERROR | - | 2 |
| rv64um-v-div | cosim-v | default | ERROR | - | 2 |
| rv64um-v-divu | cosim-v | default | ERROR | - | 1 |
| rv64um-v-divuw | cosim-v | default | ERROR | - | 1 |
| rv64um-v-divw | cosim-v | default | ERROR | - | 2 |
| rv64um-v-mul | cosim-v | default | ERROR | - | 2 |
| rv64um-v-mulh | cosim-v | default | ERROR | - | 2 |
| rv64um-v-mulhsu | cosim-v | default | ERROR | - | 3 |
| rv64um-v-mulhu | cosim-v | default | ERROR | - | 3 |
| rv64um-v-mulw | cosim-v | default | ERROR | - | 2 |
| rv64um-v-rem | cosim-v | default | ERROR | - | 2 |
| rv64um-v-remu | cosim-v | default | ERROR | - | 2 |
| rv64um-v-remuw | cosim-v | default | ERROR | - | 2 |
| rv64um-v-remw | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-add_uw | cosim-v | default | ERROR | - | 3 |
| rv64uzba-v-sh1add | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-sh1add_uw | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-sh2add | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-sh2add_uw | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-sh3add | cosim-v | default | ERROR | - | 2 |
| rv64uzba-v-sh3add_uw | cosim-v | default | ERROR | - | 1 |
| rv64uzba-v-slli_uw | cosim-v | default | ERROR | - | 1 |
| rv64uzbb-v-andn | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-clz | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-clzw | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-cpop | cosim-v | default | ERROR | - | 3 |
| rv64uzbb-v-cpopw | cosim-v | default | ERROR | - | 3 |
| rv64uzbb-v-ctz | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-ctzw | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-max | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-maxu | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-min | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-minu | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-orc_b | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-orn | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-rev8 | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-rol | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-rolw | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-ror | cosim-v | default | ERROR | - | 1 |
| rv64uzbb-v-rori | cosim-v | default | ERROR | - | 1 |
| rv64uzbb-v-roriw | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-rorw | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-sext_b | cosim-v | default | ERROR | - | 2 |
| rv64uzbb-v-sext_h | cosim-v | default | ERROR | - | 3 |
| rv64uzbb-v-xnor | cosim-v | default | ERROR | - | 3 |
| rv64uzbb-v-zext_h | cosim-v | default | ERROR | - | 2 |
| rv64uzbc-v-clmul | cosim-v | default | ERROR | - | 2 |
| rv64uzbc-v-clmulh | cosim-v | default | ERROR | - | 2 |
| rv64uzbc-v-clmulr | cosim-v | default | ERROR | - | 2 |
| rv64uzbkb-v-brev8 | cosim-v | default | ERROR | - | 2 |
| rv64uzbkb-v-pack | cosim-v | default | ERROR | - | 2 |
| rv64uzbkb-v-packh | cosim-v | default | ERROR | - | 1 |
| rv64uzbkb-v-packw | cosim-v | default | ERROR | - | 1 |
| rv64uzbkx-v-xperm4 | cosim-v | default | ERROR | - | 1 |
| rv64uzbkx-v-xperm8 | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bclr | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bclri | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bext | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bexti | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-binv | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-binvi | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bset | cosim-v | default | ERROR | - | 1 |
| rv64uzbs-v-bseti | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-fadd | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-fclass | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-fcmp | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-fcvt | cosim-v | default | ERROR | - | 2 |
| rv64uzfh-v-fcvt_w | cosim-v | default | ERROR | - | 2 |
| rv64uzfh-v-fdiv | cosim-v | default | ERROR | - | 2 |
| rv64uzfh-v-fmadd | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-fmin | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-ldst | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-move | cosim-v | default | ERROR | - | 1 |
| rv64uzfh-v-recoding | cosim-v | default | ERROR | - | 1 |
| rv64uzicond-v-czero_eqz | cosim-v | default | ERROR | - | 1 |
| rv64uzicond-v-czero_nez | cosim-v | default | ERROR | - | 1 |

</details>
