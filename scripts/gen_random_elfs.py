#!/usr/bin/env python3
"""Fresh, uncached RISC-V random ELF generator (Custom OOO-Stress + AAPG).

Designed for Nova CI Sail co-simulation:
  - 100% self-contained: generates its own link.ld and bare-metal tohost harness
    (no external riscv-tests/env checkout needed).
  - Never cached: always generates brand-new assembly from --base-seed.
  - Generator 1 (Custom OOO-Stress, --count N):
      * mixed      : RV64GC + Zba/Zbb/Zbc/Zbs/Zicond + FP/FMADD + bounded loops
      * ooo_stress : 64B cacheline-straddling split loads/stores, aliasing pairs,
                     FENCE/FENCE.I, and fcsr/fflags hazards
      * atomic     : AMO (add/swap/xor/and/or) + LR/SC reservation races
      * trap       : ecall/ebreak/misaligned-load trap + compressed-aware mret
  - Generator 2 (AAPG, --aapg-count M --aapg-bin <path>):
      * RV64IMAFDC random programs via aapg (with RV64I/M/A/F/D/C weights)
"""

import argparse
import os
import random
import re
import shutil
import subprocess
import sys

LINK_LD = """OUTPUT_ARCH( "riscv" )
ENTRY(_start)

SECTIONS
{
  . = 0x80000000;
  .text.init : { *(.text.init) }
  . = ALIGN(0x1000);
  .tohost : { *(.tohost) }
  . = ALIGN(0x1000);
  .text : { *(.text) }
  . = ALIGN(0x1000);
  .data : { *(.data) }
  .bss : { *(.bss) }
  _end = .;
}
"""


def emit_header(out, seed: int, profile: str):
    out.append(f"# Auto-generated uncached random test: seed={seed} profile={profile}")
    out.append(".section .text.init")
    out.append(".globl _start")
    out.append("_start:")
    out.append("  # Enable F/D/V mstatus bits (FS=Dirty, VS=Dirty)")
    out.append("  li t0, (3 << 13) | (3 << 9)")
    out.append("  csrs mstatus, t0")
    out.append("  csrwi fcsr, 0")
    out.append("  # Setup scratch RAM base in s1 (aligned 4 KiB inside 0x80000000..0x807fffff)")
    out.append("  la s1, scratch_buf")
    out.append("  addi s2, s1, 0x000")
    out.append("  addi s3, s1, 0x03c")
    out.append("  addi s4, s1, 0x080")
    out.append("  addi s5, s1, 0x100")
    out.append("  # Seed FP registers with finite doubles")
    out.append("  la t0, fp_init")
    out.append("  fld f0, 0(t0)")
    out.append("  fld f1, 8(t0)")
    out.append("  fld f2, 16(t0)")
    out.append("  fld f3, 24(t0)")
    out.append("  fld f4, 32(t0)")
    out.append("  fld f5, 40(t0)")
    out.append("  fld f6, 0(t0)")
    out.append("  fld f7, 8(t0)")


def gen_body(rng: random.Random, profile: str, test_num: int):
    lines = []
    gprs = ["t1", "t2", "t3", "t4", "t5", "a0", "a1", "a2", "a3", "a4", "a5"]
    fprs = ["f0", "f1", "f2", "f3", "f4", "f5", "f6", "f7"]
    bases = ["s2", "s3", "s4", "s5"]

    for r in gprs:
        val = rng.randint(-2048, 2047)
        lines.append(f"  li {r}, {val}")
        if rng.random() < 0.35:
            sh = rng.randint(1, 48)
            lines.append(f"  slli {r}, {r}, {sh}")

    if profile == "trap":
        lines.append("  la t0, local_trap_vec")
        lines.append("  csrw mtvec, t0")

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
                    lines.append("  addi t0, s1, 3")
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
                if profile == "ooo_stress" and rng.random() < 0.45:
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

        skip_lbl = f"skip_{test_num}_{b}"
        lines.append("  andi t0, t1, 1")
        lines.append(f"  beqz t0, {skip_lbl}")
        lines.append("  addi t2, t2, 1")
        lines.append(f"{skip_lbl}:")
        lines.append("  addi t6, t6, -1")
        lines.append(f"  bgtz t6, {lbl}")
        lines.append(f"{done_lbl}:")

    return lines


