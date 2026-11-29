# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass

from .ast import Program
from .diagnostics import DiagnosticBag, RuntimeFailure
from .evaluator import EvaluationResult, Evaluator
from .lexer import Lexer
from .parser import Parser
from .semantics import Checker
from .source import SourceFile
from .tokens import Token


@dataclass
class CompileResult:
    source: SourceFile
    tokens: list[Token]
    program: Program
    diagnostics: DiagnosticBag

    @property
    def ok(self) -> bool:
        return not self.diagnostics.has_errors


def compile_source(text: str, path: str = "<memory>") -> CompileResult:
    source = SourceFile(path, text)
    diagnostics = DiagnosticBag()
    tokens = Lexer(source, diagnostics).tokenize()
    program = Parser(tokens, diagnostics).parse()
    Checker(diagnostics).check(program)
    return CompileResult(source, tokens, program, diagnostics)


def run_source(
    text: str,
    path: str = "<memory>",
    input_fn=None,
    output=None,
    step_limit: int = 100_000,
    recursion_limit: int = 256,
) -> tuple[CompileResult, EvaluationResult | None, RuntimeFailure | None]:
    result = compile_source(text, path)
    if not result.ok:
        return result, None, None
    evaluator = Evaluator(result.program, input_fn=input_fn, output=output, step_limit=step_limit, recursion_limit=recursion_limit)
    try:
        return result, evaluator.run(), None
    except RuntimeFailure as failure:
        return result, None, failure
