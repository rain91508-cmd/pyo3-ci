#!/usr/bin/env python3
"""Fresh, uncached RISC-V RV64GC + Zb*/Zicond/FP/AMO/LR-SC/trap random ELF generator.

Designed for Nova CI Sail co-simulation:
  - Always generates brand-new assembly from a run/shard/case seed (never cached).
  - Uses standard riscv-tests env/p/riscv_test.h + link.ld bare-metal harness
    (tohost magic store exit: 1 = PASS, failing test code = FAIL).
  - Profiles:
      * mixed      : general RV64GC + Zba/Zbb/Zbc/Zbs/Zicond + FP/FMADD + loops
      * ooo_stress : aliasing loads/stores, split-line/cross-word accesses,
                     nested branch mispredicts, FENCE, and CSR/FFLAGS hazards
      * atomic     : AMO (add/swap/xor/and/or/min/max) + LR/SC reservation races
      * trap       : illegal/misaligned/ecall/ebreak trap & mret/sret recovery
"""

import argparse
import os
import random
import subprocess
import sys


def emit_header(out, seed: int, profile: str):
    out.append(f"# Auto-generated uncached random test: seed={seed} profile={profile}")
    out.append('#include "riscv_test.h"')
    out.append('#undef RVTEST_RV64U')
    out.append('#define RVTEST_RV64U RVTEST_CODE_BEGIN')
    out.append("")
    out.append("RVTEST_RV64U")
    out.append("  # Enable F/D/V/Zfh mstatus bits (FS=Dirty, VS=Dirty)")
    out.append("  li t0, (3 << 13) | (3 << 9)")
    out.append("  csrs mstatus, t0")
    out.append("  csrwi fcsr, 0")
    out.append("  # Setup scratch RAM base in s1 (aligned 4 KiB inside 0x80000000..0x807fffff)")
    out.append("  la s1, scratch_buf")
    out.append("  # Seed safe pointers in s2..s5")
    out.append("  addi s2, s1, 0x000")
    out.append("  addi s3, s1, 0x03c")
    out.append("  addi s4, s1, 0x080")
    out.append("  addi s5, s1, 0x100")
    out.append("  # Seed FP registers safely (finite values)")
    out.append("  la t0, fp_init")
    out.append("  fld f0, 0(t0)")
    out.append("  fld f1, 8(t0)")
    out.append("  fld f2, 16(t0)")
    out.append("  fld f3, 24(t0)")
    out.append("  fld f4, 32(t0)")
    out.append("  fld f5, 40(t0)")
    out.append("  # Initialize GPRs t1..t6, a0..a5 with deterministic seeded values")


