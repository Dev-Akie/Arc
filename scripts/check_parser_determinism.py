# SPDX-License-Identifier: Apache-2.0
"""Verify Task 121 parser determinism across independent Python processes."""

from __future__ import annotations

import argparse
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from compiler.stage0.arc0.ast import ast_children, ast_to_data  # noqa: E402
from compiler.stage0.arc0.diagnostics import DiagnosticBag  # noqa: E402
from compiler.stage0.arc0.lexer import Lexer  # noqa: E402
from compiler.stage0.arc0.parser import Parser  # noqa: E402
from compiler.stage0.arc0.source import SourceFile  # noqa: E402
from tests.test_task_118_positive_grammar import POSITIVE_CASES  # noqa: E402
from tests.test_task_119_negative_parser import NEGATIVE_CASES  # noqa: E402


TASK_DEFINITION = "Verify parser determinism and AST equivalence across repeated runs."
REPORT = ROOT / "docs" / "task-121-parser-determinism-report.json"
HASH_SEEDS = (0, 120121)


def canonical_digest(value: Any) -> str:
    encoded = json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def parser_span_tree(node: Any) -> dict[str, Any]:
    span = getattr(node, "span", None)
    if span is None:
        span_data = None
    else:
        span_data = {
            "source": span.source.identity,
            "start": span.start,
            "end": span.end,
            "line": span.line,
            "column": span.column,
            "end_line": span.display_end_line,
            "end_column": span.display_end_column,
            "start_byte": span.start_byte_offset,
            "end_byte": span.end_byte_offset,
            "lexeme": span.lexeme,
        }
    return {
        "node": type(node).__name__,
        "span": span_data,
        "children": [parser_span_tree(child) for child in ast_children(node)],
    }


def parser_cases() -> list[dict[str, Any]]:
    cases: list[dict[str, Any]] = []
    for production, sources in POSITIVE_CASES.items():
        for index, text in enumerate(sources):
            cases.append(
                {
                    "id": f"positive:{production}:{index}",
                    "category": "positive",
                    "text": text,
                    "expected_ok": True,
                    "expected_diagnostic": None,
                }
            )
    for category, negative_cases in NEGATIVE_CASES.items():
        for index, (text, expected_code, _marker) in enumerate(negative_cases):
            cases.append(
                {
                    "id": f"negative:{category}:{index}",
                    "category": category,
                    "text": text,
                    "expected_ok": False,
                    "expected_diagnostic": expected_code,
                }
            )
    return cases


def run_worker() -> int:
    rows: list[dict[str, Any]] = []
    failures: list[dict[str, str]] = []
    for case in parser_cases():
        case_id = case["id"]
        source = SourceFile(f"Task121_{case_id.replace(':', '_')}.Arc", case["text"])
        diagnostics = DiagnosticBag()
        try:
            tokens = Lexer(source, diagnostics).tokenize()
            program = Parser(tokens, diagnostics).parse()
            diagnostic_data = [item.to_dict() for item in diagnostics.items]
            diagnostic_codes = [item.code for item in diagnostics.items]
            observed_ok = program is not None and not diagnostic_data
            ast_data = ast_to_data(program)
            spans_data = parser_span_tree(program)
            row = {
                "id": case_id,
                "category": case["category"],
                "expected_ok": case["expected_ok"],
                "observed_ok": observed_ok,
                "expected_diagnostic": case["expected_diagnostic"],
                "diagnostic_codes": diagnostic_codes,
                "ast_sha256": canonical_digest(ast_data),
                "spans_sha256": canonical_digest(spans_data),
                "diagnostics_sha256": canonical_digest(diagnostic_data),
            }
            if observed_ok != case["expected_ok"]:
                failures.append(
                    {
                        "case": case_id,
                        "reason": f"expected parse_ok={case['expected_ok']}, observed {observed_ok}",
                    }
                )
            expected_code = case["expected_diagnostic"]
            if expected_code is not None and expected_code not in diagnostic_codes:
                failures.append(
                    {
                        "case": case_id,
                        "reason": f"expected diagnostic {expected_code}; observed {diagnostic_codes}",
                    }
                )
        except Exception as error:  # A parser exception is evidence of a failed case.
            row = {
                "id": case_id,
                "category": case["category"],
                "expected_ok": case["expected_ok"],
                "observed_ok": False,
                "expected_diagnostic": case["expected_diagnostic"],
                "diagnostic_codes": [],
                "exception": f"{type(error).__name__}: {error}",
            }
            failures.append({"case": case_id, "reason": row["exception"]})
        rows.append(row)

    print(json.dumps({"cases": rows, "failures": failures}, sort_keys=True))
    return 0 if not failures else 1


