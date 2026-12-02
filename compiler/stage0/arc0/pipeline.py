# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterable, TypeVar

from .ast import Program
from .diagnostics import CompilerError, DiagnosticBag, DiagnosticSeverity, RuntimeFailure
from .evaluator import EvaluationResult, Evaluator
from .lexer import Lexer
from .parser import Parser
from .semantics import Checker
from .source import SourceFile
from .tokens import Token


T = TypeVar("T")


class CompilerResult(Generic[T]):
    """A library-level compiler outcome that never exits the host process."""

    def __init__(self, value: T | None, errors: Iterable[CompilerError] = ()) -> None:
        self.value = value
        self.errors = tuple(errors)

    @property
    def ok(self) -> bool:
        return not self.errors

    @property
    def error(self) -> CompilerError | None:
        return self.errors[0] if self.errors else None

    @classmethod
    def success(cls, value: T) -> "CompilerResult[T]":
        return cls(value)

    @classmethod
    def failure(cls, error: CompilerError | Iterable[CompilerError]) -> "CompilerResult[T]":
        errors = (error,) if isinstance(error, CompilerError) else tuple(error)
        if not errors:
            raise ValueError("a failed compiler result requires at least one error")
        return cls(None, errors)


@dataclass
class CompileResult(CompilerResult[Program]):
    source: SourceFile
    tokens: list[Token]
    program: Program
    diagnostics: DiagnosticBag

    def __post_init__(self) -> None:
        errors = tuple(
            CompilerError.from_diagnostic(item)
            for item in self.diagnostics.items
            if item.severity == DiagnosticSeverity.ERROR
        )
        CompilerResult.__init__(self, self.program if not errors else None, errors)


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
