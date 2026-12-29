"""Regression tests for the Nova workflow's real report aggregation step."""
import csv
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/nova-ci.yaml"
HEADER = ["status", "case", "source", "cycles", "instructions", "ipc"]


def run_summary(root, **overrides):
    # Execute the same Python heredoc used in the GitHub Actions summary step;
    # no separate implementation or PyYAML dependency is needed here.
    step = WORKFLOW.read_text().split("- name: Summarize results & enforce gate", 1)[1]
    code = step.split("python3 - <<'PY'\n", 1)[1].split("\n                  PY\n", 1)[0]
    env = dict(os.environ, GITHUB_STEP_SUMMARY=str(root / "step-summary.md"),
               BUILD_RES="success", NOVA_SHA="fixture",
               RUN_ISA="false", RUN_ACT4="false", RUN_BENCH="false",
               RUN_RANDOM="false", RUN_BLOCK="false")
    env.update(overrides)
    return subprocess.run([sys.executable, "-c", textwrap.dedent(code)],
                          cwd=root, env=env, capture_output=True, text=True)


def artifact(root, name, rows, logs, meta_name=None, meta_text=None):
    path = root / "all-results" / name
    path.mkdir(parents=True)
    (path / "rows.tsv").write_text(rows)
    for case, log in logs.items():
        (path / (case.replace("/", "_") + ".log")).write_text(log)
    if meta_name:
        (path / meta_name).write_text(meta_text)


class NovaReportTest(unittest.TestCase):
    def test_all_elf_sources_and_unavailable_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            artifact(root, "isa-1",
                     "PASS\trv64ui-p-add\tshard-1\n",
                     {"rv64ui-p-add":
                      "nova sail-cosim: verdict=Green commits=120 sail_steps=123\n"
                      "RESULT rv64ui-p-add: Green (tb=bare_metal bpu=l2-tage halted=true exit=Some(1) cycles=200 insts=150)\n"})
            artifact(root, "act4-1",
                     "PASS\trv64i/I/I-add.elf\tact4-shard-1\n",
                     {"rv64i/I/I-add.elf":
                      "debug cycles=1 insts=0\n"
                      "RESULT I-add.elf: PASS tb=cachehier bpu=l2-tage exit_code=0x1 cycles=20 insts=25 releases=2\n"})
            artifact(root, "bench-1",
                     "PASS\tmultiply.riscv\tbench-shard-1\t1\t1\t1.000\n"
                     "PASS\told,cosim.riscv\tbench-shard-1\t-\t180\t-\n"
                     "FAIL\tmissing.riscv\tbench-shard-1\n",
                     {"multiply.riscv":
                      "RESULT multiply.riscv: PASS bpu=1c-gshare exit_code=0x1 cycles=30073 insts=27478\n",
                      "old,cosim.riscv":
                      "nova sail-cosim: verdict=Green commits=180 sail_steps=200\n"
                      "RESULT old,cosim.riscv: Green (tb=bare_metal bpu=l2-tage halted=true exit=Some(1))\n"})
            artifact(root, "random-1",
                     "FAIL\trand.elf\trandom-shard-1\nPASS\tzero.elf\trandom-shard-1\n",
                     {"rand.elf":
                      "ERROR: cycle limit reached (bpu=l2-tage cycles=400000 insts=1234 pc=0x80001000)\n",
                      "zero.elf": "RESULT zero.elf: PASS bpu=l2-tage exit_code=0x1 cycles=0 insts=0\n"})
            artifact(root, "block",
                     "PASS\tcore_block\tblock\n",
                     {"core_block": "RESULT block: PASS cycles=1 insts=1\n"})
            result = run_summary(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            expected = {
                "rv64ui-p-add": ["200", "150", "0.750"],
                "rv64i/I/I-add.elf": ["20", "25", "1.250"],
                "multiply.riscv": ["30073", "27478", f"{27478/30073:.3f}"],
                "old,cosim.riscv": ["-", "-", "-"],
                "missing.riscv": ["-", "-", "-"],
                "rand.elf": ["400000", "1234", "0.003"],
                "zero.elf": ["0", "0", "-"],
                "core_block": ["-", "-", "-"],
            }
            outputs = []
            for suffix, delimiter in (("csv", ","), ("tsv", "\t")):
                with (root / "out" / f"nova-ci-results.{suffix}").open(newline="") as f:
                    rows = list(csv.reader(f, delimiter=delimiter))
                self.assertEqual(rows[0], HEADER)
                self.assertEqual({row[1]: row[3:] for row in rows[1:]}, expected)
                self.assertTrue(all(len(row) == len(HEADER) for row in rows))
                outputs.append(rows)
            self.assertEqual(*outputs)

    def test_failed_job_still_publishes_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            artifact(root, "bench-1", "FAIL\tx.riscv\tbench-shard-1\n",
                     {"x.riscv": "RESULT x.riscv: FAIL bpu=l2-tage exit_code=0x2 cycles=17 insts=5\n"},
                     "bench-shard-1.meta", "shard=1 status=FAIL total=1 fail=1 rc=1")
            result = run_summary(root, RUN_BENCH="true", BENCH_RES="failure")
            self.assertEqual(result.returncode, 1, result.stderr)
            with (root / "out/nova-ci-results.csv").open(newline="") as f:
                self.assertEqual(list(csv.reader(f)), [HEADER, ["FAIL", "x.riscv", "bench-shard-1", "17", "5", "0.294"]])
            self.assertIn("Failed Benchmarks (1)", (root / "out/nova-ci-report.md").read_text())


if __name__ == "__main__":
    unittest.main()
