#!/usr/bin/env python3
"""Fresh, uncached RISC-V random ELF generator (Custom OOO-Stress + RVV + AAPG).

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
      * vec        : RV64GCV arithmetic/fixed-point/FP/mask/perm/reduction/
                     widening/narrowing + RVV LSU (unit-stride, masked, strided,
                     indexed unordered/ordered, whole-reg, mask, STLF, vl=0)
                     across SEW=8..64 and LMUL=1/2/4 interleaved with OOO branches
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

REG_MAP = {
    "zero": 0, "x0": 0, "ra": 1, "x1": 1, "sp": 2, "x2": 2, "gp": 3, "x3": 3,
    "tp": 4, "x4": 4, "t0": 5, "x5": 5, "t1": 6, "x6": 6, "t2": 7, "x7": 7,
    "s0": 8, "fp": 8, "x8": 8, "s1": 9, "x9": 9, "a0": 10, "x10": 10, "a1": 11,
    "x11": 11, "a2": 12, "x12": 12, "a3": 13, "x13": 13, "a4": 14, "x14": 14,
    "a5": 15, "x15": 15, "a6": 16, "x16": 16, "a7": 17, "x17": 17, "s2": 18,
    "x18": 18, "s3": 19, "x19": 19, "s4": 20, "x20": 20, "s5": 21, "x21": 21,
    "s6": 22, "x22": 22, "s7": 23, "x23": 23, "s8": 24, "x24": 24, "s9": 25,
    "x25": 25, "s10": 26, "x26": 26, "s11": 27, "x27": 27, "t3": 28, "x28": 28,
    "t4": 29, "x29": 29, "t5": 30, "x30": 30, "t6": 31, "x31": 31,
}


def encode_czero_fallback(asm_text: str) -> str:
    def _enc(m):
        op, rd, rs1, rs2 = m.group(1), REG_MAP[m.group(2)], REG_MAP[m.group(3)], REG_MAP[m.group(4)]
        funct3 = 5 if op == "czero.eqz" else 7
        word = (0x07 << 25) | (rs2 << 20) | (rs1 << 15) | (funct3 << 12) | (rd << 7) | 0x33
        return f"  .word 0x{word:08x} # {op} {m.group(2)}, {m.group(3)}, {m.group(4)}"
    return re.sub(r"^\s*(czero\.(?:eqz|nez))\s+(\w+),\s*(\w+),\s*(\w+)", _enc, asm_text, flags=re.M)


def detect_march(gcc: str) -> tuple[str, bool]:
    full = "rv64gcv_zba_zbb_zbc_zbs_zicond"
    r = subprocess.run(
        [gcc, f"-march={full}", "-mabi=lp64d", "-x", "assembler", "-c", "/dev/null", "-o", "/dev/null"],
        capture_output=True,
        text=True,
    )
    if r.returncode == 0:
        return full, True
    return "rv64gcv_zba_zbb_zbc_zbs", False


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
    out.append("  # Seed FP registers with finite doubles (f0..f3) and finite floats (f4..f7)")
    out.append("  la t0, fp_init")
    out.append("  fld f0, 0(t0)")
    out.append("  fld f1, 8(t0)")
    out.append("  fld f2, 16(t0)")
    out.append("  fld f3, 24(t0)")
    if profile == "vec":
        out.append("  fcvt.s.d f4, f0")
        out.append("  fcvt.s.d f5, f1")
        out.append("  fcvt.s.d f6, f2")
        out.append("  fcvt.s.d f7, f3")
    else:
        out.append("  fld f4, 32(t0)")
        out.append("  fld f5, 40(t0)")
        out.append("  fld f6, 0(t0)")
        out.append("  fld f7, 8(t0)")


def gen_vec_body(rng: random.Random, test_num: int):
    """Generate RV64GCV arithmetic/FP/mask/perm/reduction/widening + RVV LSU."""
    lines = []
    gprs = ["t1", "t2", "t3", "t4", "t5", "a0", "a1", "a2", "a3", "a4", "a5"]
    # Aligned to 4 so valid for m1, m2, m4 and widening (2*LMUL for m1/m2); never overlaps v0..v3.
    vregs = ["v4", "v8", "v12", "v16", "v20", "v24", "v28"]
    mregs = ["v0", "v1", "v2", "v3"]
    fprs_d = ["f0", "f1", "f2", "f3"]
    fprs_s = ["f4", "f5", "f6", "f7"]

    for r in gprs:
        val = rng.randint(-128, 127)
        lines.append(f"  li {r}, {val}")

    # Seed vector CSRs and initial vector/mask registers (VLEN=128)
    lines.append("  csrwi vxsat, 0")
    lines.append("  csrwi vxrm, 0")
    lines.append("  vsetivli x0, 16, e8, m1, ta, ma")
    mask_seed = rng.randint(1, 0xFFFF)
    lines.append(f"  li t0, {mask_seed}")
    lines.append("  vmv.s.x v0, t0")
    lines.append("  vmv.s.x v1, t1")
    lines.append("  vmv.s.x v2, t2")
    lines.append("  vmv.s.x v3, t3")

    configs = [
        (8, 1, "e8", "m1"),
        (8, 2, "e8", "m2"),
        (16, 1, "e16", "m1"),
        (16, 2, "e16", "m2"),
        (32, 1, "e32", "m1"),
        (32, 2, "e32", "m2"),
        (32, 4, "e32", "m4"),
        (64, 1, "e64", "m1"),
        (64, 2, "e64", "m2"),
    ]

    num_blocks = 4
    for b in range(num_blocks):
        sew, lmul, sew_s, lmul_s = rng.choice(configs)
        vlmax = (128 // sew) * lmul
        vl = rng.choice([1, max(1, vlmax // 2), vlmax])
        ta = rng.choice(["ta", "tu"])
        ma = rng.choice(["ma", "mu"])
        use_fp = sew in (32, 64) and rng.random() < 0.45

        lbl = f"vblk_{test_num}_{b}"
        skip_lbl = f"vskip_{test_num}_{b}"

        # Set vtype / vl (mix vsetivli and vsetvli)
        if vl <= 31 and rng.random() < 0.65:
            lines.append(f"  vsetivli t0, {vl}, {sew_s}, {lmul_s}, {ta}, {ma}")
        else:
            lines.append(f"  li t0, {vl}")
            lines.append(f"  vsetvli t0, t0, {sew_s}, {lmul_s}, {ta}, {ma}")

        # Seed all active vector groups cleanly for this SEW/LMUL
        for vr in vregs:
            if use_fp:
                fsrc = rng.choice(fprs_s if sew == 32 else fprs_d)
                lines.append(f"  vfmv.v.f {vr}, {fsrc}")
            else:
                gsrc = rng.choice(gprs)
                lines.append(f"  vmv.v.x {vr}, {gsrc}")

        lines.append(f"  li t6, {rng.randint(2, 4)}")
        lines.append(f"{lbl}:")

        for _ in range(18):
            vd = rng.choice(vregs)
            vs2 = rng.choice(vregs)
            vs1 = rng.choice(vregs)
            rs1 = rng.choice(gprs)
            rd = rng.choice(gprs)
            imm5 = rng.randint(-16, 15)
            uimm5 = rng.randint(0, 15)
            msk = ", v0.t" if rng.random() < 0.30 else ""
            choice = rng.random()

            if choice < 0.22:
                # RVV LSU (unit-stride, masked, strided, indexed, whole-reg, mask, STLF, vl=0)
                vbases = ["s2", "s4", "s5"] if sew == 64 else ["s2", "s3", "s4", "s5"]
                vbase = rng.choice(vbases)
                vbase_aligned = rng.choice(["s2", "s4", "s5"])
                lsu_kind = rng.random()
                if lsu_kind < 0.28:
                    if rng.random() < 0.5:
                        lines.append(f"  vle{sew}.v {vd}, ({vbase}){msk}")
                    else:
                        lines.append(f"  vse{sew}.v {vs2}, ({vbase}){msk}")
                elif lsu_kind < 0.44:
                    # Aliasing store-to-load pair on the same base
                    lines.append(f"  vse{sew}.v {vs2}, ({vbase})")
                    lines.append(f"  vle{sew}.v {vd}, ({vbase}){msk}")
                elif lsu_kind < 0.62:
                    # Strided load/store (naturally aligned stride within 4 KiB scratch_buf)
                    stride = rng.choice([8, 16, 24, 32])
                    lines.append(f"  li t0, {stride}")
                    if rng.random() < 0.5:
                        lines.append(f"  vlse{sew}.v {vd}, ({vbase}), t0{msk}")
                    else:
                        lines.append(f"  vsse{sew}.v {vs2}, ({vbase}), t0{msk}")
                elif lsu_kind < 0.80:
                    # Indexed unordered/ordered load/store with naturally aligned offsets in [0, 124]
                    idx_others = [v for v in vregs if v != vd]
                    v_idx = rng.choice(idx_others)
                    idx_sh = 2 if sew == 8 else 3
                    lines.append(f"  vid.v {v_idx}")
                    lines.append(f"  vsll.vi {v_idx}, {v_idx}, {idx_sh}")
                    iop = rng.choice([
                        f"vluxei{sew}.v {vd}, ({vbase_aligned}), {v_idx}{msk}",
                        f"vloxei{sew}.v {vd}, ({vbase_aligned}), {v_idx}{msk}",
                        f"vsuxei{sew}.v {vs2}, ({vbase_aligned}), {v_idx}{msk}",
                        f"vsoxei{sew}.v {vs2}, ({vbase_aligned}), {v_idx}{msk}",
                    ])
                    lines.append(f"  {iop}")
                elif lsu_kind < 0.90:
                    # Whole-register load/store (all vregs are 4-aligned)
                    wop = rng.choice([
                        f"vl1re{sew}.v {vd}, ({vbase_aligned})",
                        f"vl2re{sew}.v {vd}, ({vbase_aligned})",
                        f"vs1r.v {vs2}, ({vbase_aligned})",
                        f"vs2r.v {vs2}, ({vbase_aligned})",
                    ])
                    lines.append(f"  {wop}")
                elif lsu_kind < 0.96:
                    # Mask load/store (keep v0 intact for masked ops)
                    if rng.random() < 0.5:
                        md = rng.choice(["v1", "v2", "v3"])
                        lines.append(f"  vlm.v {md}, ({vbase_aligned})")
                    else:
                        ms = rng.choice(mregs)
                        lines.append(f"  vsm.v {ms}, ({vbase_aligned})")
                else:
                    # Zero-participation (vl = 0) vector load/store + restore vl
                    lines.append(f"  vsetivli t0, 0, {sew_s}, {lmul_s}, {ta}, {ma}")
                    lines.append(f"  vle{sew}.v {vd}, ({vbase_aligned}){msk}")
                    lines.append(f"  vse{sew}.v {vs2}, ({vbase_aligned}){msk}")
                    if vl <= 31:
                        lines.append(f"  vsetivli t0, {vl}, {sew_s}, {lmul_s}, {ta}, {ma}")
                    else:
                        lines.append(f"  li t0, {vl}")
                        lines.append(f"  vsetvli t0, t0, {sew_s}, {lmul_s}, {ta}, {ma}")
            elif use_fp and choice < 0.65:
                fsrc = rng.choice(fprs_s if sew == 32 else fprs_d)
                fop_kind = rng.random()
                if fop_kind < 0.65:
                    op = rng.choice([
                        f"vfadd.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfsub.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfmul.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfmin.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfmax.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfsgnj.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfsgnjn.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfsgnjx.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vfmacc.vv {vd}, {vs1}, {vs2}{msk}",
                        f"vfnmacc.vv {vd}, {vs1}, {vs2}{msk}",
                        f"vfadd.vf {vd}, {vs2}, {fsrc}{msk}",
                        f"vfmul.vf {vd}, {vs2}, {fsrc}{msk}",
                        f"vfmerge.vfm {vd}, {vs2}, {fsrc}, v0",
                    ])
                    lines.append(f"  {op}")
                elif fop_kind < 0.85:
                    red = rng.choice(["vfredosum.vs", "vfredusum.vs", "vfredmax.vs", "vfredmin.vs"])
                    lines.append(f"  {red} {vd}, {vs2}, {vs1}{msk}")
                else:
                    md = rng.choice(["v1", "v2", "v3"])
                    cmp = rng.choice(["vmfeq.vv", "vmfne.vv", "vmflt.vv", "vmfle.vv"])
                    lines.append(f"  {cmp} {md}, {vs2}, {vs1}")
            elif choice < 0.52:
                op = rng.choice([
                    f"vadd.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vadd.vx {vd}, {vs2}, {rs1}{msk}",
                    f"vadd.vi {vd}, {vs2}, {imm5}{msk}",
                    f"vsub.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vsub.vx {vd}, {vs2}, {rs1}{msk}",
                    f"vrsub.vi {vd}, {vs2}, {imm5}{msk}",
                    f"vand.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vor.vx {vd}, {vs2}, {rs1}{msk}",
                    f"vxor.vi {vd}, {vs2}, {imm5}{msk}",
                    f"vsll.vi {vd}, {vs2}, {uimm5}{msk}",
                    f"vsrl.vi {vd}, {vs2}, {uimm5}{msk}",
                    f"vsra.vi {vd}, {vs2}, {uimm5}{msk}",
                    f"vmin.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vmaxu.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vmul.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vmulh.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vmacc.vv {vd}, {vs1}, {vs2}{msk}",
                    f"vnmsac.vv {vd}, {vs1}, {vs2}{msk}",
                    f"vmerge.vvm {vd}, {vs2}, {vs1}, v0",
                ])
                lines.append(f"  {op}")
            elif choice < 0.68:
                # Fixed-point / saturating + vxrm/vxsat CSR interaction
                op = rng.choice([
                    f"vsaddu.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vsadd.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vssubu.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vssub.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vaaddu.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vaadd.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vasub.vv {vd}, {vs2}, {vs1}{msk}",
                    f"vssrl.vi {vd}, {vs2}, {rng.randint(0, 7)}{msk}",
                    f"vssra.vi {vd}, {vs2}, {rng.randint(0, 7)}{msk}",
                ])
                lines.append(f"  {op}")
                if rng.random() < 0.25:
                    lines.append(f"  csrr {rd}, vxsat")
                    lines.append("  csrwi vxsat, 0")
                    lines.append(f"  csrwi vxrm, {rng.randint(0, 3)}")
            elif choice < 0.80:
                # Mask & compare & reduction ops
                sub = rng.random()
                if sub < 0.35:
                    md = rng.choice(["v1", "v2", "v3"])
                    cmp = rng.choice(["vmseq.vv", "vmsne.vv", "vmslt.vv", "vmsltu.vv", "vmsle.vv"])
                    lines.append(f"  {cmp} {md}, {vs2}, {vs1}")
                elif sub < 0.60:
                    md = rng.choice(mregs)
                    ms1 = rng.choice(mregs)
                    ms2 = rng.choice(mregs)
                    mop = rng.choice(["vmand.mm", "vmor.mm", "vmxor.mm", "vmnand.mm", "vmandn.mm"])
                    lines.append(f"  {mop} {md}, {ms2}, {ms1}")
                elif sub < 0.75:
                    ms = rng.choice(mregs)
                    lines.append(f"  {rng.choice(['vcpop.m', 'vfirst.m'])} {rd}, {ms}")
                else:
                    red = rng.choice(["vredsum.vs", "vredand.vs", "vredor.vs", "vredxor.vs", "vredmax.vs", "vredminu.vs"])
                    lines.append(f"  {red} {vd}, {vs2}, {vs1}{msk}")
            elif choice < 0.91 and sew in (8, 16, 32) and lmul in (1, 2):
                # Widening / narrowing (all vregs are 4-aligned; enforce vd != vs1 and vd != vs2)
                others = [v for v in vregs if v != vd]
                w_vs2 = rng.choice(others)
                w_vs1 = rng.choice(others)
                if rng.random() < 0.6:
                    wop = rng.choice(["vwadd.vv", "vwaddu.vv", "vwsub.vv", "vwmul.vv", "vwmulu.vv", "vwmacc.vv"])
                    lines.append(f"  {wop} {vd}, {w_vs2}, {w_vs1}{msk}")
                else:
                    nop = rng.choice(["vnsrl.wi", "vnsra.wi", "vnclip.wi", "vnclipu.wi"])
                    lines.append(f"  {nop} {vd}, {w_vs2}, {rng.randint(0, 7)}{msk}")
            else:
                # Permutations (LMUL==1) & scalar moves (enforce vd != vs2 for slideup / gather)
                others = [v for v in vregs if v != vd]
                p_vs2 = rng.choice(others)
                p_vs1 = rng.choice(others)
                if lmul == 1:
                    pop = rng.choice([
                        f"vslideup.vi {vd}, {p_vs2}, {rng.randint(1, 3)}{msk}",
                        f"vslidedown.vi {vd}, {p_vs2}, {rng.randint(1, 3)}{msk}",
                        f"vslide1up.vx {vd}, {p_vs2}, {rs1}{msk}",
                        f"vslide1down.vx {vd}, {p_vs2}, {rs1}{msk}",
                        f"vrgather.vi {vd}, {p_vs2}, {rng.randint(0, 3)}{msk}",
                        f"vrgather.vv {vd}, {p_vs2}, {p_vs1}{msk}",
                        f"vmv.x.s {rd}, {vs2}",
                        f"vmv.s.x {vd}, {rs1}",
                    ])
                else:
                    pop = rng.choice([
                        f"vmv.x.s {rd}, {vs2}",
                        f"vmv.s.x {vd}, {rs1}",
                        f"vadd.vv {vd}, {vs2}, {vs1}{msk}",
                        f"vxor.vv {vd}, {vs2}, {vs1}{msk}",
                    ])
                lines.append(f"  {pop}")

        # Interleave a data-dependent scalar branch to exercise OOO squash around vector uops
        lines.append("  andi t0, t1, 1")
        lines.append(f"  beqz t0, {skip_lbl}")
        lines.append("  addi t2, t2, 1")
        lines.append(f"{skip_lbl}:")
        lines.append("  addi t6, t6, -1")
        lines.append(f"  bgtz t6, {lbl}")

    return lines


def gen_body(rng: random.Random, profile: str, test_num: int):
    if profile == "vec":
        return gen_vec_body(rng, test_num)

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
    max_attempts_override: int = 0,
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
    cfg = re.sub(r"backward-probability:\s*[0-9.]+", "backward-probability: 0.03", cfg)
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
    max_attempts = max_attempts_override if max_attempts_override > 0 else max(count * 12, count + 40)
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
        # Clamp reserved fcsr.FRM values (5..7) to valid 0..4 so Sail 0.16 does not abort on dyn FP ops.
        asm_txt = re.sub(
            r"\b(fsrmi\s+\w+,\s*|csrrwi\s+\w+,\s*frm,\s*|csrwi\s+frm,\s*)([567])\b",
            lambda m: f"{m.group(1)}{int(m.group(2)) % 5}",
            asm_txt,
        )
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
        print(f"AAPG pre-filter rejected {rejected_nonterm} non-terminating/slow seed(s) across {attempt + 1} attempts")
    shutil.rmtree(work_dir, ignore_errors=True)
    return built


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--count", type=int, default=60)
    ap.add_argument("--aapg-count", type=int, default=0)
    ap.add_argument("--aapg-max-attempts", type=int, default=0)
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

    march, has_zicond = detect_march(args.gcc)
    profiles = ["mixed", "ooo_stress", "atomic", "trap", "vec"]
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
        asm_text = "\n".join(out) + "\n"
        if not has_zicond:
            asm_text = encode_czero_fallback(asm_text)
        with open(src_path, "w") as f:
            f.write(asm_text)

        cmd = [
            args.gcc,
            f"-march={march}",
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
            if failed_compile <= 5:
                print(f"Compile/Sail skip {stem}: {res.stderr.strip()}", file=sys.stderr)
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
            args.aapg_max_attempts,
        )

    print(
        f"Generated {built}/{args.count} custom OOO+RVV ELFs (skip={failed_compile}, march={march}) + "
        f"{aapg_built}/{args.aapg_count} AAPG ELFs (base_seed={args.base_seed})"
    )
    if built + aapg_built == 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