def emit_footer(out, profile: str):
    out.append("  # Clean bare-metal exit via tohost = 1")
    out.append("  la t0, tohost")
    out.append("  li t1, 1")
    out.append("  sd t1, 0(t0)")
    out.append("9:")
    out.append("  j 9b")
    if profile == "trap":
        out.append("  .align 4")
        out.append("local_trap_vec:")
        out.append("  csrr t0, mepc")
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
    out.append("")
    out.append('.section .tohost, "aw", @progbits')
    out.append(".align 6")
    out.append(".globl tohost")
    out.append("tohost:")
    out.append("  .dword 0")
    out.append(".globl fromhost")
    out.append("fromhost:")
    out.append("  .dword 0")
    out.append("")
    out.append(".section .data")
    out.append(".align 12")
    out.append("scratch_buf:")
    out.append("  .zero 4096")
    out.append(".align 8")
    out.append("fp_init:")
    out.append("  .dword 0x3ff0000000000000")
    out.append("  .dword 0x4000000000000000")
    out.append("  .dword 0x4008000000000000")
    out.append("  .dword 0x3fe0000000000000")
    out.append("  .dword 0xc000000000000000")
    out.append("  .dword 0x3f80000000000000")


def check_elf_terminates(elf_path: str, sail_sim: str, sail_config: str, inst_limit: int = 50000) -> bool:
    if not sail_sim or not os.path.isfile(sail_sim):
        return True
    cmd = [sail_sim]
    if sail_config and os.path.isfile(sail_config):
        cmd.extend(["--config", sail_config])
    cmd.extend(["--inst-limit", str(inst_limit), elf_path])
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return False
    return res.returncode == 0 and "SUCCESS" in res.stdout


