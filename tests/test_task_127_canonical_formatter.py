# SPDX-License-Identifier: Apache-2.0

"""Acceptance tests for Global Task 127's canonical formatter layout."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from compiler.stage0.arc0.formatter import format_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = (
    "Implement a canonical formatter for whitespace, indentation, braces, "
    "and semicolon placement."
)
RECORD = ROOT / "docs" / "task-127-canonical-formatter.md"
SPEC = ROOT / "spec" / "formatter-style.md"
MANIFEST = ROOT / "docs" / "task-127-canonical-formatter.json"


class Task127CanonicalFormatterTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_manifest(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"127. {TASK_DEFINITION}", roadmap)
        for path in (RECORD, SPEC, MANIFEST):
            self.assertTrue(path.is_file(), f"missing Task 127 evidence: {path}")

        record = " ".join(RECORD.read_text(encoding="utf-8").split())
        style = SPEC.read_text(encoding="utf-8")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn(TASK_DEFINITION, record)
        for policy in ("four spaces", "opening brace", "closing brace", "semicolon", "final newline"):
            self.assertIn(policy, style.lower())
        self.assertEqual(manifest["task"], 127)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertTrue(all(manifest["requirements"].values()))

    def test_canonicalizes_whitespace_top_level_spacing_and_declaration_braces(self):
        source = "int seed=1; public int main(){return seed;};"
        formatted, diagnostics = format_source(source, "Task127Declarations.Arc")

        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertEqual(
            formatted,
            "int seed = 1;\n\n"
            "public int main() {\n"
            "    return seed;\n"
            "};\n",
        )

    def test_canonicalizes_control_flow_nesting_braces_and_semicolon_placement(self):
        source = (
            "public int main(){var total=0;"
            "repeat index from 0 to 1{total+=index;};"
            "if(total==1){total=2;}else{total=3;};"
            "switch(total){option 2{total=4;}default{total=5;}};"
            "while(false){break;};do{total+=1;}while(false);"
            "{var inner=0;total+=inner;};return total;};"
        )
        formatted, diagnostics = format_source(source, "Task127ControlFlow.Arc")

        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        self.assertEqual(
            formatted,
            "public int main() {\n"
            "    var total = 0;\n"
            "    repeat index from 0 to 1 {\n"
            "        total += index;\n"
            "    };\n"
            "    if ((total == 1)) {\n"
            "        total = 2;\n"
            "    }\n"
            "    else {\n"
            "        total = 3;\n"
            "    };\n"
            "    switch (total) {\n"
            "        option 2 {\n"
            "            total = 4;\n"
            "        }\n"
            "        default {\n"
            "            total = 5;\n"
            "        }\n"
            "    };\n"
            "    while (false) {\n"
            "        break;\n"
            "    };\n"
            "    do {\n"
            "        total += 1;\n"
            "    } while (false);\n"
            "    {\n"
            "        var inner = 0;\n"
            "        total += inner;\n"
            "    };\n"
            "    return total;\n"
            "};\n",
        )


if __name__ == "__main__":
    unittest.main()
