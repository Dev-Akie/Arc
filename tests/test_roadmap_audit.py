# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RoadmapAuditTests(unittest.TestCase):
    def test_individual_tasks_1_to_770_are_present_with_exact_definitions(self):
        document = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))

        self.assertEqual(document["schema"], "arc-global-task-audit-v2")
        self.assertEqual(document["task_count"], 770)
        records = document["records"]
        self.assertEqual([record["task"] for record in records], list(range(1, 771)))
        self.assertEqual(
            records[0]["definition"],
            "Learn binary, hexadecimal, bits, bytes, signed numbers, unsigned numbers, and two's-complement representation.",
        )
        self.assertEqual(records[0]["status"], "verified")
        self.assertEqual(records[1]["status"], "verified")
        self.assertEqual(records[2]["status"], "verified")
        self.assertEqual(
            records[3]["definition"],
            "Learn stack memory, heap memory, virtual memory, address spaces, pages, alignment, and memory protection.",
        )
        self.assertEqual(records[3]["status"], "verified")
        self.assertEqual(
            records[4]["definition"],
            "Learn process startup, environment variables, arguments, standard input, standard output, standard error, and exit codes.",
        )
        self.assertEqual(records[4]["status"], "verified")
        self.assertEqual(
            records[5]["definition"],
            "Learn the role of an operating system, kernel, system calls, loaders, linkers, and runtime libraries.",
        )
        self.assertEqual(records[5]["status"], "verified")
        self.assertIn("docs/learning/task-006-operating-system-and-runtime-foundations.md", records[5]["evidence"])
        self.assertIn("tests/test_learning_task_6.py", records[5]["evidence"])
        self.assertEqual(
            records[6]["definition"],
            "Learn the difference between static linking and dynamic linking, and inspect a native executable on the chosen host.",
        )
        self.assertEqual(records[6]["status"], "verified")
        self.assertIn("docs/learning/task-007-linking-and-executable-foundations.md", records[6]["evidence"])
        self.assertIn("tests/test_learning_task_7.py", records[6]["evidence"])
        self.assertIn("chosen Windows host", records[6]["evidence"])
        self.assertIn("satisfies Task 7", records[6]["evidence"])
        self.assertIn("Linux/ELF", records[6]["limitation"])
        self.assertIn("future Tasks 17/18", records[6]["limitation"])
        self.assertIn("not a Task 7 failure", records[6]["limitation"])
        self.assertEqual(records[7]["status"], "verified")
        self.assertIn("docs/learning/task-008-terminal-filesystem-process-foundations.md", records[7]["evidence"])
        self.assertIn("tests/test_learning_task_8.py", records[7]["evidence"])
        self.assertIn("all four public-artifact checks", records[7]["evidence"])
        self.assertIn("Windows/PowerShell", records[7]["evidence"])
        self.assertEqual(
            records[8]["definition"],
            "Study propositional logic, truth tables, predicates, sets, relations, functions, and basic proof techniques.",
        )
        self.assertEqual(records[8]["status"], "verified")
        self.assertIn("docs/learning/task-009-logic-sets-relations-functions-proofs.md", records[8]["evidence"])
        self.assertIn("tests/test_learning_task_9.py", records[8]["evidence"])
        self.assertIn("bounded verification evidence", records[8]["evidence"])
        self.assertIn("does not implement Arc syntax", records[8]["limitation"])
        self.assertEqual(
            records[9]["definition"],
            "Study binary arithmetic, modular arithmetic, bitwise operations, and integer overflow.",
        )
        self.assertEqual(records[9]["status"], "verified")
        self.assertIn("docs/learning/task-010-binary-modular-bitwise-overflow.md", records[9]["evidence"])
        self.assertIn("tests/test_learning_task_10.py", records[9]["evidence"])
        self.assertIn("bounded verification evidence", records[9]["evidence"])
        self.assertIn("does not implement Arc syntax", records[9]["limitation"])
        self.assertEqual(
            records[10]["definition"],
            "Study functions, recursion, induction, invariants, and termination arguments.",
        )
        self.assertEqual(records[10]["status"], "verified")
        self.assertIn(
            "docs/learning/task-011-functions-recursion-induction-invariants-termination.md",
            records[10]["evidence"],
        )
        self.assertIn("tests/test_learning_task_11.py", records[10]["evidence"])
        self.assertIn("focused public-artifact tests", records[10]["evidence"])
        self.assertIn("does not implement Arc syntax", records[10]["limitation"])
        self.assertEqual(
            records[11]["definition"],
            "Study data structures: arrays, linked lists, stacks, queues, hash tables, trees, heaps, graphs, and tries.",
        )
        self.assertEqual(records[11]["status"], "verified")
        self.assertIn("docs/learning/task-012-data-structures.md", records[11]["evidence"])
        self.assertIn("tests/test_learning_task_12.py", records[11]["evidence"])
        self.assertIn("bounded reproducible verification evidence", records[11]["evidence"])
        self.assertIn("does not implement Arc syntax", records[11]["limitation"])
        self.assertEqual(
            records[12]["definition"],
            "Study algorithm analysis, Big-O, Big-Theta, Big-Omega, time complexity, and space complexity.",
        )
        self.assertEqual(records[12]["status"], "verified")
        self.assertIn("docs/learning/task-013-algorithm-analysis-complexity.md", records[12]["evidence"])
        self.assertIn("tests/test_learning_task_13.py", records[12]["evidence"])
        self.assertIn("bounded reproducible verification evidence", records[12]["evidence"])
        self.assertIn("does not implement Arc syntax", records[12]["limitation"])
        self.assertEqual(
            records[13]["definition"],
            "Study sorting, searching, graph traversal, shortest paths, dynamic programming, greedy methods, and amortized analysis.",
        )
        self.assertEqual(records[13]["status"], "verified")
        self.assertIn("docs/learning/task-014-algorithmic-techniques.md", records[13]["evidence"])
        self.assertIn("tests/test_learning_task_14.py", records[13]["evidence"])
        self.assertIn("bounded reproducible verification evidence", records[13]["evidence"])
        self.assertIn("does not implement Arc syntax", records[13]["limitation"])
        self.assertEqual(
            records[14]["definition"],
            "Study concurrency basics: race conditions, atomicity, mutual exclusion, deadlocks, starvation, and data races.",
        )
        self.assertEqual(records[14]["status"], "verified")
        self.assertIn("docs/learning/task-015-concurrency-basics.md", records[14]["evidence"])
        self.assertIn("tests/test_learning_task_15.py", records[14]["evidence"])
        self.assertIn("bounded reproducible verification evidence", records[14]["evidence"])
        self.assertIn("does not implement Arc syntax", records[14]["limitation"])
        self.assertEqual(
            records[15]["definition"],
            "Study floating-point representation, rounding, precision, NaN, infinities, and numerical error.",
        )
        self.assertEqual(records[15]["status"], "verified")
        self.assertIn("docs/learning/task-016-floating-point-and-numerical-error.md", records[15]["evidence"])
        self.assertIn("tests/test_learning_task_16.py", records[15]["evidence"])
        self.assertIn("bounded reproducible verification evidence", records[15]["evidence"])
        self.assertIn("does not implement Arc syntax", records[15]["limitation"])
        self.assertEqual(
            records[16]["definition"],
            "Choose and document the first host environment and first target. Keep the first target to x86-64 Linux unless a documented constraint requires another choice.",
        )
        self.assertEqual(records[16]["status"], "verified")
        self.assertIn("docs/task-017-host-and-target-selection.md", records[16]["evidence"])
        self.assertIn("tests/test_task_17_host_target_selection.py", records[16]["evidence"])
        self.assertIn("native target remains unavailable", records[16]["limitation"])
        self.assertEqual(
            records[17]["definition"],
            "Install and pin the selected host compiler/toolchain, assembler, linker, debugger, build utilities, and test tools used only for bootstrapping.",
        )
        self.assertEqual(records[17]["status"], "verified")
        self.assertIn("docs/task-018-toolchain-and-bootstrap-tools.md", records[17]["evidence"])
        self.assertIn("docs/toolchain-lock.json", records[17]["evidence"])
        self.assertIn("tests/test_task_18_toolchain_lock.py", records[17]["evidence"])
        self.assertIn("selected x86-64 Linux/ELF target remains unavailable", records[17]["limitation"])
        self.assertEqual(records[18]["status"], "verified")
        self.assertEqual(records[19]["status"], "verified")
        self.assertEqual(records[20]["status"], "verified")
        self.assertIn("decisions/0005-license-status.md", records[20]["evidence"])
        self.assertIn("LICENSE", records[20]["evidence"])
        self.assertNotIn("decisions/0005-license.md", records[20]["evidence"])
        self.assertEqual(records[21]["status"], "verified")
        self.assertIn("CODE_OF_CONDUCT.md", records[21]["evidence"])
        self.assertIn("SUPPORT.md", records[21]["evidence"])
        self.assertEqual(records[22]["status"], "verified")
        self.assertIn("Section 196", records[22]["evidence"])
        self.assertIn("tests/test_task_23_repository_structure.py", records[22]["evidence"])
        self.assertEqual(records[23]["status"], "verified")
        self.assertIn(".gitignore", records[23]["evidence"])
        self.assertEqual(records[24]["status"], "verified")
        self.assertIn(
            "public GET /branches/main response observed protected=true when main was at f3b97ead7392dba32791bfeb5e89af9576c7fd68",
            records[24]["evidence"],
        )
        self.assertIn(
            "final git ls-remote origin refs/heads/main returned dd2646b9b9dc48eaf6048968a1673c47463e1ede",
            records[24]["evidence"],
        )
        self.assertIn("authorized fast-forward push", records[24]["evidence"])
        self.assertIn("28332066", records[24]["evidence"])
        self.assertIn("1ec13172ed921a698d87ef82334f1c0f821701b2", records[24]["evidence"])
        self.assertIn("Task 25 focused tests pass 12/12", records[24]["evidence"])
        self.assertIn("full suite passes 696 tests in 618.622 seconds", records[24]["evidence"])
        self.assertIn("Task 126 was selected after Task 125", records[24]["evidence"])
        self.assertIn("Final authenticated hosted revalidation on 2026-12-05", records[24]["evidence"])
        self.assertIn("login Dev-Akie", records[24]["evidence"])
        self.assertIn("permissions are admin=true, push=true", records[24]["evidence"])
        self.assertIn("enforce_admins=true", records[24]["evidence"])
        self.assertIn("Tasks 26 through 138 are verified", records[24]["evidence"])
        self.assertIn("Task139 is the next globally eligible task", records[24]["evidence"])
        self.assertIn("Task 25 focused governance tests pass 13/13 in 0.137 seconds", records[24]["evidence"])
        self.assertIn("sanitized complete suite passes 749 tests in 701.484 seconds", records[24]["evidence"])
        self.assertIn("authenticated admin enforcement is now enabled", records[24]["limitation"])
        self.assertIn("HTTP 401", records[24]["limitation"])
        self.assertIn("Historical hosted Task 25 stage0 run 46252378458", records[24]["limitation"])
        self.assertNotIn("Final authenticated hosted revalidation on 2026-12-05", records[23]["evidence"])
        self.assertEqual(records[25]["status"], "verified")
        self.assertIn("46253632805", records[25]["evidence"])
        self.assertIn("independently verifying", records[25]["evidence"])
        self.assertIn(".github/workflows/arc-bootstrap.yml", records[25]["evidence"])
        self.assertEqual(records[26]["status"], "verified")
        self.assertIn("0011-compiler-architecture.md", records[26]["evidence"])
        self.assertIn("0012-language-edition.md", records[26]["evidence"])
        self.assertIn("0013-package-trust-model.md", records[26]["evidence"])
        self.assertEqual(records[27]["status"], "verified")
        self.assertIn("docs/task-028-project-board.md", records[27]["evidence"])
        self.assertIn("docs/project-board.json", records[27]["evidence"])
        self.assertIn("860 global task IDs", records[27]["evidence"])
        self.assertEqual(records[28]["status"], "verified")
        self.assertIn("docs/roadmap-deviation-log.md", records[28]["evidence"])
        self.assertEqual(
            records[29]["definition"],
            "Verify that a new contributor can clone the repository and reproduce all currently available checks without hidden local files.",
        )
        report = ROOT / "docs" / "task-030-contributor-reproduction-report.json"
        self.assertEqual(records[29]["status"], "verified" if report.is_file() else "implemented_not_verified")
        self.assertEqual(records[31]["definition"], "Freeze the source encoding and newline policy; recommended source encoding is UTF-8.")
        self.assertEqual(records[31]["status"], "verified")
        self.assertIn("docs/task-032-source-encoding-and-newline-policy.md", records[31]["evidence"])
        self.assertEqual(records[32]["definition"], "Freeze whitespace, indentation significance (not significant), comments, documentation comments, and block-comment behavior.")
        self.assertEqual(records[32]["status"], "verified")
        self.assertIn("docs/task-033-whitespace-comments-and-documentation.md", records[32]["evidence"])
        self.assertEqual(records[33]["definition"], "Freeze the mandatory semicolon rules for statements, declarations, and completed block constructs. Ensure examples and grammar use the same rule.")
        self.assertEqual(records[33]["status"], "verified")
        self.assertEqual(records[34]["definition"], "Freeze identifier start/continuation rules, Unicode identifier policy, reserved words, contextual keywords, and naming conventions.")
        self.assertEqual(records[34]["status"], "verified")
        self.assertIn("docs/task-035-identifier-policy.md", records[34]["evidence"])
        self.assertEqual(
            records[35]["definition"],
            "Freeze string literal quoting, escape sequences, raw strings if supported, interpolation rules, and Unicode indexing semantics.",
        )
        self.assertEqual(records[35]["status"], "verified")
        self.assertIn("docs/task-036-string-and-unicode-policy.md", records[35]["evidence"])
        self.assertIn("spec/string-policy.md", records[35]["evidence"])
        self.assertIn("tests/test_task_36_string_policy.py", records[35]["evidence"])
        self.assertEqual(
            records[36]["definition"],
            "Freeze numeric literal syntax, bases, separators, suffixes, exponents, and invalid literal diagnostics.",
        )
        self.assertEqual(records[36]["status"], "verified")
        self.assertIn("docs/task-037-numeric-literal-policy.md", records[36]["evidence"])
        self.assertIn("spec/numeric-literal-policy.md", records[36]["evidence"])
        self.assertIn("tests/test_task_37_numeric_policy.py", records[36]["evidence"])
        self.assertEqual(
            records[37]["definition"],
            "Freeze the exact `main` entry-point signature and the process exit-code contract.",
        )
        self.assertEqual(records[37]["status"], "verified")
        self.assertIn("docs/task-038-main-entry-and-exit-contract.md", records[37]["evidence"])
        self.assertIn("spec/runtime-semantics.md", records[37]["evidence"])
        self.assertIn("tests/test_task_38_main_contract.py", records[37]["evidence"])
        self.assertEqual(
            records[38]["definition"],
            "Freeze primitive types for Arc 0.1: `bool`, fixed-width signed integers, fixed-width unsigned integers, `f32`, `f64`, and `string`.",
        )
        self.assertEqual(records[38]["status"], "verified")
        self.assertIn("docs/task-039-primitive-type-policy.md", records[38]["evidence"])
        self.assertIn("spec/type-system.md", records[38]["evidence"])
        self.assertIn("tests/test_task_39_primitive_types.py", records[38]["evidence"])
        self.assertEqual(
            records[39]["definition"],
            "Decide whether `char`, byte, void/unit, and null are part of 0.1 or deferred; document each decision.",
        )
        self.assertEqual(records[39]["status"], "verified")
        self.assertIn("docs/task-040-type-membership-decisions.md", records[39]["evidence"])
        self.assertIn("tests/test_task_40_type_membership.py", records[39]["evidence"])
        self.assertEqual(
            records[40]["definition"],
            "Freeze variable declarations (`var`) and immutable bindings (`const`), initialization, reassignment, and shadowing.",
        )
        self.assertEqual(records[40]["status"], "verified")
        self.assertIn("docs/task-041-binding-policy.md", records[40]["evidence"])
        self.assertIn("spec/binding-policy.md", records[40]["evidence"])
        self.assertIn("tests/test_task_41_binding_policy.py", records[40]["evidence"])
        self.assertEqual(
            records[41]["definition"],
            "Freeze explicit type annotations and the limited type-inference rules available in 0.1.",
        )
        self.assertEqual(records[41]["status"], "verified")
        self.assertIn("docs/task-042-type-annotation-policy.md", records[41]["evidence"])
        self.assertIn("spec/type-annotation-policy.md", records[41]["evidence"])
        self.assertIn("tests/test_task_42_type_annotation_policy.py", records[41]["evidence"])
        self.assertEqual(
            records[42]["definition"],
            "Freeze arithmetic, comparison, equality, logical, bitwise, shift, assignment, and compound-assignment operators supported in 0.1.",
        )
        self.assertEqual(records[42]["status"], "verified")
        self.assertIn("docs/task-043-operator-policy.md", records[42]["evidence"])
        self.assertIn("spec/operator-policy.md", records[42]["evidence"])
        self.assertIn("tests/test_task_43_operator_policy.py", records[42]["evidence"])
        self.assertEqual(
            records[43]["definition"],
            "Publish a complete operator-precedence and associativity table. Include `**` only if its exact precedence and associativity are defined.",
        )
        self.assertEqual(records[43]["status"], "verified")
        self.assertIn("docs/task-044-precedence-policy.md", records[43]["evidence"])
        self.assertIn("spec/evaluation-order.md", records[43]["evidence"])
        self.assertIn("tests/test_task_44_precedence_policy.py", records[43]["evidence"])
        self.assertEqual(
            records[44]["definition"],
            "Freeze left-to-right or other exact evaluation order for operands, arguments, field access, and calls.",
        )
        self.assertEqual(records[44]["status"], "verified")
        self.assertIn("docs/task-045-evaluation-order-policy.md", records[44]["evidence"])
        self.assertIn("spec/evaluation-order.md", records[44]["evidence"])
        self.assertIn("tests/test_task_45_evaluation_order.py", records[44]["evidence"])
        self.assertEqual(
            records[46]["definition"],
            "Freeze integer overflow behavior, division/remainder behavior, divide-by-zero behavior, and checked versus wrapping arithmetic policy.",
        )
        self.assertEqual(records[46]["status"], "verified")
        self.assertIn("docs/task-047-numeric-semantics-policy.md", records[46]["evidence"])
        self.assertIn("spec/numeric-semantics.md", records[46]["evidence"])
        self.assertIn("tests/test_task_47_numeric_semantics.py", records[46]["evidence"])
        self.assertEqual(
            records[47]["definition"],
            "Freeze floating-point behavior, conversions, comparisons, and the handling of NaN and infinities.",
        )
        self.assertEqual(records[47]["status"], "verified")
        self.assertIn("docs/task-048-floating-point-policy.md", records[47]["evidence"])
        self.assertIn("spec/numeric-semantics.md", records[47]["evidence"])
        self.assertIn("tests/test_task_48_floating_semantics.py", records[47]["evidence"])
        self.assertEqual(
            records[48]["definition"],
            "Freeze assignment rules, lvalue rules, mutability, definite initialization, and reading-before-initialization diagnostics.",
        )
        self.assertEqual(records[48]["status"], "verified")
        self.assertIn("docs/task-049-assignment-initialization-policy.md", records[48]["evidence"])
        self.assertIn("spec/binding-policy.md", records[48]["evidence"])
        self.assertIn("tests/test_task_49_assignment_initialization.py", records[48]["evidence"])
        self.assertEqual(
            records[49]["definition"],
            "Freeze scope nesting, visibility, declaration-before-use rules, and name-resolution precedence.",
        )
        self.assertEqual(records[49]["status"], "verified")
        self.assertIn("docs/task-050-scope-visibility-policy.md", records[49]["evidence"])
        self.assertIn("spec/binding-policy.md", records[49]["evidence"])
        self.assertIn("tests/test_task_50_scope_visibility.py", records[49]["evidence"])
        self.assertEqual(
            records[50]["definition"],
            "Freeze block syntax using `{` and `}`, including nested blocks.",
        )
        self.assertEqual(records[50]["status"], "verified")
        self.assertIn("docs/task-051-block-syntax-policy.md", records[50]["evidence"])
        self.assertIn("spec/block-policy.md", records[50]["evidence"])
        self.assertIn("tests/test_task_51_block_syntax.py", records[50]["evidence"])
        self.assertEqual(
            records[51]["definition"],
            "Freeze `if`, `else if`, `else`, nested conditionals, and the required semicolon after the complete conditional.",
        )
        self.assertEqual(records[51]["status"], "verified")
        self.assertIn("docs/task-052-conditional-policy.md", records[51]["evidence"])
        self.assertIn("spec/control-flow-policy.md", records[51]["evidence"])
        self.assertIn("tests/test_task_52_conditionals.py", records[51]["evidence"])
        self.assertEqual(
            records[52]["definition"],
            "Freeze `switch`, `option`, `default`, matching rules, duplicate-option errors, and no-implicit-fallthrough behavior.",
        )
        self.assertEqual(records[52]["status"], "verified")
        self.assertIn("docs/task-053-switch-policy.md", records[52]["evidence"])
        self.assertIn("spec/control-flow-policy.md", records[52]["evidence"])
        self.assertIn("tests/test_task_53_switch_policy.py", records[52]["evidence"])
        self.assertEqual(
            records[53]["definition"],
            "Freeze `repeat` counting, `repeat each`, `while`, `do while`, `break`, and `continue` syntax and exact boundary behavior.",
        )
        self.assertEqual(records[53]["status"], "verified")
        self.assertIn("docs/task-054-loop-policy.md", records[53]["evidence"])
        self.assertIn("spec/control-flow-policy.md", records[53]["evidence"])
        self.assertIn("tests/test_task_54_loops.py", records[53]["evidence"])
        self.assertEqual(
            records[54]["definition"],
            "Freeze function declaration syntax, parameter order, return types, calls, and `return` behavior.",
        )
        self.assertEqual(records[54]["status"], "verified")
        self.assertIn("docs/task-055-function-policy.md", records[54]["evidence"])
        self.assertIn("spec/function-policy.md", records[54]["evidence"])
        self.assertIn("tests/test_task_55_functions.py", records[54]["evidence"])
        self.assertEqual(
            records[55]["definition"],
            "Freeze function overloading policy for 0.1; defer it if deterministic resolution is not yet fully specified.",
        )
        self.assertEqual(records[55]["status"], "deferred")
        self.assertIn("docs/task-056-overloading-policy.md", records[55]["evidence"])
        self.assertIn("tests/test_task_56_overloading_policy.py", records[55]["evidence"])
        self.assertEqual(
            records[56]["definition"],
            "Freeze recursion behavior and define a predictable stack-exhaustion outcome.",
        )
        self.assertEqual(records[56]["status"], "verified")
        self.assertIn("docs/task-057-recursion-policy.md", records[56]["evidence"])
        self.assertIn("tests/test_task_57_recursion_policy.py", records[56]["evidence"])
        self.assertEqual(
            records[57]["definition"],
            "Freeze output and the smallest supported input API, including their error behavior.",
        )
        self.assertEqual(records[57]["status"], "verified")
        self.assertIn("docs/task-058-io-policy.md", records[57]["evidence"])
        self.assertIn("spec/runtime-semantics.md", records[57]["evidence"])
        self.assertIn("tests/test_task_58_io_policy.py", records[57]["evidence"])
        self.assertIn("ARC441", records[57]["evidence"])
        self.assertIn("ARC442", records[57]["evidence"])
        self.assertEqual(
            records[58]["definition"],
            "Freeze compile-time errors versus runtime errors and their exit/reporting conventions.",
        )
        self.assertEqual(records[58]["status"], "verified")
        self.assertIn("docs/task-059-error-reporting-policy.md", records[58]["evidence"])
        self.assertIn("tests/test_task_59_error_reporting.py", records[58]["evidence"])
        self.assertIn("stderr", records[58]["evidence"])
        self.assertIn("exit 1", records[58]["evidence"])
        self.assertEqual(
            records[59]["definition"],
            "Freeze source module boundaries and whether multiple source files are accepted in 0.1.",
        )
        self.assertEqual(records[59]["status"], "verified")
        self.assertIn("docs/task-060-source-module-policy.md", records[59]["evidence"])
        self.assertIn("spec/source-module-policy.md", records[59]["evidence"])
        self.assertIn("tests/test_task_60_source_module_policy.py", records[59]["evidence"])
        self.assertIn("one source file", records[59]["evidence"])
        self.assertEqual(
            records[60]["definition"],
            "Write `spec/Arc.ebnf` for the complete Arc 0.1 grammar.",
        )
        self.assertEqual(records[60]["status"], "verified")
        self.assertIn("docs/task-061-grammar.md", records[60]["evidence"])
        self.assertIn("spec/Arc.ebnf", records[60]["evidence"])
        self.assertIn("tests/test_task_61_grammar.py", records[60]["evidence"])
        self.assertIn("CompilationUnit", records[60]["evidence"])
        self.assertEqual(
            records[61]["definition"],
            "Write `spec/lexical-rules.md` with token definitions and examples.",
        )
        self.assertEqual(records[61]["status"], "verified")
        self.assertIn("spec/lexical-rules.md", records[61]["evidence"])
        self.assertIn("tests/test_task_62_lexical_rules.py", records[61]["evidence"])
        self.assertIn("token model", records[61]["evidence"])
        self.assertEqual(
            records[62]["definition"],
            "Write `spec/type-system.md` with every 0.1 type and conversion rule.",
        )
        self.assertEqual(records[62]["status"], "verified")
        self.assertIn("spec/type-system.md", records[62]["evidence"])
        self.assertIn("docs/task-063-type-system.md", records[62]["evidence"])
        self.assertIn("tests/test_task_63_type_system.py", records[62]["evidence"])
        self.assertEqual(
            records[63]["definition"],
            "Write `spec/evaluation-order.md` with operator precedence and expression sequencing.",
        )
        self.assertEqual(records[63]["status"], "verified")
        self.assertIn("spec/evaluation-order.md", records[63]["evidence"])
        self.assertIn("docs/task-064-evaluation-order.md", records[63]["evidence"])
        self.assertIn("tests/test_task_64_evaluation_order.py", records[63]["evidence"])
        self.assertEqual(
            records[64]["definition"],
            "Write `spec/numeric-semantics.md` with fixed-width arithmetic and floating-point policy.",
        )
        self.assertEqual(records[64]["status"], "verified")
        self.assertIn("spec/numeric-semantics.md", records[64]["evidence"])
        self.assertIn("docs/task-065-numeric-semantics.md", records[64]["evidence"])
        self.assertIn("tests/test_task_65_numeric_semantics.py", records[64]["evidence"])
        self.assertEqual(
            records[65]["definition"],
            "Write `spec/runtime-semantics.md` with startup, output, exit status, and runtime failure behavior.",
        )
        self.assertEqual(records[65]["status"], "verified")
        self.assertIn("spec/runtime-semantics.md", records[65]["evidence"])
        self.assertIn("docs/task-066-runtime-semantics.md", records[65]["evidence"])
        self.assertIn("tests/test_task_66_runtime_semantics.py", records[65]["evidence"])
        self.assertEqual(
            records[66]["definition"],
            "Create at least 100 valid source fixtures that cover every 0.1 grammar production.",
        )
        self.assertEqual(records[66]["status"], "verified")
        self.assertIn("fixtures/valid", records[66]["evidence"])
        self.assertIn("docs/task-067-valid-fixtures.json", records[66]["evidence"])
        self.assertIn("docs/task-067-valid-fixtures.md", records[66]["evidence"])
        self.assertIn("tests/test_task_67_valid_fixtures.py", records[66]["evidence"])
        self.assertEqual(
            records[67]["definition"],
            "Create at least 100 invalid fixtures with the exact expected diagnostic category and source span.",
        )
        self.assertEqual(records[67]["status"], "verified")
        self.assertIn("fixtures/invalid", records[67]["evidence"])
        self.assertIn("docs/task-068-invalid-fixtures.json", records[67]["evidence"])
        self.assertIn("docs/task-068-invalid-fixtures.md", records[67]["evidence"])
        self.assertIn("tests/test_task_68_invalid_fixtures.py", records[67]["evidence"])
        self.assertEqual(
            records[68]["definition"],
            "Create test cases for every operator-precedence pair and every associativity rule.",
        )
        self.assertEqual(records[68]["status"], "verified")
        self.assertIn("docs/task-069-precedence-associativity.json", records[68]["evidence"])
        self.assertIn("tests/test_task_69_precedence_associativity.py", records[68]["evidence"])
        self.assertIn("temporary Python Stage 0", records[68]["limitation"])
        self.assertEqual(
            records[69]["definition"],
            "Create nested conditional, nested loop, switch, recursion, and scope fixtures.",
        )
        self.assertEqual(records[69]["status"], "verified")
        self.assertIn("fixtures/task70", records[69]["evidence"])
        self.assertIn("tests/test_task_70_nested_fixtures.py", records[69]["evidence"])
        self.assertIn("temporary Python Stage 0", records[69]["limitation"])
        self.assertEqual(
            records[70]["definition"],
            "Create a language decision record for every disputed or deferred syntax/semantics point.",
        )
        self.assertEqual(records[70]["status"], "verified")
        self.assertIn("docs/task-071-language-decisions.json", records[70]["evidence"])
        self.assertIn("decisions/0014-task-071-language-decisions.md", records[70]["evidence"])
        self.assertIn("temporary Python Stage 0", records[70]["limitation"])
        self.assertEqual(
            records[71]["definition"],
            "Review the grammar for ambiguity and verify that the parser can implement it deterministically.",
        )
        self.assertEqual(records[71]["status"], "verified")
        self.assertIn("scripts/check_grammar_determinism.py", records[71]["evidence"])
        self.assertIn("tests/test_task_72_grammar_determinism.py", records[71]["evidence"])
        self.assertIn("temporary Python Stage 0", records[71]["limitation"])
        self.assertEqual(
            records[72]["definition"],
            "Freeze the Arc 0.1 language edition and reject unreviewed syntax additions until the first conformance suite passes.",
        )
        self.assertEqual(records[72]["status"], "verified")
        self.assertIn("scripts/check_edition_freeze.py", records[72]["evidence"])
        self.assertIn("tests/test_task_73_edition_freeze.py", records[72]["evidence"])
        self.assertIn("not_yet_passed", records[72]["limitation"])
        self.assertEqual(
            records[73]["definition"],
            "Finalize the documented bootstrap choice: temporary implementation-language seed compiler, or a deliberately larger assembly seed compiler.",
        )
        self.assertEqual(records[73]["status"], "verified")
        self.assertIn("docs/task-074-bootstrap-choice.md", records[73]["evidence"])
        self.assertIn("tests/test_task_74_bootstrap_choice.py", records[73]["evidence"])
        self.assertIn("does not claim native output", records[73]["limitation"])
        self.assertEqual(
            records[74]["definition"],
            "Pin the Stage 0 toolchain version and record its exact installation/build procedure.",
        )
        self.assertEqual(records[74]["status"], "verified")
        self.assertIn("docs/task-075-stage0-toolchain.md", records[74]["evidence"])
        self.assertIn("tests/test_task_75_toolchain_pin.py", records[74]["evidence"])
        self.assertIn("does not claim native output", records[74]["limitation"])
        self.assertEqual(
            records[75]["definition"],
            "Define the boundary between Stage 0 and Arc: Stage 0 may implement the compiler, but must not transpile Arc source into another high-level language.",
        )
        self.assertEqual(records[75]["status"], "verified")
        self.assertIn("docs/task-076-stage0-arc-boundary.md", records[75]["evidence"])
        self.assertIn("tests/test_task_76_stage0_arc_boundary.py", records[75]["evidence"])
        self.assertIn("does not claim native output", records[75]["limitation"])
        self.assertEqual(
            records[76]["definition"],
            "Create the `compiler/stage0` project and its build script.",
        )
        self.assertEqual(records[76]["status"], "verified")
        self.assertIn("docs/task-077-stage0-project.md", records[76]["evidence"])
        self.assertIn("tests/test_task_77_stage0_project.py", records[76]["evidence"])
        self.assertIn("does not claim native output", records[76]["limitation"])
        self.assertEqual(
            records[77]["definition"],
            "Implement command-line argument parsing for `check`, `tokens`, `ast`, `build`, `run` (only when safe/available), and `version` commands.",
        )
        self.assertEqual(records[77]["status"], "verified")
        self.assertIn("docs/task-078-cli-arguments.md", records[77]["evidence"])
        self.assertIn("tests/test_task_78_cli_arguments.py", records[77]["evidence"])
        self.assertIn("native-unavailable", records[77]["limitation"])
        self.assertEqual(
            records[78]["definition"],
            "Implement source-file loading with UTF-8 validation and clear file-read errors.",
        )
        self.assertEqual(records[78]["status"], "verified")
        self.assertIn("docs/task-079-source-file-loading.md", records[78]["evidence"])
        self.assertIn("tests/test_task_79_source_file_loading.py", records[78]["evidence"])
        self.assertIn("source-file-loading boundary", records[78]["limitation"])
        self.assertEqual(
            records[79]["definition"],
            "Implement source file identity, line/column tracking, byte offsets, and source-span data structures.",
        )
        self.assertEqual(records[79]["status"], "verified")
        self.assertIn("docs/task-080-source-mapping.md", records[79]["evidence"])
        self.assertIn("tests/test_task_80_source_mapping.py", records[79]["evidence"])
        self.assertIn("Task 792", records[79]["limitation"])
        self.assertEqual(
            records[80]["definition"],
            "Implement diagnostic categories, severity levels, error codes, and stable error-message formatting.",
        )
        self.assertEqual(records[80]["status"], "verified")
        self.assertIn("docs/task-081-diagnostics.md", records[80]["evidence"])
        self.assertIn("tests/test_task_81_diagnostics.py", records[80]["evidence"])
        self.assertIn("Task 82", records[80]["limitation"])
        self.assertEqual(records[81]["status"], "verified")
        self.assertIn("compiler/stage0/arc0/pipeline.py", records[81]["evidence"])
        self.assertEqual(
            records[81]["definition"],
            "Implement internal compiler result/error types; avoid uncontrolled process termination for ordinary source errors.",
        )
        self.assertIn("docs/task-082-compiler-results.md", records[81]["evidence"])
        self.assertIn("tests/test_task_82_compiler_results.py", records[81]["evidence"])
        self.assertIn("Stage 0 compiler result/error boundary", records[81]["limitation"])
        self.assertEqual(
            records[82]["definition"],
            "Implement a compiler configuration object for edition, target, optimization mode, output path, and diagnostics format.",
        )
        self.assertEqual(records[82]["status"], "verified")
        self.assertIn("docs/task-083-compiler-config.md", records[82]["evidence"])
        self.assertIn("tests/test_task_83_compiler_config.py", records[82]["evidence"])
        self.assertIn("Stage 0 configuration boundary", records[82]["limitation"])
        self.assertEqual(
            records[83]["definition"],
            "Implement deterministic build logs and machine-readable diagnostic output for editor integration.",
        )
        self.assertEqual(records[83]["status"], "verified")
        self.assertIn("docs/task-084-build-logs.md", records[83]["evidence"])
        self.assertIn("compiler/stage0/arc0/buildlog.py", records[83]["evidence"])
        self.assertIn("tests/test_task_84_build_logs.py", records[83]["evidence"])
        self.assertIn("Stage 0 reporting boundary", records[83]["limitation"])
        self.assertEqual(
            records[84]["definition"],
            "Add unit tests for command-line parsing, file loading, source mapping, and diagnostic formatting.",
        )
        self.assertEqual(records[84]["status"], "verified")
        self.assertIn("docs/task-085-frontend-tests.md", records[84]["evidence"])
        self.assertIn("tests/test_task_85_frontend_tests.py", records[84]["evidence"])
        self.assertIn("Stage 0 front-end test boundary", records[84]["limitation"])
        self.assertEqual(
            records[85]["definition"],
            "Add a clean-checkout build test for the Stage 0 executable.",
        )
        self.assertEqual(records[85]["status"], "verified")
        self.assertIn("docs/task-086-clean-checkout-build.md", records[85]["evidence"])
        self.assertIn("scripts/check_clean_checkout_stage0.py", records[85]["evidence"])
        self.assertIn("Stage 0", records[85]["limitation"])
        self.assertEqual(
            records[86]["definition"],
            "Define the complete token enum from `Arc.ebnf`.",
        )
        self.assertEqual(records[86]["status"], "verified")
        self.assertIn("tokens.py", records[86]["evidence"])
        self.assertIn("token-vocabulary boundary", records[86]["limitation"])
        self.assertEqual(
            records[87]["definition"],
            "Implement whitespace and newline scanning while preserving source positions.",
        )
        self.assertEqual(records[87]["status"], "verified")
        self.assertIn("task-088-whitespace-newlines.md", records[87]["evidence"])
        self.assertIn("lexer.py", records[87]["evidence"])
        self.assertIn("source-position preservation", records[87]["limitation"])
        self.assertEqual(
            records[88]["definition"],
            "Implement single-line comments and block comments, including unterminated-comment diagnostics.",
        )
        self.assertEqual(records[88]["status"], "verified")
        self.assertIn("task-089-comments.md", records[88]["evidence"])
        self.assertIn("lexer.py", records[88]["evidence"])
        self.assertIn("comment", records[88]["limitation"])
        self.assertEqual(
            records[89]["definition"],
            "Implement identifiers and case-sensitive keyword recognition.",
        )
        self.assertEqual(records[89]["status"], "verified")
        self.assertIn("task-090-identifiers-keywords.md", records[89]["evidence"])
        self.assertIn("lexer.py", records[89]["evidence"])
        self.assertIn("identifier", records[89]["limitation"])
        self.assertEqual(
            records[90]["definition"],
            "Implement numeric literals: decimal integers, other approved bases, floating-point numbers, exponents, and suffixes.",
        )
        self.assertEqual(records[90]["status"], "verified")
        self.assertIn("task-091-numeric-literals.md", records[90]["evidence"])
        self.assertIn("numeric", records[90]["limitation"])
        self.assertEqual(
            records[91]["definition"],
            "Implement string literals, escape sequences, invalid escape diagnostics, and unterminated-string diagnostics.",
        )
        self.assertEqual(records[91]["status"], "verified")
        self.assertIn("task-092-string-literals.md", records[91]["evidence"])
        self.assertIn("string", records[91]["limitation"])
        self.assertEqual(
            records[92]["definition"],
            "Implement all punctuation and grouping symbols.",
        )
        self.assertIn(records[92]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-093-punctuation.md", records[92]["evidence"])
        self.assertIn("punctuation", records[92]["limitation"])
        self.assertEqual(
            records[93]["definition"],
            "Implement all arithmetic, comparison, logical, bitwise, shift, assignment, and compound-assignment tokens selected for 0.1.",
        )
        self.assertIn(records[93]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-094-operator-tokens.md", records[93]["evidence"])
        self.assertIn("operator", records[93]["limitation"])
        self.assertEqual(
            records[94]["definition"],
            "Implement token spans and a lossless or sufficiently precise source mapping for every token.",
        )
        self.assertIn(records[94]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-095-token-spans.md", records[94]["evidence"])
        self.assertIn("source", records[94]["limitation"])
        self.assertEqual(
            records[95]["definition"],
            "Implement token-stream snapshots for golden tests.",
        )
        self.assertIn(records[95]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-096-token-stream-snapshots.md", records[95]["evidence"])
        self.assertIn("snapshot", records[95]["limitation"])
        self.assertEqual(
            records[96]["definition"],
            "Implement tests for keywords, identifiers, case sensitivity, numbers, strings, comments, operators, and semicolons.",
        )
        self.assertIn(records[96]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-097-lexical-positive-tests.md", records[96]["evidence"])
        self.assertIn("lexical", records[96]["limitation"])
        self.assertEqual(
            records[97]["definition"],
            "Implement negative tests for malformed characters, literals, comments, and invalid escape sequences.",
        )
        self.assertIn(records[97]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-098-lexical-negative-tests.md", records[97]["evidence"])
        self.assertIn("negative", records[97]["limitation"])
        self.assertEqual(
            records[98]["definition"],
            "Add fuzz tests for arbitrary byte and Unicode input; lexer must never panic or read outside bounds.",
        )
        self.assertIn(records[98]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-099-lexer-fuzz.md", records[98]["evidence"])
        self.assertIn("fuzz", records[98]["limitation"])
        self.assertEqual(
            records[99]["definition"],
            "Add a `tokens` CLI view that displays token kind, lexeme, and source span.",
        )
        self.assertEqual(records[99]["status"], "verified")
        self.assertIn("tokens CLI", records[99]["evidence"])
        self.assertEqual(
            records[100]["definition"],
            "Verify that tokenizing the entire valid and invalid fixture corpus is deterministic.",
        )
        self.assertIn(records[100]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-101-tokenization-determinism.md", records[100]["evidence"])
        self.assertIn("determin", records[100]["evidence"].lower())
        self.assertEqual(
            records[101]["definition"],
            "Define AST node types for compilation units, declarations, functions, types, blocks, statements, and expressions.",
        )
        self.assertIn(records[101]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-102-ast-node-types.md", records[101]["evidence"])
        self.assertIn("ast.py", records[101]["evidence"])
        self.assertEqual(
            records[102]["definition"],
            "Define AST source-span storage and parent/child ownership rules.",
        )
        self.assertIn(records[102]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-103-ast-spans-and-ownership.md", records[102]["evidence"])
        self.assertIn("ast.py", records[102]["evidence"])
        self.assertEqual(
            records[103]["definition"],
            "Implement primary expressions: literals, names, and parenthesized expressions.",
        )
        self.assertIn(records[103]["status"], {"implemented_not_verified", "verified"})
        self.assertIn("task-104-primary-expressions.md", records[103]["evidence"])
        self.assertIn("parse_primary", records[103]["evidence"])
        self.assertEqual(records[104]["definition"], "Implement unary expressions.")
        self.assertEqual(records[104]["status"], "verified")
        self.assertIn("task-105-unary-expressions.md", records[104]["evidence"])
        self.assertIn("parse_unary", records[104]["evidence"])
        self.assertIn("dfacee148815dc6c19d034a48165862745253257", records[104]["evidence"])
        self.assertIn("public-clone gate passed", records[104]["evidence"])
        self.assertEqual(
            records[105]["definition"],
            "Implement binary expressions using the frozen precedence and associativity table.",
        )
        self.assertEqual(records[105]["status"], "verified")
        self.assertIn("task-106-binary-expressions.md", records[105]["evidence"])
        self.assertIn("400 ordered operator pairings", records[105]["evidence"])
        self.assertIn("eb034697c2aa06650c7b78b1526457383bfbb4bf", records[105]["evidence"])
        self.assertIn("public-clone gate passed 146/146", records[105]["evidence"])
        self.assertIn("ad821bc39154dd2a83797becb88eb90f1c5a0f5c", records[105]["evidence"])
        self.assertIn("final public-clone gate passed 146/146", records[105]["evidence"])
        task107 = records[106]
        task107_manifest = json.loads((ROOT / "docs" / "task-107-assignments.json").read_text(encoding="utf-8"))
        self.assertEqual(task107["definition"], "Implement assignments and compound assignments.")
        self.assertEqual(task107["status"], "verified")
        self.assertEqual(task107["status"], task107_manifest["status"])
        self.assertIn("docs/task-107-assignments.md", task107["evidence"])
        self.assertIn("36 ordered operator pairs", task107["evidence"])
        task108 = records[107]
        task108_manifest = json.loads((ROOT / "docs" / "task-108-function-calls.json").read_text(encoding="utf-8"))
        self.assertEqual(task108["definition"], "Implement function calls and argument lists.")
        self.assertEqual(task108["status"], task108_manifest["status"])
        self.assertEqual(task108["status"], "verified")
        self.assertIn("docs/task-108-function-calls.md", task108["evidence"])
        self.assertIn("Parser.parse_postfix", task108["evidence"])
        self.assertIn("148/148 checks", task108["evidence"])
        self.assertIn("149/149 checks", task108["evidence"])
        task109 = records[108]
        task109_manifest = json.loads((ROOT / "docs" / "task-109-variable-declarations.json").read_text(encoding="utf-8"))
        self.assertEqual(task109["definition"], "Implement variable and constant declarations.")
        self.assertEqual(task109["status"], task109_manifest["status"])
        self.assertEqual(task109["status"], "verified")
        self.assertIn("docs/task-109-variable-declarations.md", task109["evidence"])
        self.assertIn("Parser.parse_variable_declaration", task109["evidence"])
        task110 = records[109]
        task110_manifest = json.loads((ROOT / "docs" / "task-110-function-declarations.json").read_text(encoding="utf-8"))
        self.assertEqual(task110["definition"], "Implement function declarations, parameters, and return annotations.")
        self.assertEqual(task110["status"], task110_manifest["status"])
        self.assertIn("docs/task-110-function-declarations.md", task110["evidence"])
        self.assertIn("Parser.parse_function_after_header", task110["evidence"])
        self.assertEqual(records[-1]["task"], 770)
        for record in records:
            self.assertTrue(record["definition"])
            self.assertTrue(record["spec_source"].startswith("Arc.md:"))
            self.assertIn(record["status"], document["status_vocabulary"])
            self.assertTrue(record["evidence"])

    def test_task_118_audit_status_matches_its_evidence_manifest(self):
        audit = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        manifest = json.loads((ROOT / "docs" / "task-118-positive-grammar-tests.json").read_text(encoding="utf-8"))
        task = audit["records"][117]
        self.assertEqual(task["task"], 118)
        self.assertEqual(task["definition"], "Add positive parser tests for every grammar production.")
        self.assertEqual(task["status"], manifest["status"])
        if manifest["status"] == "verified":
            self.assertEqual(manifest["implementation"]["covered_production_count"], 88)
            self.assertEqual(manifest["implementation"]["pending_productions"], [])
            self.assertIn("passed", manifest["verification"]["full_suite"])

    def test_part_xl_audit_preserves_the_out_of_sequence_cfg_status(self):
        text = (ROOT / "docs" / "task-audit-771-812.md").read_text(encoding="utf-8")

        self.assertIn("| 784 | Pin compiler, linker, backend, and build-tool versions. | `partially_implemented`", text)
        self.assertIn("| 791 | Implement the canonical source-file loader and encoding validation. | `implemented_not_verified`", text)
        self.assertIn("| 812 | Implement MIR construction with explicit control-flow blocks and terminators. | `completed_out_of_sequence`", text)
        self.assertIn("does not satisfy, supersede, or justify skipping", text)

    def test_sequencing_calculation_keeps_global_and_active_phase_distinct(self):
        global_audit = (ROOT / "docs" / "task-audit-1-770.md").read_text(encoding="utf-8")
        part_xl_audit = (ROOT / "docs" / "task-audit-771-812.md").read_text(encoding="utf-8")
        tracker = (ROOT / "docs" / "task-tracker.md").read_text(encoding="utf-8")

        self.assertIn("Earliest incomplete task globally:** Task **51", global_audit)
        self.assertIn("Earliest incomplete task globally:** Task **52", global_audit)
        self.assertIn("Earliest incomplete task globally:** Task **54", global_audit)
        self.assertIn("Earliest incomplete task globally:** Task **55", global_audit)
        self.assertIn("Task 56 remains the globally earliest incomplete task", global_audit)
        self.assertIn("is the earliest active, prerequisite-satisfied task", global_audit)
        self.assertIn("Arc.md:7999", global_audit)
        self.assertIn("Earliest incomplete task in the currently active Part XL phase:** Task", global_audit)
        self.assertIn("Task **777**", global_audit)
        self.assertIn("Tasks **1–48**", global_audit)
        self.assertIn("Task 25 is supported", global_audit)
        self.assertIn("implemented_not_verified", global_audit)
        self.assertIn("single global task sequence", global_audit)
        self.assertIn("global or active-phase earliest incomplete task", part_xl_audit)
        self.assertIn("Earliest incomplete globally:** Task **49**", tracker)
        self.assertIn("Earliest incomplete globally:** Task **52**", tracker)
        self.assertIn("Earliest incomplete globally:** Task **55**", tracker)
        self.assertIn("Earliest incomplete globally:** Task **56**", tracker)
        self.assertIn("Task 16 is now `verified`", tracker)
        self.assertIn("Task 7 is now", tracker)
        self.assertIn("Task 8 is now", tracker)
        self.assertIn("`verified`", tracker)
        self.assertIn("The next global task", tracker)
        self.assertIn("Task 28 is verified", tracker)
        self.assertIn("Task 29 is verified", tracker)
        self.assertIn("Task 30 is now `verified`", tracker)
        self.assertIn("Task 31 is already verified", tracker)
        self.assertIn("Task 32 is now `verified`", tracker)
        self.assertIn("Task 33 is now verified", tracker)
        self.assertIn("Task 35 is now verified", tracker)
        self.assertIn("Task 37 is now", tracker)
        self.assertIn("docs/task-037-numeric-literal-policy.md", tracker)
        self.assertIn("Task 38 is", tracker)
        self.assertIn("Task 39 is", tracker)
        self.assertIn("Task 40 is", tracker)
        self.assertIn("docs/task-040-type-membership-decisions.md", tracker)
        self.assertIn("Task 41 is verified", tracker)
        self.assertIn("Task 42 is verified", tracker)
        self.assertIn("Task 43 is now verified", tracker)
        self.assertIn("Task 44 is now `verified`", tracker)
        self.assertIn("Task 45 is now `verified`", tracker)
        self.assertIn("Task 46 is verified", tracker)
        self.assertIn("Task 47 is verified", tracker)
        self.assertIn("Task 48 is verified", tracker)
        self.assertIn("Task 49 is verified", tracker)
        self.assertIn("Task 50 is verified", tracker)
        self.assertIn("Task 51 is the next", tracker)
        self.assertIn("next global task.", tracker)
        self.assertIn("Task 55 is verified", tracker)
        self.assertIn("Earliest incomplete task globally:** Task **56", global_audit)
        self.assertIn("Task **57**", global_audit)
        self.assertIn("Task 56's exact definition authorizes deferral", global_audit)
        self.assertIn("Task 56 remains `deferred`", tracker)
        self.assertIn("Task **57**", tracker)
        self.assertIn("Earliest incomplete task globally:** Task **56", global_audit)
        self.assertIn("Task **58**", global_audit)
        self.assertIn("Task 57 is now `verified`", tracker)
        self.assertIn("Task 58 is now `verified`", tracker)
        self.assertIn("Task **59**", tracker)
        self.assertIn("Task 59 is now `verified`", tracker)
        self.assertIn("Task **60**", tracker)
        self.assertIn("Task 60 is now `verified`", tracker)
        self.assertIn("Task **61**", tracker)
        self.assertIn("Task 61 is now `verified`", tracker)
        self.assertIn("Task **62**", tracker)
        self.assertIn("Task 62 is now `verified`", tracker)
        self.assertIn("Task **63**", tracker)
        self.assertIn("Task 63 is now `verified`", tracker)
        self.assertIn("Task **64**", tracker)
        self.assertIn("Task **65**", tracker)
        self.assertIn("Task **63**", tracker)
        self.assertIn("Earliest incomplete in the currently active Part XL phase:** Task 777", tracker)
        self.assertNotIn("earliest incomplete official task\nis Task 784", tracker)

    def test_generator_requires_focused_task_16_task_21_and_task_23_tests_before_verified_audit(self):
        result = subprocess.run(
            [sys.executable, "scripts/generate_task_audit.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("wrote", result.stdout)
        document = json.loads((ROOT / "docs" / "task-audit-1-770.json").read_text(encoding="utf-8"))
        task126_manifest = json.loads((ROOT / "docs" / "task-126-json-diagnostics.json").read_text(encoding="utf-8"))
        task126_record = document["records"][125]
        self.assertEqual(task126_record["task"], 126)
        if task126_manifest["status"] == "verified":
            self.assertEqual(task126_record["status"], "verified")
            self.assertIn("tests/test_task_126_json_diagnostics.py", task126_record["evidence"])
        else:
            self.assertEqual(task126_record["status"], task126_manifest["status"])
            self.assertIn("remains unverified", task126_record["limitation"])
        task127_manifest = json.loads((ROOT / "docs" / "task-127-canonical-formatter.json").read_text(encoding="utf-8"))
        task127_record = document["records"][126]
        self.assertEqual(task127_record["task"], 127)
        if task127_manifest["status"] == "verified":
            self.assertEqual(task127_record["status"], "verified")
            self.assertIn("tests/test_task_127_canonical_formatter.py", task127_record["evidence"])
        else:
            self.assertEqual(task127_record["status"], task127_manifest["status"])
            self.assertIn("remains unverified", task127_record["limitation"])
        self.assertEqual(document["records"][127]["task"], 128)
        task128_manifest = json.loads((ROOT / "docs" / "task-128-formatter-preservation.json").read_text(encoding="utf-8"))
        task128_record = document["records"][127]
        if task128_manifest["status"] == "verified":
            self.assertEqual(task128_record["status"], "verified")
            self.assertIn("tests/test_task_128_formatter_semantics.py", task128_record["evidence"])
        else:
            self.assertEqual(task128_record["status"], task128_manifest["status"])
            self.assertIn("remains unverified", task128_record["limitation"])
        self.assertEqual(document["records"][128]["task"], 129)
        task129_manifest = json.loads((ROOT / "docs" / "task-129-formatter-idempotence.json").read_text(encoding="utf-8"))
        task129_record = document["records"][128]
        if task129_manifest["status"] == "verified":
            self.assertEqual(task129_record["status"], "verified")
            self.assertIn("tests/test_task_129_formatter_idempotence.py", task129_record["evidence"])
        else:
            self.assertEqual(task129_record["status"], task129_manifest["status"])
            self.assertIn("remains unverified", task129_record["limitation"])
        self.assertEqual(document["records"][129]["task"], 130)
        task130_manifest = json.loads((ROOT / "docs" / "task-130-formatter-round-trip.json").read_text(encoding="utf-8"))
        task130_record = document["records"][129]
        if task130_manifest["status"] == "verified":
            self.assertEqual(task130_record["status"], "verified")
            self.assertIn("tests/test_task_130_formatter_round_trip.py", task130_record["evidence"])
        else:
            self.assertEqual(task130_record["status"], task130_manifest["status"])
            self.assertIn("remains unverified", task130_record["limitation"])
        self.assertEqual(document["records"][130]["task"], 131)
        task131_manifest = json.loads((ROOT / "docs" / "task-131-formatter-cli.json").read_text(encoding="utf-8"))
        task131_record = document["records"][130]
        if task131_manifest["status"] == "verified":
            self.assertEqual(task131_record["status"], "verified")
            self.assertIn("tests/test_task_131_formatter_cli.py", task131_record["evidence"])
        else:
            self.assertEqual(task131_record["status"], task131_manifest["status"])
            self.assertIn("remains unverified", task131_record["limitation"])
        self.assertEqual(document["records"][131]["task"], 132)
        task132_manifest = json.loads((ROOT / "docs" / "task-132-diagnostic-regressions.json").read_text(encoding="utf-8"))
        task132_record = document["records"][131]
        if task132_manifest["status"] == "verified":
            self.assertEqual(task132_record["status"], "verified")
            self.assertIn("tests/test_task_132_diagnostic_regressions.py", task132_record["evidence"])
            self.assertIn("all 100 invalid", task132_record["evidence"])
        else:
            self.assertEqual(task132_record["status"], task132_manifest["status"])
            self.assertIn("remains unverified", task132_record["limitation"])
        self.assertEqual(document["records"][132]["task"], 133)
        task133_manifest = json.loads((ROOT / "docs" / "task-133-symbol-tables.json").read_text(encoding="utf-8"))
        task133_record = document["records"][132]
        if task133_manifest["status"] == "verified":
            self.assertEqual(task133_record["status"], "verified")
            self.assertIn("tests/test_task_133_symbol_tables.py", task133_record["evidence"])
            self.assertIn("nearest-first", task133_record["evidence"])
        else:
            self.assertEqual(task133_record["status"], task133_manifest["status"])
            self.assertIn("remains unverified", task133_record["limitation"])
        self.assertEqual(document["records"][133]["task"], 134)
        task134_manifest = json.loads((ROOT / "docs" / "task-134-declaration-registration.json").read_text(encoding="utf-8"))
        task134_record = document["records"][133]
        if task134_manifest["status"] == "verified":
            self.assertEqual(task134_record["status"], "verified")
            self.assertIn("tests/test_task_134_declaration_registration.py", task134_record["evidence"])
            self.assertIn("forward calls", task134_record["evidence"])
        else:
            self.assertEqual(task134_record["status"], task134_manifest["status"])
            self.assertIn("remains unverified", task134_record["limitation"])
        self.assertEqual(document["records"][136]["task"], 137)
        task137_manifest = json.loads((ROOT / "docs" / "task-137-declaration-before-use.json").read_text(encoding="utf-8"))
        task137_record = document["records"][136]
        if task137_manifest["status"] == "verified":
            self.assertEqual(task137_record["status"], "verified")
            self.assertIn("tests/test_task_137_declaration_before_use.py", task137_record["evidence"])
            self.assertIn("ARC324", task137_record["evidence"])
            self.assertIn("ARC353", task137_record["evidence"])
            self.assertIn("forward calls", task137_record["evidence"])
        else:
            self.assertEqual(task137_record["status"], task137_manifest["status"])
            self.assertIn("remains unverified", task137_record["limitation"])
        self.assertEqual(document["records"][137]["task"], 138)
        task138_manifest = json.loads((ROOT / "docs" / "task-138-var-const-mutability.json").read_text(encoding="utf-8"))
        task138_record = document["records"][137]
        if task138_manifest["status"] == "verified":
            self.assertEqual(task138_record["status"], "verified")
            self.assertIn("tests/test_task_138_var_const_mutability.py", task138_record["evidence"])
            self.assertIn("ARC345", task138_record["evidence"])
            self.assertIn("all five compound", task138_record["evidence"])
        else:
            self.assertEqual(task138_record["status"], task138_manifest["status"])
            self.assertIn("remains unverified", task138_record["limitation"])
        self.assertEqual(document["records"][138]["task"], 139)
        self.assertEqual(document["records"][138]["definition"], "Implement parameter binding and argument-count checking.")
        task139_manifest = json.loads((ROOT / "docs" / "task-139-parameter-binding.json").read_text(encoding="utf-8"))
        task139_record = document["records"][138]
        if task139_manifest["status"] == "verified":
            self.assertEqual(task139_record["status"], "verified")
            self.assertIn("tests/test_task_139_parameter_binding.py", task139_record["evidence"])
            self.assertIn("ARC341", task139_record["evidence"])
            self.assertIn("ARC307", task139_record["evidence"])
            self.assertIn("ARC342", task139_record["evidence"])
        else:
            self.assertEqual(task139_record["status"], task139_manifest["status"])
            self.assertIn("remains unverified", task139_record["limitation"])
        self.assertEqual(document["records"][139]["task"], 140)
        self.assertEqual(document["records"][139]["definition"], "Implement return-path analysis for non-unit functions.")
        task140_manifest = json.loads((ROOT / "docs" / "task-140-return-path-analysis.json").read_text(encoding="utf-8"))
        task140_record = document["records"][139]
        if task140_manifest["status"] == "verified":
            self.assertEqual(task140_record["status"], "verified")
            self.assertIn("tests/test_task_140_return_paths.py", task140_record["evidence"])
            self.assertIn("ARC308", task140_record["evidence"])
            self.assertIn("break", task140_record["evidence"])
        else:
            self.assertEqual(task140_record["status"], task140_manifest["status"])
            self.assertIn("remains unverified", task140_record["limitation"])
        self.assertEqual(document["records"][140]["task"], 141)
        self.assertEqual(document["records"][140]["definition"], "Implement definite initialization analysis for local variables.")
        task141_manifest = json.loads((ROOT / "docs" / "task-141-definite-initialization.json").read_text(encoding="utf-8"))
        task141_record = document["records"][140]
        if task141_manifest["status"] == "verified":
            self.assertEqual(task141_record["status"], "verified")
            self.assertIn("tests/test_task_141_definite_initialization.py", task141_record["evidence"])
            self.assertIn("ARC353", task141_record["evidence"])
            self.assertIn("initializer", task141_record["evidence"])
        else:
            self.assertEqual(task141_record["status"], task141_manifest["status"])
            self.assertIn("remains unverified", task141_record["limitation"])
        self.assertEqual(document["records"][141]["task"], 142)
        self.assertEqual(document["records"][141]["definition"], "Implement unreachable-code warnings and invalid control-flow errors.")
        task142_manifest = json.loads((ROOT / "docs" / "task-142-unreachable-control-flow.json").read_text(encoding="utf-8"))
        task142_record = document["records"][141]
        if task142_manifest["status"] == "verified":
            self.assertEqual(task142_record["status"], "verified")
            self.assertIn("tests/test_task_142_unreachable_control_flow.py", task142_record["evidence"])
            self.assertIn("ARC360", task142_record["evidence"])
            self.assertIn("ARC316", task142_record["evidence"])
        else:
            self.assertEqual(task142_record["status"], task142_manifest["status"])
            self.assertIn("remains unverified", task142_record["limitation"])
        self.assertEqual(document["records"][142]["task"], 143)
        self.assertEqual(document["records"][142]["definition"], "Validate `break` and `continue` only inside loop contexts; reject them when used merely to terminate a switch or switch option.")
        task143_manifest = json.loads((ROOT / "docs" / "task-143-loop-only-transfers.json").read_text(encoding="utf-8"))
        task143_record = document["records"][142]
        if task143_manifest["status"] == "verified":
            self.assertEqual(task143_record["status"], "verified")
            self.assertIn("tests/test_task_143_loop_only_transfers.py", task143_record["evidence"])
            self.assertIn("ARC316", task143_record["evidence"])
            self.assertIn("nearest-loop", task143_record["evidence"])
        else:
            self.assertEqual(task143_record["status"], task143_manifest["status"])
            self.assertIn("remains unverified", task143_record["limitation"])
        self.assertEqual(document["records"][143]["task"], 144)
        self.assertEqual(document["records"][143]["definition"], "Validate `return` only inside function bodies and match the declared return type.")
        task144_manifest = json.loads((ROOT / "docs" / "task-144-return-validation.json").read_text(encoding="utf-8"))
        task144_record = document["records"][143]
        if task144_manifest["status"] == "verified":
            self.assertEqual(task144_record["status"], "verified")
            self.assertIn("tests/test_task_144_return_validation.py", task144_record["evidence"])
            self.assertIn("ARC309", task144_record["evidence"])
            self.assertIn("ARC310–ARC312", task144_record["evidence"])
        else:
            self.assertEqual(task144_record["status"], task144_manifest["status"])
            self.assertIn("remains unverified", task144_record["limitation"])
        self.assertEqual(document["records"][144]["task"], 145)
        self.assertEqual(document["records"][144]["definition"], "Validate switch options, duplicates, default count, and option value compatibility.")
        task145_manifest = json.loads((ROOT / "docs" / "task-145-switch-validation.json").read_text(encoding="utf-8"))
        task145_record = document["records"][144]
        if task145_manifest["status"] == "verified":
            self.assertEqual(task145_record["status"], "verified")
            self.assertIn("tests/test_task_145_switch_validation.py", task145_record["evidence"])
            self.assertIn("ARC230/ARC262", task145_record["evidence"])
            self.assertIn("ARC313", task145_record["evidence"])
            self.assertIn("ARC314", task145_record["evidence"])
        else:
            self.assertEqual(task145_record["status"], task145_manifest["status"])
            self.assertIn("remains unverified", task145_record["limitation"])
        self.assertEqual(document["records"][15]["status"], "verified")
        self.assertEqual(document["records"][16]["status"], "verified")
        self.assertEqual(document["records"][17]["status"], "verified")
        self.assertEqual(document["records"][20]["status"], "verified")
        self.assertEqual(document["records"][21]["status"], "verified")
        self.assertEqual(document["records"][22]["status"], "verified")
        self.assertEqual(document["records"][23]["status"], "verified")
        self.assertEqual(document["records"][24]["status"], "verified")
        self.assertEqual(document["records"][25]["status"], "verified")
        self.assertEqual(document["records"][26]["status"], "verified")
        self.assertEqual(document["records"][40]["status"], "verified")
        self.assertEqual(document["records"][41]["status"], "verified")
        self.assertEqual(document["records"][42]["status"], "verified")
        self.assertEqual(document["records"][41]["status"], "verified")
        self.assertEqual(document["records"][63]["status"], "verified")
        self.assertEqual(document["records"][64]["status"], "verified")


if __name__ == "__main__":
    unittest.main()
