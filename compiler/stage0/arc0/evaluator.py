# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, TextIO

from .ast import (
    ArrayLiteral,
    Assign,
    Binary,
    Block,
    BreakStmt,
    Call,
    Conversion,
    ContinueStmt,
    DoWhileStmt,
    ExprStmt,
    FunctionDecl,
    IfStmt,
    Index,
    Literal,
    Member,
    Name,
    Program,
    RepeatEachStmt,
    RepeatRangeStmt,
    ReturnStmt,
    SwitchStmt,
    Unary,
    VarDecl,
    WhileStmt,
)
from .diagnostics import RuntimeFailure
from .parser import Parser
from .lexer import Lexer, find_interpolation_end
from .source import SourceFile


MIN_INT = -(2**63)
MAX_INT = 2**63 - 1


class ReturnSignal(Exception):
    def __init__(self, value) -> None:
        self.value = value


class BreakSignal(Exception):
    pass


class ContinueSignal(Exception):
    pass


@dataclass
class Binding:
    value: object
    mutable: bool


class Environment:
    def __init__(self, parent: "Environment | None" = None) -> None:
        self.parent = parent
        self.values: dict[str, Binding] = {}

    def define(self, name: str, value: object, mutable: bool) -> None:
        self.values[name] = Binding(value, mutable)

    def lookup(self, name: str) -> tuple["Environment", Binding] | None:
        current: Environment | None = self
        while current is not None:
            if name in current.values:
                return current, current.values[name]
            current = current.parent
        return None

    def get(self, name: str, span=None):
        found = self.lookup(name)
        if found is None:
            raise RuntimeFailure("ARC400", f"unknown runtime name `{name}`", span)
        return found[1].value

    def set(self, name: str, value: object, span=None) -> None:
        found = self.lookup(name)
        if found is None:
            raise RuntimeFailure("ARC401", f"unknown assignment target `{name}`", span)
        _, binding = found
        if not binding.mutable:
            raise RuntimeFailure("ARC402", f"cannot assign to immutable binding `{name}`", span)
        binding.value = value


@dataclass(frozen=True)
class EvaluationResult:
    output: str
    exit_code: int