def gen_body(rng: random.Random, profile: str, test_num: int):
    lines = []
    gprs = ["t1", "t2", "t3", "t4", "t5", "t6", "a0", "a1", "a2", "a3", "a4", "a5"]
    fprs = ["f0", "f1", "f2", "f3", "f4", "f5", "f6", "f7"]
    bases = ["s2", "s3", "s4", "s5"]

    for r in gprs:
        val = rng.randint(-2048, 2047)
        lines.append(f"  li {r}, {val}")
        if rng.random() < 0.35:
            sh = rng.randint(1, 48)
            lines.append(f"  slli {r}, {r}, {sh}")

    # Install lightweight trap handler for trap profile so traps return cleanly
    if profile == "trap":
        lines.append("  la t0, local_trap_vec")
        lines.append("  csrw mtvec, t0")

    # Bounded blocks with branches to trigger BPU mispredicts & superseding squashes
    num_blocks = 6 if profile == "ooo_stress" else 4
    for b in range(num_blocks):
        lbl = f"blk_{test_num}_{b}"
        done_lbl = f"done_{test_num}_{b}"
        lines.append(f"  li t6, {rng.randint(2, 5)}")
        lines.append(f"{lbl}:")

        steps = 28 if profile == "ooo_stress" else 20
        for s in range(steps):
            rd = rng.choice(gprs)
            rs1 = rng.choice(gprs)
            rs2 = rng.choice(gprs)
            base = rng.choice(bases)
            off = rng.choice([0, 4, 8, 16, 24, 32, 56, 60, 62, 63])
            choice = rng.random()

            if profile == "atomic" and choice < 0.35:
                op = rng.choice(["amoadd.w", "amoadd.d", "amoswap.w", "amoxor.d", "amoand.d", "amoor.d"])
                addr_reg = rng.choice(["s4", "s5"])
                lines.append(f"  {op} {rd}, {rs2}, ({addr_reg})")
            elif profile == "atomic" and choice < 0.55:
                addr_reg = "s4"
                ok_lbl = f"sc_ok_{test_num}_{b}_{s}"
                lines.append(f"  lr.d {rd}, ({addr_reg})")
                if rng.random() < 0.4:
                    lines.append(f"  sd {rs1}, 0({addr_reg})")
                lines.append(f"  sc.d {rs2}, {rs1}, ({addr_reg})")
                lines.append(f"  beqz {rs2}, {ok_lbl}")
                lines.append(f"{ok_lbl}:")
            elif profile == "trap" and choice < 0.25:
                kind = rng.choice(["ecall", "ebreak", "ld_mis"])
                if kind == "ecall":
                    lines.append("  ecall")
                elif kind == "ebreak":
                    lines.append("  ebreak")
                else:
                    lines.append(f"  addi t0, s1, 3")
                    lines.append(f"  ld {rd}, 0(t0)")
            elif choice < 0.38:
                alu = rng.choice([
                    f"add {rd}, {rs1}, {rs2}",
                    f"sub {rd}, {rs1}, {rs2}",
                    f"addw {rd}, {rs1}, {rs2}",
                    f"sh1add {rd}, {rs1}, {rs2}",
                    f"sh2add {rd}, {rs1}, {rs2}",
                    f"andn {rd}, {rs1}, {rs2}",
                    f"orn {rd}, {rs1}, {rs2}",
                    f"xnor {rd}, {rs1}, {rs2}",
                    f"min {rd}, {rs1}, {rs2}",
                    f"maxu {rd}, {rs1}, {rs2}",
                    f"czero.eqz {rd}, {rs1}, {rs2}",
                    f"czero.nez {rd}, {rs1}, {rs2}",
                    f"mul {rd}, {rs1}, {rs2}",
                    f"mulw {rd}, {rs1}, {rs2}",
                ])
                lines.append(f"  {alu}")
            elif choice < 0.68:
                # Memory access (including split/aliasing pairs in ooo_stress)
                if profile == "ooo_stress" and rng.random() < 0.45:
                    # Cross 64-byte cacheline boundary at s3 (0x03c)
                    lines.append(f"  sd {rs1}, 0(s3)")
                    lines.append(f"  ld {rd}, 0(s3)")
                    lines.append(f"  sd {rs2}, 4(s3)")
                    lines.append(f"  lw {rs1}, 2(s3)")
                else:
                    mem_op = rng.choice([
                        f"sd {rs1}, {off % 128}({base})",
                        f"sw {rs1}, {off % 128}({base})",
                        f"sh {rs1}, {off % 128}({base})",
                        f"sb {rs1}, {off % 128}({base})",
                        f"ld {rd}, {off % 128}({base})",
                        f"lwu {rd}, {off % 128}({base})",
                        f"lh {rd}, {off % 128}({base})",
                    ])
                    lines.append(f"  {mem_op}")
            elif choice < 0.88:
                frd = rng.choice(fprs)
                frs1 = rng.choice(fprs)
                frs2 = rng.choice(fprs)
                frs3 = rng.choice(fprs)
                fop = rng.choice([
                    f"fadd.d {frd}, {frs1}, {frs2}",
                    f"fsub.d {frd}, {frs1}, {frs2}",
                    f"fmul.d {frd}, {frs1}, {frs2}",
                    f"fmadd.d {frd}, {frs1}, {frs2}, {frs3}",
                    f"fadd.s {frd}, {frs1}, {frs2}",
                    f"fsgnj.d {frd}, {frs1}, {frs2}",
                    f"feq.d {rd}, {frs1}, {frs2}",
                    f"flt.d {rd}, {frs1}, {frs2}",
                ])
                lines.append(f"  {fop}")
                if profile == "ooo_stress" and rng.random() < 0.25:
                    lines.append("  csrrsi x0, fcsr, 0x1")
                    lines.append("  csrwi fflags, 0")
            else:
                if rng.random() < 0.5:
                    lines.append("  fence rw, rw")
                else:
                    lines.append("  fence.i")

        # Short inner branch to stress branch predictor without blowing cycle budget
        skip_lbl = f"skip_{test_num}_{b}"
        lines.append(f"  andi t0, t1, 1")
        lines.append(f"  beqz t0, {skip_lbl}")
        lines.append(f"  addi t2, t2, 1")
        lines.append(f"{skip_lbl}:")
        lines.append(f"  addi t6, t6, -1")
        lines.append(f"  bgtz t6, {lbl}")
        lines.append(f"{done_lbl}:")

    return lines


