# Nova CI Regression Report

- **Nova SHA:** `a0b6f78d9f119b83ff63bdf7c03845c42fdf09ca`
- **Run:** https://github.com/rain91508-cmd/pyo3-ci/actions/runs/52340971415
- **Selected suites:** riscv-tests=`False`, ACT4=`False` (filter=`all`, cosim=`True`), benchmarks=`True` (cosim=`True`), random=`False` (uncached), block=`True`
- **Job results:** build=`success`, riscv-tests=`skipped`, act4=`skipped`, benchmarks=`failure`, random=`skipped`, block=`success`

## Block-Level Tests (Consolidated)

- `block status=PASS fail=0 rc=0`

## Benchmarks Summary (cosim=`True`)

| Benchmark | Status |
| :--- | :--- |
| `coremark-pro/cjpeg.elf` | FAIL |
| `coremark-pro/core.elf` | FAIL |
| `coremark-pro/parser.elf` | PASS |
| `coremark-pro/sha.elf` | PASS |
| `coremark-pro/zip.elf` | PASS |
| `dhrystone.riscv` | PASS |
| `embench/aha-mont64.elf` | PASS |
| `embench/crc32.elf` | PASS |
| `embench/cubic.elf` | PASS |
| `embench/edn.elf` | PASS |
| `embench/huffbench.elf` | PASS |
| `embench/matmult-int.elf` | PASS |
| `embench/minver.elf` | PASS |
| `embench/nbody.elf` | PASS |
| `embench/nettle-aes.elf` | PASS |
| `embench/nettle-sha256.elf` | PASS |
| `embench/nsichneu.elf` | PASS |
| `embench/picojpeg.elf` | FAIL |
| `embench/qrduino.elf` | PASS |
| `embench/sglib-combined.elf` | FAIL |
| `embench/slre.elf` | PASS |
| `embench/st.elf` | PASS |
| `embench/statemate.elf` | PASS |
| `embench/ud.elf` | PASS |
| `embench/wikisort.elf` | PASS |
| `median.riscv` | PASS |
| `memcpy.riscv` | PASS |
| `mibench/adpcm.elf` | PASS |
| `mibench/basicmath.elf` | PASS |
| `mibench/bitcount.elf` | FAIL |
| `mibench/blowfish.elf` | FAIL |
| `mibench/dijkstra.elf` | PASS |
| `mibench/fft.elf` | FAIL |
| `mibench/gsm.elf` | PASS |
| `mibench/patricia.elf` | FAIL |
| `mibench/rijndael.elf` | PASS |
| `mibench/sha.elf` | PASS |
| `mibench/stringsearch.elf` | PASS |
| `mibench/susan.elf` | FAIL |
| `mm.riscv` | PASS |
| `multiply.riscv` | PASS |
| `qsort.riscv` | PASS |
| `rsort.riscv` | PASS |
| `spmv.riscv` | PASS |
| `towers.riscv` | PASS |
| `vvadd.riscv` | PASS |

**Benchmark cases:** 46 | **Failed:** 9

## Failed Benchmarks (9)

- `coremark-pro/cjpeg.elf`
- `coremark-pro/core.elf`
- `embench/picojpeg.elf`
- `embench/sglib-combined.elf`
- `mibench/bitcount.elf`
- `mibench/blowfish.elf`
- `mibench/fft.elf`
- `mibench/patricia.elf`
- `mibench/susan.elf`

## Failed Block Tests (0)

None.