class Evaluator:
    def __init__(
        self,
        program: Program,
        input_fn: Callable[[str], str] | None = None,
        output: TextIO | None = None,
        step_limit: int = 100_000,
        recursion_limit: int = 256,
    ) -> None:
        self.program = program
        self.input_fn = input_fn or input
        self.output_stream = output
        self.output_buffer: list[str] = []
        self.functions = {item.name: item for item in program.declarations if isinstance(item, FunctionDecl)}
        self.global_env = Environment()
        self.step_limit = step_limit
        self.steps = 0
        self.recursion_limit = recursion_limit
        self.depth = 0

    def run(self) -> EvaluationResult:
        for declaration in self.program.declarations:
            if isinstance(declaration, VarDecl):
                value = self.evaluate(declaration.initializer, self.global_env)
                self.global_env.define(declaration.name, value, not declaration.is_const)
        if "main" not in self.functions:
            raise RuntimeFailure("ARC403", "program has no `main` function")
        value = self.call_function("main", [], self.functions["main"].span)
        if not isinstance(value, int) or isinstance(value, bool):
            raise RuntimeFailure("ARC404", "`main` did not return an integer exit code", self.functions["main"].span)
        return EvaluationResult("".join(self.output_buffer), value)

    def execute_block(self, block: Block, parent: Environment) -> None:
        env = Environment(parent)
        for statement in block.statements:
            self.execute(statement, env)

    def execute(self, statement: object, env: Environment) -> None:
        self.tick(getattr(statement, "span", None))
        if isinstance(statement, VarDecl):
            value = self.evaluate(statement.initializer, env)
            env.define(statement.name, value, not statement.is_const)
            return
        if isinstance(statement, ExprStmt):
            self.evaluate(statement.expression, env)
            return
        if isinstance(statement, ReturnStmt):
            raise ReturnSignal(None if statement.expression is None else self.evaluate(statement.expression, env))
        if isinstance(statement, Block):
            self.execute_block(statement, env)
            return
        if isinstance(statement, IfStmt):
            for condition, body in statement.branches:
                if self.truthy(self.evaluate(condition, env)):
                    self.execute_block(body, env)
                    return
            if statement.else_block is not None:
                self.execute_block(statement.else_block, env)
            return
        if isinstance(statement, SwitchStmt):
            switch_value = self.evaluate(statement.expression, env)
            for option in statement.options:
                if any(self.values_equal(switch_value, self.evaluate(pattern, env)) for pattern in option.patterns):
                    if option.guard is None or self.truthy(self.evaluate(option.guard, env)):
                        self.execute_block(option.body, env)
                        return
            if statement.default_block is not None:
                self.execute_block(statement.default_block, env)
            return
        if isinstance(statement, RepeatRangeStmt):
            start = self.require_int(self.evaluate(statement.start, env), statement.start.span)
            end = self.require_int(self.evaluate(statement.end, env), statement.end.span)
            if statement.step is None:
                step = 1 if start <= end else -1
            else:
                step = self.require_int(self.evaluate(statement.step, env), statement.step.span)
            if step == 0:
                raise RuntimeFailure("ARC405", "repeat step cannot be zero", statement.span)
            if start < end and step < 0 or start > end and step > 0:
                raise RuntimeFailure("ARC406", "repeat step must move toward the endpoint", statement.span)
            current = start
            while (step > 0 and current <= end) or (step < 0 and current >= end):
                loop_env = Environment(env)
                loop_env.define(statement.name, current, False)
                try:
                    self.execute_block(statement.body, loop_env)
                except ContinueSignal:
                    pass
                except BreakSignal:
                    break
                # The endpoint is inclusive, but advancing after the final
                # value is not part of the loop.  Avoid both an unnecessary
                # overflow at INT64_MAX/INT64_MIN and an overflow when the
                # next mathematical value would already be outside the
                # requested range (for example, max-1 to max step 2).
                if (step > 0 and current >= end) or (step < 0 and current <= end):
                    break
                candidate = current + step
                if (step > 0 and candidate > end) or (step < 0 and candidate < end):
                    break
                current = self.checked_int(candidate, statement.span)
                self.tick(statement.span)
            return
        if isinstance(statement, RepeatEachStmt):
            iterable = self.evaluate(statement.iterable, env)
            if not isinstance(iterable, list):
                raise RuntimeFailure("ARC407", "repeat-each value is not an array", statement.iterable.span)
            for index, value in enumerate(list(iterable)):
                loop_env = Environment(env)
                loop_env.define(statement.name, value, False)
                if statement.index_name:
                    loop_env.define(statement.index_name, index, False)
                try:
                    self.execute_block(statement.body, loop_env)
                except ContinueSignal:
                    continue
                except BreakSignal:
                    break
                self.tick(statement.span)
            return
        if isinstance(statement, WhileStmt):
            while self.truthy(self.evaluate(statement.condition, env)):
                try:
                    self.execute_block(statement.body, env)
                except ContinueSignal:
                    pass
                except BreakSignal:
                    break
                self.tick(statement.span)
            return
        if isinstance(statement, DoWhileStmt):
            while True:
                try:
                    self.execute_block(statement.body, env)
                except ContinueSignal:
                    pass
                except BreakSignal:
                    break
                if not self.truthy(self.evaluate(statement.condition, env)):
                    break
                self.tick(statement.span)
            return
        if isinstance(statement, BreakStmt):
            raise BreakSignal()
        if isinstance(statement, ContinueStmt):
            raise ContinueSignal()
        raise RuntimeFailure("ARC408", f"unsupported runtime statement `{type(statement).__name__}`", getattr(statement, "span", None))

    def evaluate(self, expression: object, env: Environment):
        self.tick(getattr(expression, "span", None))
        if isinstance(expression, Literal):
            if expression.kind == "string":
                if not expression.interpolated:
                    return expression.value
                return self.interpolate(expression.value, env, expression.span)
            return expression.value
        if isinstance(expression, Name):
            return env.get(expression.value, expression.span)
        if isinstance(expression, ArrayLiteral):
            return [self.evaluate(item, env) for item in expression.items]
        if isinstance(expression, Unary):
            value = self.evaluate(expression.operand, env)
            if expression.operator == "!":
                return not self.truthy(value)
            if expression.operator == "+":
                return self.require_number(value, expression.span)
            if expression.operator == "-":
                number = self.require_number(value, expression.span)
                if isinstance(number, int) and not isinstance(number, bool):
                    return self.checked_int(-number, expression.span)
                return -number
        if isinstance(expression, Binary):
            if expression.operator in {"&&", "and"}:
                left = self.truthy(self.evaluate(expression.left, env))
                return left and self.truthy(self.evaluate(expression.right, env))
            if expression.operator in {"||", "or"}:
                left = self.truthy(self.evaluate(expression.left, env))
                return left or self.truthy(self.evaluate(expression.right, env))
            left = self.evaluate(expression.left, env)
            right = self.evaluate(expression.right, env)
            return self.binary(expression.operator, left, right, expression.span)
        if isinstance(expression, Assign):
            current = self.get_lvalue(expression.target, env)
            value = self.evaluate(expression.value, env)
            if expression.operator != "=":
                value = self.binary(expression.operator[:-1], current, value, expression.span)
            self.set_lvalue(expression.target, value, env)
            return value
        if isinstance(expression, Call):
            if not isinstance(expression.callee, Name):
                raise RuntimeFailure("ARC409", "only named function calls are supported at runtime", expression.span)
            arguments = [self.evaluate(argument, env) for argument in expression.arguments]
            if expression.callee.value == "print":
                if len(arguments) != 1:
                    raise RuntimeFailure("ARC410", "print expects one argument", expression.span)
                text = self.display(arguments[0]) + "\n"
                self.output_buffer.append(text)
                if self.output_stream is not None:
                    try:
                        self.output_stream.write(text)
                        self.output_stream.flush()
                    except Exception as error:
                        raise RuntimeFailure("ARC442", "output failed", expression.span) from error
                return None
            if expression.callee.value == "input":
                prompt = "" if not arguments else self.display(arguments[0])
                try:
                    value = self.input_fn(prompt)
                except Exception as error:
                    raise RuntimeFailure("ARC441", "input failed", expression.span) from error
                if not isinstance(value, str):
                    raise RuntimeFailure("ARC441", "input provider returned a non-string value", expression.span)
                return value
            return self.call_function(expression.callee.value, arguments, expression.span)
        if isinstance(expression, Index):
            collection = self.evaluate(expression.collection, env)
            index = self.require_int(self.evaluate(expression.index, env), expression.index.span)
            if not isinstance(collection, (list, str)):
                raise RuntimeFailure("ARC411", "indexing requires an array or string", expression.collection.span)
            if index < 0 or index >= len(collection):
                raise RuntimeFailure("ARC412", "index is outside the collection bounds", expression.span)
            return collection[index]
        if isinstance(expression, Member):
            value = self.evaluate(expression.object, env)
            if expression.name == "length" and isinstance(value, (list, str)):
                return len(value)
            raise RuntimeFailure("ARC413", f"value has no member `{expression.name}`", expression.span)
        if isinstance(expression, Conversion):
            return self.convert(self.evaluate(expression.expression, env), expression.type_ref.name, expression.span)
        raise RuntimeFailure("ARC414", f"unsupported runtime expression `{type(expression).__name__}`", getattr(expression, "span", None))

    def call_function(self, name: str, arguments: list[object], span=None):
        function = self.functions.get(name)
        if function is None:
            raise RuntimeFailure("ARC415", f"unknown function `{name}`", span)
        if len(arguments) != len(function.parameters):
            raise RuntimeFailure("ARC416", f"function `{name}` received the wrong number of arguments", span)
        if self.depth >= self.recursion_limit:
            raise RuntimeFailure("ARC417", "recursion limit exceeded", span)
        self.depth += 1
        env = Environment(self.global_env)
        for parameter, value in zip(function.parameters, arguments):
            env.define(parameter.name, value, True)
        try:
            self.execute_block(function.body, env)
        except ReturnSignal as returned:
            return returned.value
        finally:
            self.depth -= 1
        return None

    def get_lvalue(self, expression: object, env: Environment):
        if isinstance(expression, Name):
            return env.get(expression.value, expression.span)
        if isinstance(expression, Index):
            return self.evaluate(expression, env)
        raise RuntimeFailure("ARC418", "invalid assignment target", getattr(expression, "span", None))

    def set_lvalue(self, expression: object, value: object, env: Environment) -> None:
        if isinstance(expression, Name):
            env.set(expression.value, value, expression.span)
            return
        if isinstance(expression, Index):
            collection = self.evaluate(expression.collection, env)
            index = self.require_int(self.evaluate(expression.index, env), expression.index.span)
            if not isinstance(collection, list):
                raise RuntimeFailure("ARC419", "indexed assignment requires an array", expression.span)
            if index < 0 or index >= len(collection):
                raise RuntimeFailure("ARC412", "index is outside the collection bounds", expression.span)
            collection[index] = value
            return
        raise RuntimeFailure("ARC418", "invalid assignment target", getattr(expression, "span", None))

    def binary(self, operator: str, left, right, span=None):
        if operator == "+":
            if isinstance(left, str) and isinstance(right, str):
                return left + right
            return self.numeric(left, right, operator, span)
        if operator in {"-", "*", "/", "%"}:
            return self.numeric(left, right, operator, span)
        if operator in {"==", "!="}:
            result = self.values_equal(left, right)
            return not result if operator == "!=" else result
        if operator in {"<", "<=", ">", ">="}:
            try:
                return {"<": left < right, "<=": left <= right, ">": left > right, ">=": left >= right}[operator]
            except TypeError as error:
                raise RuntimeFailure("ARC420", "values cannot be ordered", span) from error
        raise RuntimeFailure("ARC421", f"unsupported binary operator `{operator}`", span)

    def numeric(self, left, right, operator: str, span=None):
        if isinstance(left, bool) or isinstance(right, bool) or not isinstance(left, (int, float)) or not isinstance(right, (int, float)):
            raise RuntimeFailure("ARC422", f"operator `{operator}` requires numeric values", span)
        if operator == "/" and right == 0:
            raise RuntimeFailure("ARC423", "division by zero", span)
        if operator == "%" and right == 0:
            raise RuntimeFailure("ARC424", "remainder by zero", span)
        if isinstance(left, int) and isinstance(right, int):
            if operator == "+":
                return self.checked_int(left + right, span)
            if operator == "-":
                return self.checked_int(left - right, span)
            if operator == "*":
                return self.checked_int(left * right, span)
            if operator == "/":
                quotient = abs(left) // abs(right)
                return self.checked_int(-quotient if (left < 0) != (right < 0) else quotient, span)
            if operator == "%":
                quotient = abs(left) // abs(right)
                quotient = -quotient if (left < 0) != (right < 0) else quotient
                return self.checked_int(left - quotient * right, span)
        try:
            if operator == "%":
                # Arc's floating remainder follows the dividend-sign rule of
                # fmod, while zero divisors retain the checked ARC424 policy.
                # Invalid non-finite fmod operands produce NaN, as do other
                # IEEE-style invalid floating operations in this boundary.
                try:
                    return math.fmod(left, right)
                except ValueError:
                    return math.nan
            return {"+": left + right, "-": left - right, "*": left * right, "/": left / right}[operator]
        except (ZeroDivisionError, OverflowError, ValueError) as error:
            raise RuntimeFailure("ARC425", "invalid floating-point arithmetic", span) from error

    def convert(self, value, target: str, span=None):
        if target == "string":
            return self.display(value)
        if target == "int":
            if isinstance(value, bool):
                raise RuntimeFailure("ARC426", "cannot convert bool to int", span)
            if isinstance(value, int):
                return value
            if isinstance(value, float):
                if not math.isfinite(value) or value < MIN_INT or value > MAX_INT:
                    raise RuntimeFailure("ARC427", "float-to-int conversion is out of range", span)
                return self.checked_int(int(value), span)
            if isinstance(value, str):
                try:
                    return self.checked_int(int(value.strip(), 10), span)
                except ValueError as error:
                    raise RuntimeFailure("ARC428", "text is not a valid int", span) from error
        if target in {"float", "f32", "f64"}:
            if isinstance(value, bool):
                raise RuntimeFailure("ARC429", "cannot convert bool to float", span)
            if isinstance(value, (int, float)):
                return float(value)
            if isinstance(value, str):
                normalized = value.strip().lower()
                if normalized in {"nan", "+nan", "-nan"}:
                    return math.nan
                if normalized in {"inf", "+inf", "infinity", "+infinity"}:
                    return math.inf
                if normalized in {"-inf", "-infinity"}:
                    return -math.inf
                try:
                    parsed = float(value.strip())
                except ValueError as error:
                    raise RuntimeFailure("ARC430", "text is not a valid float", span) from error
                if not math.isfinite(parsed):
                    raise RuntimeFailure("ARC430", "text is outside the finite f64 range", span)
                return parsed
        if target == "bool" and isinstance(value, str):
            if value.strip() == "true":
                return True
            if value.strip() == "false":
                return False
            raise RuntimeFailure("ARC431", "text is not a valid bool", span)
        if target == "char" and isinstance(value, str):
            if len(value) != 1:
                raise RuntimeFailure("ARC432", "text-to-char conversion requires one character", span)
            return value
        if target == "string" and isinstance(value, str):
            return value
        if target == "string" and isinstance(value, (int, float, bool)):
            return self.display(value)
        raise RuntimeFailure("ARC433", f"unsupported conversion to `{target}`", span)

    def interpolate(self, text: str, env: Environment, span=None) -> str:
        result: list[str] = []
        index = 0
        while index < len(text):
            if text[index:index + 2] == "{{":
                result.append("{")
                index += 2
                continue
            if text[index:index + 2] == "}}":
                result.append("}")
                index += 2
                continue
            if text[index] != "{":
                result.append(text[index])
                index += 1
                continue
            close = find_interpolation_end(text, index)
            if close is None:
                raise RuntimeFailure("ARC434", "unterminated string interpolation", span)
            snippet = text[index + 1:close]
            if not snippet.strip():
                raise RuntimeFailure("ARC435", "invalid string interpolation expression", span)
            source = SourceFile("<interpolation>", snippet)
            diagnostics = __import__("compiler.stage0.arc0.diagnostics", fromlist=["DiagnosticBag"]).DiagnosticBag()
            tokens = Lexer(source, diagnostics).tokenize()
            expression = Parser(tokens, diagnostics).parse_expression()
            if diagnostics.has_errors:
                raise RuntimeFailure("ARC435", "invalid string interpolation expression", span)
            result.append(self.display(self.evaluate(expression, env)))
            index = close + 1
        return "".join(result)

    @staticmethod
    def truthy(value) -> bool:
        if not isinstance(value, bool):
            raise RuntimeFailure("ARC436", "condition did not evaluate to bool")
        return value

    @staticmethod
    def values_equal(left, right) -> bool:
        return type(left) is type(right) and left == right

    @staticmethod
    def display(value) -> str:
        if value is None:
            return "void"
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, float):
            if math.isnan(value):
                return "nan"
            if math.isinf(value):
                return "inf" if value > 0 else "-inf"
            return str(value)
        if isinstance(value, list):
            return "[" + ", ".join(Evaluator.display(item) for item in value) + "]"
        return str(value)

    @staticmethod
    def require_number(value, span=None):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise RuntimeFailure("ARC437", "expected a numeric value", span)
        return value

    @staticmethod
    def require_int(value, span=None) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise RuntimeFailure("ARC438", "expected an int value", span)
        return value

    @staticmethod
    def checked_int(value: int, span=None) -> int:
        if value < MIN_INT or value > MAX_INT:
            raise RuntimeFailure("ARC439", "signed 64-bit integer overflow", span)
        return value

    def tick(self, span=None) -> None:
        self.steps += 1
        if self.steps > self.step_limit:
            raise RuntimeFailure("ARC440", "evaluation step limit exceeded", span)
