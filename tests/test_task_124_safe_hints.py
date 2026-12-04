# SPDX-License-Identifier: Apache-2.0

"""Global Task 124 tests for evidence-bounded diagnostic suggestions."""

from __future__ import annotations

import json
import os
import unittest
from pathlib import Path

from compiler.stage0.arc0.diagnostics import format_diagnostic
from compiler.stage0.arc0.pipeline import compile_source


ROOT = Path(__file__).resolve().parents[1]
TASK_DEFINITION = "Add hints and suggestions only when the compiler can justify them safely."


def diagnostics(source: str):
    return compile_source(source, "task124.Arc").diagnostics.items


class Task124SafeHintTests(unittest.TestCase):
    def test_authoritative_definition_and_evidence_records_exist(self):
        roadmap = (ROOT / "Arc.md").read_text(encoding="utf-8")
        self.assertIn(f"124. {TASK_DEFINITION}", roadmap)
        manifest = json.loads((ROOT / "docs" / "task-124-safe-hints.json").read_text(encoding="utf-8"))
        record = (ROOT / "docs" / "task-124-safe-hints.md").read_text(encoding="utf-8")
        policy = (ROOT / "spec" / "diagnostic-hints.md").read_text(encoding="utf-8")
        decision = (ROOT / "decisions" / "0066-task-124-diagnostic-hints.md").read_text(encoding="utf-8")

        self.assertEqual(manifest["task"], 124)
        self.assertEqual(manifest["definition"], TASK_DEFINITION)
        self.assertIn(manifest["status"], {"implemented_not_verified", "verified"})
        self.assertIn(TASK_DEFINITION, record)
        self.assertIn("one edit", policy)
        self.assertIn("ambiguous", policy)
        self.assertIn("Task 124", decision)

        if os.environ.get("ARC_AUDIT_GENERATION") != "1":
            audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
            audit_task = next(item for item in audit["records"] if item["task"] == 124)
            board = json.loads((ROOT / "docs" / "project-board.json").read_text(encoding="utf-8"))
            board_task = next(item for phase in board["phases"] for item in phase["tasks"] if item["id"] == 124)
            self.assertEqual(manifest["status"], audit_task["status"])
            self.assertEqual(manifest["status"], board_task["status"])

    def test_legacy_function_syntax_gets_grammar_supported_example(self):
        items = diagnostics("function int main() { return 0; };")
        diagnostic = next(item for item in items if item.code == "ARC200")
        self.assertEqual(
            diagnostic.hint,
            "Use a type-first declaration, such as `int name(...) { ... };`.",
        )

    def test_nested_function_declaration_gets_only_a_location_hint(self):
        items = diagnostics(
            "public int main() { function int helper() { return 1; }; return 0; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC219")
        self.assertEqual(
            diagnostic.hint,
            "Function declarations must be at the top level; move this declaration outside the block.",
        )

    def test_unique_one_edit_visible_value_candidate_is_suggested(self):
        items = diagnostics(
            "public int main() { int count = 1; return coun; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertEqual(diagnostic.hint, "Did you mean `count`?")

    def test_shadowed_binding_name_is_one_visible_candidate(self):
        items = diagnostics(
            "public int main() { int count = 1; "
            "if (true) { int count = 2; return coun; }; return 0; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertEqual(diagnostic.hint, "Did you mean `count`?")

    def test_unique_one_substitution_value_candidate_is_suggested(self):
        items = diagnostics(
            "public int main() { int count = 1; return counx; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertEqual(diagnostic.hint, "Did you mean `count`?")

    def test_ambiguous_nearby_values_receive_no_suggestion(self):
        items = diagnostics(
            "public int main() { int count = 1; int mount = 2; return fount; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertIsNone(diagnostic.hint)

    def test_candidates_more_than_one_edit_away_receive_no_suggestion(self):
        items = diagnostics(
            "public int main() { int count = 1; return counxx; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertIsNone(diagnostic.hint)

    def test_unique_one_edit_function_candidate_is_suggested(self):
        items = diagnostics(
            "public int target() { return 1; }; "
            "public int main() { return targt(); };"
        )
        diagnostic = next(item for item in items if item.code == "ARC340")
        self.assertEqual(diagnostic.hint, "Did you mean `target`?")

    def test_builtin_function_name_is_in_the_call_namespace(self):
        items = diagnostics("public int main() { prit(); return 0; };")
        diagnostic = next(item for item in items if item.code == "ARC340")
        self.assertEqual(diagnostic.hint, "Did you mean `print`?")

    def test_value_binding_is_not_suggested_as_a_function(self):
        items = diagnostics(
            "public int main() { int count = 1; coun(); return count; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC340")
        self.assertIsNone(diagnostic.hint)

    def test_unique_mutable_assignment_target_is_suggested(self):
        items = diagnostics(
            "public int main() { var count = 1; coun = 2; return count; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC344")
        self.assertEqual(diagnostic.hint, "Did you mean `count`?")

    def test_immutable_binding_is_not_suggested_as_assignment_target(self):
        items = diagnostics(
            "public int main() { const count = 1; coun = 2; return count; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC344")
        self.assertIsNone(diagnostic.hint)

    def test_function_name_is_not_suggested_as_a_value(self):
        items = diagnostics(
            "public int main() { return maim; };"
        )
        diagnostic = next(item for item in items if item.code == "ARC324")
        self.assertIsNone(diagnostic.hint)

    def test_suggestion_is_deterministic_in_text_and_json(self):
        source = "public int main() { int count = 1; return coun; };"
        first = compile_source(source, "task124.Arc")
        second = compile_source(source, "task124.Arc")
        self.assertEqual(first.diagnostics.items, second.diagnostics.items)
        self.assertEqual(first.diagnostics.as_json(), second.diagnostics.as_json())
        self.assertIn('"hint": "Did you mean `count`?"', first.diagnostics.as_json())
        self.assertIn("  hint: Did you mean `count`?", format_diagnostic(first.diagnostics.items[0]))


if __name__ == "__main__":
    unittest.main()
