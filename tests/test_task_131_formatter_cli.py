# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task131 formatter CLI commands."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add `arc fmt --check` and `arc fmt` commands."
RECORD = ROOT / "docs" / "task-131-formatter-cli.md"
SPEC = ROOT / "spec" / "formatter-cli.md"
MANIFEST = ROOT / "docs" / "task-131-formatter-cli.json"
CANONICAL = b"public int main() {\n    return 0;\n};\n"


class Task131FormatterCliTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "compiler.stage0.arc0", *arguments],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_authoritative_definition_and_evidence_manifest(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"131. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, SPEC, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task 131 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        specification = " ".join(SPEC.read_text(encoding="utf-8").lower().split())
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        for term in ("--check", "exit code", "LF", "never modifies"):
            self.assertIn(term.lower(), specification)
        self.assertEqual(manifest["task"], 131)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_check_rejects_noncanonical_bytes_without_modifying_the_file(self):
        with tempfile.TemporaryDirectory(prefix="arc-task131-check-") as directory:
            noncanonical_inputs = {
                "CRLF": CANONICAL.replace(b"\n", b"\r\n"),
                "UTF8_BOM": b"\xef\xbb\xbf" + CANONICAL,
            }
            for label, original in noncanonical_inputs.items():
                with self.subTest(label=label):
                    path = Path(directory) / f"{label}.Arc"
                    path.write_bytes(original)

                    result = self.run_cli("fmt", "--check", str(path))

                    self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                    self.assertIn("not formatted", result.stdout)
                    self.assertEqual(path.read_bytes(), original)

    def test_fmt_writes_canonical_lf_bytes_and_check_then_passes(self):
        with tempfile.TemporaryDirectory(prefix="arc-task131-format-") as directory:
            path = Path(directory) / "Main.Arc"
            path.write_bytes(b"public int main(){return 0;};\r\n")

            formatted = self.run_cli("fmt", str(path))

            self.assertEqual(formatted.returncode, 0, formatted.stdout + formatted.stderr)
            self.assertEqual(path.read_bytes(), CANONICAL)
            self.assertIn("formatted", formatted.stdout)

            checked = self.run_cli("fmt", str(path), "--check")
            self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
            self.assertIn("formatted", checked.stdout)
            self.assertEqual(path.read_bytes(), CANONICAL)

    def test_all_reference_examples_pass_fmt_check(self):
        examples = sorted((ROOT / "examples").rglob("*.Arc"))
        self.assertTrue(examples, "the canonical reference-example corpus must not be empty")
        for path in examples:
            with self.subTest(example=path.relative_to(ROOT)):
                result = self.run_cli("fmt", str(path), "--check")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_git_keeps_arc_sources_on_canonical_lf_checkouts(self):
        examples = sorted((ROOT / "examples").rglob("*.Arc"))
        with tempfile.TemporaryDirectory(prefix="arc-task131-attributes-") as directory:
            git_root = Path(directory)
            (git_root / ".gitattributes").write_bytes((ROOT / ".gitattributes").read_bytes())
            environment = os.environ.copy()
            for key in tuple(environment):
                if key.startswith("GIT_CONFIG_"):
                    environment.pop(key, None)
            initialized = subprocess.run(
                ["git", "init", "-q"],
                cwd=git_root,
                env=environment,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(initialized.returncode, 0, initialized.stdout + initialized.stderr)
            for path in examples:
                relative = path.relative_to(ROOT).as_posix()
                with self.subTest(example=relative):
                    result = subprocess.run(
                        ["git", "check-attr", "eol", "--", relative],
                        cwd=git_root,
                        env=environment,
                        text=True,
                        capture_output=True,
                        check=False,
                    )
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertIn(f"{relative}: eol: lf", result.stdout)

    def test_check_accepts_canonical_file_with_option_before_or_after_path(self):
        with tempfile.TemporaryDirectory(prefix="arc-task131-already-formatted-") as directory:
            path = Path(directory) / "Main.Arc"
            path.write_bytes(CANONICAL)

            before = self.run_cli("fmt", "--check", str(path))
            after = self.run_cli("fmt", str(path), "--check")

            self.assertEqual(before.returncode, 0, before.stdout + before.stderr)
            self.assertEqual(after.returncode, 0, after.stdout + after.stderr)
            self.assertEqual(path.read_bytes(), CANONICAL)

    def test_invalid_and_missing_sources_report_diagnostics_without_writes(self):
        with tempfile.TemporaryDirectory(prefix="arc-task131-errors-") as directory:
            invalid = Path(directory) / "Invalid.Arc"
            original = b"public int main(){return missing;};\n"
            invalid.write_bytes(original)

            for arguments in (("fmt", str(invalid)), ("fmt", "--check", str(invalid))):
                with self.subTest(arguments=arguments):
                    rejected = self.run_cli(*arguments)
                    self.assertEqual(rejected.returncode, 1)
                    self.assertIn("ARC324", rejected.stderr)
                    self.assertEqual(invalid.read_bytes(), original)

            missing = Path(directory) / "Missing.Arc"
            for arguments in (("fmt", str(missing)), ("fmt", "--check", str(missing))):
                with self.subTest(arguments=arguments):
                    absent = self.run_cli(*arguments)
                    self.assertEqual(absent.returncode, 2)
                    self.assertIn("ARC002", absent.stderr)
                    self.assertFalse(missing.exists())

            unreadable = Path(directory) / "Unreadable.Arc"
            unreadable.mkdir()
            for arguments in (("fmt", str(unreadable)), ("fmt", "--check", str(unreadable))):
                with self.subTest(arguments=arguments):
                    rejected_directory = self.run_cli(*arguments)
                    self.assertEqual(rejected_directory.returncode, 2)
                    self.assertIn("ARC004", rejected_directory.stderr)
                    self.assertTrue(unreadable.is_dir())


if __name__ == "__main__":
    unittest.main()
