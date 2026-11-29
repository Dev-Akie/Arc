# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import hashlib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LICENSE_PATH = ROOT / "LICENSE"
NOTICE_PATH = ROOT / "NOTICE"
DECISION_PATH = ROOT / "decisions" / "0005-license-status.md"
EXPECTED_APACHE_LICENSE_SHA256 = (
    "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
)


def normalized_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


class Task21LicenseComparisonTests(unittest.TestCase):
    def setUp(self) -> None:
        self.arc = normalized_text(ROOT / "Arc.md")
        self.decision = normalized_text(DECISION_PATH)
        self.license_text = normalized_text(LICENSE_PATH)
        self.notice = normalized_text(NOTICE_PATH)

    def test_authoritative_definition_is_preserved(self) -> None:
        self.assertIn(
            "21. Choose and record the project license after considering compiler, "
            "runtime, SDK, package-registry, documentation, and contribution goals.",
            self.arc,
        )

    def test_license_is_the_complete_official_apache_text(self) -> None:
        self.assertEqual(
            hashlib.sha256(self.license_text.encode("utf-8")).hexdigest(),
            EXPECTED_APACHE_LICENSE_SHA256,
        )
        self.assertIn("Apache License", self.license_text)
        self.assertIn("Version 2.0, January 2004", self.license_text)
        self.assertIn("3. Grant of Patent License.", self.license_text)
        self.assertIn("END OF TERMS AND CONDITIONS", self.license_text)
        self.assertIn("APPENDIX: How to apply the Apache License", self.license_text)

    def test_decision_status_and_spdx_identifier_are_recorded(self) -> None:
        self.assertIn("Status: Approved and verified", self.decision)
        self.assertIn("Apache License, Version 2.0 adopted", self.decision)
        self.assertIn("SPDX-License-Identifier: Apache-2.0", self.decision)
        self.assertIn("Task 21 is `verified`", self.decision)
        self.assertIn("cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30", self.decision)

    def test_required_candidates_and_decision_rationale_remain_preserved(self) -> None:
        for candidate in ("MIT", "Apache-2.0", "BSD-3-Clause", "MPL-2.0", "GPL-3.0"):
            self.assertIn(candidate, self.decision)
        for phrase in (
            "compiler and toolchain",
            "runtime and standard library",
            "SDK and development tools",
            "package registry",
            "documentation and examples",
            "external contributions",
            "commercial use",
            "patent",
            "copyleft",
            "future project governance",
            "Approved decision — Apache License 2.0",
        ):
            self.assertIn(phrase.lower(), self.decision.lower(), phrase)

    def test_notice_and_dependency_boundary_do_not_invent_attribution(self) -> None:
        self.assertIn("Apache License, Version 2.0", self.notice)
        self.assertIn("no separately identified copyright owners", self.notice)
        self.assertIn("docs/third-party-notices.md", self.notice)
        self.assertNotIn("Copyright (c)", self.notice)
        self.assertNotIn("Author:", self.notice)
        dependency_note = normalized_text(ROOT / "docs" / "third-party-notices.md")
        for phrase in (
            "No vendored third-party source tree",
            "Python 3.13.17",
            "standard library",
            "LLVM/Clang/LLD/LLDB 23.1.6",
            "CMake 4.4.4",
            "Ninja 1.13.2",
            "not bundled",
            "upstream licenses and notices remain applicable",
        ):
            self.assertIn(phrase, dependency_note)

    def test_arc_owned_source_headers_are_present(self) -> None:
        owned = [ROOT / "arc-seed.py"]
        for directory in ("compiler", "scripts", "tests"):
            owned.extend((ROOT / directory).rglob("*.py"))
        owned.extend((ROOT / "examples").rglob("*.Arc"))
        owned.extend((ROOT / "fixtures").rglob("*.Arc"))
        owned.extend((ROOT / ".github" / "workflows").glob("*.yml"))
        owned.append(ROOT / "spec" / "Arc.ebnf")

        self.assertGreaterEqual(len(owned), 60)
        for path in owned:
            with self.subTest(path=path.relative_to(ROOT)):
                text = normalized_text(path)
                self.assertIn("SPDX-License-Identifier: Apache-2.0", text[:160])

if __name__ == "__main__":
    unittest.main()