def gen_aapg_suite(
    out_dir: str,
    count: int,
    base_seed: int,
    gcc: str,
    aapg_bin: str,
    sail_sim: str = "",
    sail_config: str = "",
):
    work_dir = os.path.join(out_dir, "_aapg_work")
    if os.path.exists(work_dir):
        shutil.rmtree(work_dir)
    os.makedirs(work_dir, exist_ok=True)

    r = subprocess.run([aapg_bin, "setup", "--setup_dir", work_dir], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"::warning::aapg setup failed: {r.stderr}", file=sys.stderr)
        return 0

    # Configure AAPG for RV64IMAFDC (~600 instructions per program, M-mode, no spike-dasm needed)
    cfg_path = os.path.join(work_dir, "config.yaml")
    cfg = open(cfg_path).read()
    cfg = re.sub(r"total_instructions:\s*\d+", "total_instructions: 600", cfg)
    cfg = re.sub(r"backward-probability:\s*[0-9.]+", "backward-probability: 0.05", cfg)
    weights = {
        "rel_rv32i.ctrl": 4,
        "rel_rv32i.compute": 10,
        "rel_rv32i.data": 6,
        "rel_rv32i.fence": 1,
        "rel_rv64i.compute": 10,
        "rel_rv64i.data": 6,
        "rel_rv32m": 3,
        "rel_rv64m": 3,
        "rel_rv32a": 2,
        "rel_rv64a": 2,
        "rel_rv32f": 4,
        "rel_rv64f": 4,
        "rel_rv32d": 4,
        "rel_rv64d": 4,
        "rel_rvc.ctrl": 2,
        "rel_rvc.compute": 4,
        "rel_rvc.data": 3,
    }
    for k, v in weights.items():
        cfg = re.sub(rf"^(\s*{re.escape(k)}:\s*)\d+", rf"\g<1>{v}", cfg, flags=re.M)
    open(cfg_path, "w").write(cfg)

    # Sail 0.16 HTIF requires a 64-bit store (sd) to tohost to halt; patch crt.S accordingly.
    crt_path = os.path.join(work_dir, "common", "crt.S")
    if os.path.isfile(crt_path):
        crt = open(crt_path).read()
        crt = re.sub(r"\bsw\s+(\w+),\s*tohost,\s*(\w+)", r"sd \1, tohost, \2", crt)
        open(crt_path, "w").write(crt)

    built = 0
    rejected_nonterm = 0
    max_attempts = max(count * 4, count + 10)
    for attempt in range(max_attempts):
        if built >= count:
            break
        seed = base_seed + 5000 + attempt
        stem = f"aapg_rv64gc_s{seed}"
        g = subprocess.run(
            [
                aapg_bin,
                "gen",
                "--setup_dir", work_dir,
                "--output_dir", os.path.join(work_dir, "asm"),
                "--config_file", cfg_path,
                "--asm_name", stem,
                "--seed", str(seed),
                "--arch", "rv64",
            ],
            capture_output=True,
            text=True,
        )
        asm_src = os.path.join(work_dir, "asm", f"{stem}.S")
        ld_src = os.path.join(work_dir, "asm", f"{stem}.ld")
        if g.returncode != 0 or not os.path.isfile(asm_src) or not os.path.isfile(ld_src):
            continue
        asm_txt = open(asm_src).read()
        asm_txt = re.sub(r"\bsw\s+(\w+),\s*tohost,\s*(\w+)", r"sd \1, tohost, \2", asm_txt)
        open(asm_src, "w").write(asm_txt)
        elf_out = os.path.join(out_dir, f"{stem}.elf")
        cmd = [
            gcc,
            "-march=rv64gc",
            "-mabi=lp64d",
            "-mcmodel=medany",
            "-static",
            "-nostdlib",
            "-nostartfiles",
            "-I", os.path.join(work_dir, "common"),
            asm_src,
            os.path.join(work_dir, "common", "crt.S"),
            "-T", ld_src,
            "-o", elf_out,
        ]
        c = subprocess.run(cmd, capture_output=True, text=True)
        if c.returncode == 0:
            if check_elf_terminates(elf_out, sail_sim, sail_config, inst_limit=50000):
                shutil.copy2(asm_src, os.path.join(out_dir, f"{stem}.S"))
                built += 1
            else:
                rejected_nonterm += 1
                if os.path.exists(elf_out):
                    os.remove(elf_out)
        elif os.path.exists(elf_out):
            os.remove(elf_out)

    if rejected_nonterm:
        print(f"AAPG pre-filter rejected {rejected_nonterm} non-terminating/slow seed(s)")
    shutil.rmtree(work_dir, ignore_errors=True)
    return built


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--count", type=int, default=60)
    ap.add_argument("--aapg-count", type=int, default=0)
    ap.add_argument("--aapg-bin", default="")
    ap.add_argument("--base-seed", type=int, required=True)
    ap.add_argument("--gcc", default="riscv64-unknown-elf-gcc")
    ap.add_argument("--sail-sim", default="")
    ap.add_argument("--sail-config", default="")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    link_ld = os.path.join(args.out_dir, "_link.ld")
    with open(link_ld, "w") as f:
        f.write(LINK_LD)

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
            f"-T{link_ld}",
            src_path,
            "-o",
            elf_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and check_elf_terminates(elf_path, args.sail_sim, args.sail_config, inst_limit=50000):
            built += 1
        else:
            failed_compile += 1
            if failed_compile <= 3:
                print(f"Compile skip {stem}: {res.stderr.strip()}", file=sys.stderr)
            if os.path.exists(elf_path):
                os.remove(elf_path)

    aapg_built = 0
    if args.aapg_count > 0 and args.aapg_bin and os.path.isfile(args.aapg_bin):
        aapg_built = gen_aapg_suite(
            args.out_dir,
            args.aapg_count,
            args.base_seed,
            args.gcc,
            args.aapg_bin,
            args.sail_sim,
            args.sail_config,
        )

    print(
        f"Generated {built}/{args.count} custom OOO ELFs (skip={failed_compile}) + "
        f"{aapg_built}/{args.aapg_count} AAPG ELFs (base_seed={args.base_seed})"
    )
    if built + aapg_built == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
