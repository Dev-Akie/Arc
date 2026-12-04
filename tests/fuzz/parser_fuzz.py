# SPDX-License-Identifier: Apache-2.0
"""Bounded deterministic fuzzing for the Stage 0 parser boundary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from compiler.stage0.arc0.diagnostics import DiagnosticBag
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.parser import Parser
from compiler.stage0.arc0.source import SourceFile, SourceSpan
from tests.fuzz.lexer_fuzz import iter_byte_inputs, iter_unicode_inputs


REPORT_SCHEMA = "arc-task-120-parser-fuzz-report-v1"


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def _check_span(span: SourceSpan, source: SourceFile, label: str) -> None:
    _require(span.source is source, f"{label}: span source identity changed")
    _require(0 <= span.start <= span.end <= len(source.text), f"{label}: character span is out of bounds")
    _require(0 <= span.start_byte <= span.end_byte <= source.byte_length, f"{label}: UTF-8 span is out of bounds")
    _require(source.text[span.start:span.end] == span.lexeme, f"{label}: span lexeme does not round-trip")
    _require(source.byte_offset_at(span.start) == span.start_byte, f"{label}: start byte is not a boundary")
    _require(source.byte_offset_at(span.end) == span.end_byte, f"{label}: end byte is not a boundary")
    _require(span.line >= 1 and span.column >= 1, f"{label}: invalid line/column")


def _parse_case(text: str, label: str) -> tuple[int, int]:
    source = SourceFile(label, text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    _require(tokens and tokens[-1].kind == "EOF", f"{label}: lexer did not terminate with EOF")
    _require(sum(token.kind == "EOF" for token in tokens) == 1, f"{label}: EOF token is not unique")
    for index, token in enumerate(tokens):
        _check_span(token.span, source, f"{label}: token {index}")

    program = Parser(tokens, diagnostics).parse()
    _require(program is not None, f"{label}: parser returned no program")
    if program.span is not None:
        _check_span(program.span, source, f"{label}: program")
    for index, diagnostic in enumerate(diagnostics.items):
        if diagnostic.span is not None:
            _check_span(diagnostic.span, source, f"{label}: diagnostic {index}")
    return len(tokens), len(diagnostics.items)


def _hostile_sources(depth: int) -> dict[str, str]:
    nested_parentheses = "(" * depth + "0" + ")" * depth
    nested_unary = "!" * depth + "true"
    nested_assignment = "=".join(["value"] * (depth + 1))
    nested_blocks = "{ " * depth + "return 0;" + " };" * depth
    return {
        "parentheses": f"public int main() {{ return {nested_parentheses}; }};",
        "unary": f"public bool main() {{ return {nested_unary}; }};",
        "assignment": f"public int main() {{ {nested_assignment}; return 0; }};",
        "blocks": f"public int main() {{ {nested_blocks} return 0; }};",
    }


def run_campaign(manifest: dict[str, Any]) -> dict[str, Any]:
    """Parse bounded arbitrary byte, Unicode, and hostile-depth inputs."""

    bounds = manifest["bounds"]
    seeds = manifest["seeds"]
    failures: list[dict[str, str]] = []
    tokens_observed = 0
    diagnostics_observed = 0
    parsed_cases = 0

    cases: list[tuple[str, str]] = []
    for index, data in iter_byte_inputs(seeds["bytes"], bounds["byte_case_count"], bounds["max_source_length"]):
        cases.append((f"parser-fuzz-bytes-{index}.Arc", data.decode("utf-8", errors="replace")))
    for index, text in iter_unicode_inputs(seeds["unicode"], bounds["unicode_case_count"], bounds["max_source_length"]):
        cases.append((f"parser-fuzz-unicode-{index}.Arc", text))
    for shape, text in _hostile_sources(bounds["hostile_depth"]).items():
        cases.append((f"parser-fuzz-hostile-{shape}.Arc", text))

    for label, text in cases:
        try:
            token_count, diagnostic_count = _parse_case(text, label)
        except Exception as error:  # noqa: BLE001 - any host failure is a fuzz finding.
            failures.append({"input": label, "error": f"{type(error).__name__}: {error}"})
            continue
        parsed_cases += 1
        tokens_observed += token_count
        diagnostics_observed += diagnostic_count

    return {
        "schema": REPORT_SCHEMA,
        "seeds": {"bytes": seeds["bytes"], "unicode": seeds["unicode"]},
        "byte_cases": bounds["byte_case_count"],
        "unicode_cases": bounds["unicode_case_count"],
        "hostile_cases": len(manifest["adversarial_shapes"]),
        "max_source_length": bounds["max_source_length"],
        "max_parser_nesting_depth": bounds["max_parser_nesting_depth"],
        "parsed_cases": parsed_cases,
        "tokens_observed": tokens_observed,
        "diagnostics_observed": diagnostics_observed,
        "failures": failures,
        "all_cases_passed": not failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("docs/task-120-parser-fuzz.json"))
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    report = run_campaign(manifest)
    serialized = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(serialized, encoding="utf-8")
    print(serialized, end="")
    return 0 if report["all_cases_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