def run_independent_process(seed: int) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    environment = os.environ.copy()
    environment["PYTHONHASHSEED"] = str(seed)
    environment["PYTHONIOENCODING"] = "utf-8"
    existing_path = environment.get("PYTHONPATH")
    environment["PYTHONPATH"] = str(ROOT) if not existing_path else str(ROOT) + os.pathsep + existing_path
    result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--worker"],
        cwd=ROOT,
        env=environment,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        try:
            worker_data = json.loads(result.stdout)
            failures = worker_data.get("failures", [])
            cases = worker_data.get("cases", [])
        except json.JSONDecodeError:
            failures = [{"case": "<worker>", "reason": (result.stderr or result.stdout).strip()}]
            cases = []
        return cases, failures or [{"case": "<worker>", "reason": f"worker exited {result.returncode}"}]
    try:
        worker_data = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        return [], [{"case": "<worker>", "reason": f"worker emitted invalid JSON: {error}"}]
    return worker_data["cases"], worker_data["failures"]


def build_report() -> dict[str, Any]:
    outputs = [run_independent_process(seed) for seed in HASH_SEEDS]
    first_rows, first_failures = outputs[0]
    second_rows, second_failures = outputs[1]
    first_by_id = {row["id"]: row for row in first_rows}
    second_by_id = {row["id"]: row for row in second_rows}
    failures = [*first_failures, *second_failures]
    mismatches: list[dict[str, str]] = []
    cases: list[dict[str, Any]] = []
    expected_ids = [case["id"] for case in parser_cases()]
    for case_id in expected_ids:
        left = first_by_id.get(case_id)
        right = second_by_id.get(case_id)
        if left is None or right is None:
            mismatches.append({"case": case_id, "reason": "case missing from one independent run"})
            continue
        ast_equal = left.get("ast_sha256") == right.get("ast_sha256")
        spans_equal = left.get("spans_sha256") == right.get("spans_sha256")
        diagnostics_equal = left.get("diagnostics_sha256") == right.get("diagnostics_sha256")
        same_outcome = (
            left.get("expected_ok") == right.get("expected_ok")
            and left.get("observed_ok") == right.get("observed_ok")
            and left.get("diagnostic_codes") == right.get("diagnostic_codes")
        )
        if not (ast_equal and spans_equal and diagnostics_equal and same_outcome):
            mismatches.append({"case": case_id, "reason": "AST, spans, diagnostics, or outcome differs"})
        cases.append(
            {
                "id": case_id,
                "category": left.get("category"),
                "expected_ok": left.get("expected_ok"),
                "observed_ok": left.get("observed_ok"),
                "expected_diagnostic": left.get("expected_diagnostic"),
                "diagnostic_codes": left.get("diagnostic_codes", []),
                "ast_sha256": left.get("ast_sha256"),
                "spans_sha256": left.get("spans_sha256"),
                "diagnostics_sha256": left.get("diagnostics_sha256"),
                "ast_equal": ast_equal,
                "spans_equal": spans_equal,
                "diagnostics_equal": diagnostics_equal,
                "expected_outcome_observed": left.get("expected_ok") == left.get("observed_ok"),
            }
        )

    positive_count = sum(case["category"] == "positive" for case in parser_cases())
    negative_count = len(parser_cases()) - positive_count
    return {
        "schema": "arc-task-121-parser-determinism-report-v1",
        "task": 121,
        "definition": TASK_DEFINITION,
        "generated_on": date.today().isoformat(),
        "scope": "Temporary Python Stage 0 lexer/parser only; no evaluator or native compilation is invoked.",
        "hash_seeds": list(HASH_SEEDS),
        "independent_process_count": len(HASH_SEEDS),
        "positive_cases": positive_count,
        "negative_cases": negative_count,
        "case_count": len(cases),
        "cases": cases,
        "mismatches": mismatches,
        "failures": failures,
        "all_cases_equivalent": (
            len(cases) == len(expected_ids)
            and not mismatches
            and not failures
            and all(
                case["ast_equal"]
                and case["spans_equal"]
                and case["diagnostics_equal"]
                and case["expected_outcome_observed"]
                for case in cases
            )
        ),
    }


def main() -> int:
    argument_parser = argparse.ArgumentParser(description=__doc__)
    argument_parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    argument_parser.add_argument("--report", type=Path, default=REPORT)
    arguments = argument_parser.parse_args()
    if arguments.worker:
        return run_worker()

    report = build_report()
    report_path = arguments.report if arguments.report.is_absolute() else ROOT / arguments.report
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        "Task 121 parser determinism: "
        f"{report['case_count']} cases, {report['independent_process_count']} independent processes, "
        f"{len(report['mismatches'])} mismatches, {len(report['failures'])} failures, "
        f"all_cases_equivalent={report['all_cases_equivalent']}"
    )
    return 0 if report["all_cases_equivalent"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