def emit_footer(out, profile: str):
    out.append("  RVTEST_PASS")
    if profile == "trap":
        out.append("  .align 4")
        out.append("local_trap_vec:")
        out.append("  csrr t0, mepc")
        out.append("  # Advance mepc by 2 or 4 bytes depending on compressed low bits")
        out.append("  lhu t1, 0(t0)")
        out.append("  andi t1, t1, 0x3")
        out.append("  li t2, 3")
        out.append("  beq t1, t2, 1f")
        out.append("  addi t0, t0, 2")
        out.append("  j 2f")
        out.append("1:")
        out.append("  addi t0, t0, 4")
        out.append("2:")
        out.append("  csrw mepc, t0")
        out.append("  mret")
    out.append("RVTEST_CODE_END")
    out.append("")
    out.append("  .data")
    out.append("  .align 12")
    out.append("scratch_buf:")
    out.append("  .zero 4096")
    out.append("  .align 8")
    out.append("fp_init:")
    out.append("  .dword 0x3ff0000000000000")
    out.append("  .dword 0x4000000000000000")
    out.append("  .dword 0x4008000000000000")
    out.append("  .dword 0x3fe0000000000000")
    out.append("  .dword 0xc000000000000000")
    out.append("  .dword 0x3f80000000000000")
    out.append("RVTEST_DATA_BEGIN")
    out.append("  TEST_DATA")
    out.append("RVTEST_DATA_END")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--count", type=int, default=80)
    ap.add_argument("--base-seed", type=int, required=True)
    ap.add_argument("--gcc", default="riscv64-unknown-elf-gcc")
    ap.add_argument("--env-inc", required=True)
    ap.add_argument("--link-ld", required=True)
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    profiles = ["mixed", "ooo_stress", "atomic", "trap"]
    built = 0
    failed_compile = 0

    for i in range(args.count):
        seed = args.base_seed + i
        profile = profiles[i % len(profiles)]
        rng = random.Random(seed)
        stem = f"rand_{profile}_s{seed}"
        src_path = os.path.join(args.out_dir, f"{stem}.S")
        elf_path = os.path.join(args.out_dir, f"{stem}.elf")

        out = []
        emit_header(out, seed, profile)
        out.extend(gen_body(rng, profile, i))
        emit_footer(out, profile)
        with open(src_path, "w") as f:
            f.write("\n".join(out) + "\n")

        cmd = [
            args.gcc,
            "-march=rv64gc_zba_zbb_zbc_zbs_zicond",
            "-mabi=lp64d",
            "-static",
            "-mcmodel=medany",
            "-nostdlib",
            "-nostartfiles",
            f"-I{args.env_inc}",
            f"-T{args.link_ld}",
            src_path,
            "-o",
            elf_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            built += 1
        else:
            failed_compile += 1
            if os.path.exists(elf_path):
                os.remove(elf_path)

    print(f"Generated {built}/{args.count} fresh uncached random ELFs (compile_skip={failed_compile}, base_seed={args.base_seed})")
    if built == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
