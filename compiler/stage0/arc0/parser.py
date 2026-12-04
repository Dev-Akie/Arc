# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass, field, replace
import re
from typing import Iterator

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
    Parameter,
    Program,
    RepeatEachStmt,
    RepeatRangeStmt,
    ReturnStmt,
    SwitchOption,
    SwitchStmt,
    TypeRef,
    Unary,
    VarDecl,
    WhileStmt,
)
from .diagnostics import CompilerFailure, DiagnosticBag
from .operator_policy import (
    ARC_01_BINARY_ASSOCIATIVITY,
    ARC_01_BINARY_PRECEDENCE,
    ARC_01_UNARY_OPERATORS,
    STAGE0_ASSIGNMENT_OPERATORS,
    STAGE0_BINARY_PRECEDENCE,
)
from .source import SourceSpan
from .tokens import Token


TYPE_NAMES = {
    "int", "float", "bool", "string", "char", "void",
    "i8", "i16", "i32", "i64", "i128",
    "u8", "u16", "u32", "u64", "u128",
    "f32", "f64",
}
VISIBILITIES = {"public", "private", "protected", "internal"}
ASSIGNMENT_OPERATORS = STAGE0_ASSIGNMENT_OPERATORS
# Keep the historical public Stage 0 executable subset for evaluator and IR
# policy checks. Binary parsing itself consults the complete frozen Arc syntax
# table below so parse coverage cannot be confused with executable support.
PRECEDENCE = STAGE0_BINARY_PRECEDENCE
MAX_PARSER_NESTING_DEPTH = 64


class ParseError(CompilerFailure):
    pass


@dataclass
class Parser:
    tokens: list[Token]
    diagnostics: DiagnosticBag
    index: int = 0
    _parse_depth: int = field(default=0, init=False, repr=False)

    @contextmanager
    def _nested(self) -> Iterator[None]:
        if self._parse_depth >= MAX_PARSER_NESTING_DEPTH:
            self.fail(
                self.peek(),
                "ARC264",
                f"maximum parser nesting depth of {MAX_PARSER_NESTING_DEPTH} exceeded",
                "Reduce nested expressions or blocks.",
            )
        self._parse_depth += 1
        try:
            yield
        finally:
            self._parse_depth -= 1

    def parse(self) -> Program:
        declarations: list[object] = []
        while not self.at_end():
            documentation = self.take_documentation_comments()
            declaration_start = self.peek().span
            try:
                declaration = self.parse_declaration()
                declarations.append(self.attach_documentation(declaration, documentation, declaration_start))
            except ParseError:
                before = self.index
                self.synchronize({";", "}"})
                # Top-level recovery cannot leave an unexpected closing brace in
                # place forever. Block recovery deliberately leaves `}` for its
                # caller, but a compilation unit has no matching block here.
                if self.index == before and not self.at_end():
                    self.advance()
        if declarations:
            span = self.span_from(declarations[0].span, declarations[-1].span)
        else:
            span = self.peek().span
        return Program(declarations, span)

    def parse_declaration(self) -> object:
        declaration_start = self.peek().span
        if self.check_word("function"):
            self.fail(
                self.peek(),
                "ARC200",
                "the `function` declaration keyword is obsolete; put the return type before the function name",
                "Use a type-first declaration, such as `int name(...) { ... };`.",
            )
        if self.check_word("var") or self.check_word("const"):
            return self.parse_variable_declaration()
        visibility = "internal"
        if self.check_any_word(VISIBILITIES):
            visibility = self.advance().lexeme
        if self.check_word("import") or self.check_word("export"):
            self.fail(self.peek(), "ARC201", "modules are not part of the Arc 0.1 Stage 0 subset")
        type_ref = self.parse_type()
        name_token = self.expect_identifier("ARC202", "expected a declaration name after the type")
        if self.match("("):
            return self.parse_function_after_header(name_token, type_ref, visibility, declaration_start)
        if visibility != "internal":
            self.fail(name_token, "ARC203", "a visibility modifier is only valid on a function in Arc 0.1")
        initializer = None
        if self.match("="):
            initializer = self.parse_expression()
        else:
            self.fail(self.peek(), "ARC204", "a type-first variable declaration requires an initializer")
        self.expect(";", "ARC205", "expected `;` after the declaration")
        return VarDecl(name_token.lexeme, type_ref, initializer, False, self.span_from(type_ref.span or name_token.span, self.previous().span))

    def parse_function_after_header(
        self,
        name_token: Token,
        return_type: TypeRef,
        visibility: str,
        declaration_start: SourceSpan,
    ) -> FunctionDecl:
        parameters: list[Parameter] = []
        if not self.check(")"):
            while True:
                parameter_type = self.parse_type()
                parameter_name = self.expect_identifier("ARC206", "expected a parameter name after its type")
                parameters.append(Parameter(parameter_name.lexeme, parameter_type, self.span_from(parameter_type.span or parameter_name.span, parameter_name.span)))
                if not self.match(","):
                    break
        self.expect(")", "ARC207", "expected `)` after function parameters")
        body = self.parse_block()
        self.expect(";", "ARC208", "expected `;` after the complete function declaration")
        return FunctionDecl(name_token.lexeme, return_type, parameters, body, visibility, self.span_from(declaration_start, self.previous().span))

    def parse_variable_declaration(self) -> VarDecl:
        keyword = self.advance()
        is_const = keyword.lexeme == "const"
        name = self.expect_identifier("ARC209", f"expected a name after `{keyword.lexeme}`")
        type_ref = None
        if self.match(":"):
            type_ref = self.parse_type()
        self.expect("=", "ARC210", f"`{keyword.lexeme}` declarations require an initializer")
        initializer = self.parse_expression()
        self.expect(";", "ARC211", "expected `;` after the declaration")
        return VarDecl(name.lexeme, type_ref, initializer, is_const, self.span_from(keyword.span, self.previous().span))

    def parse_statement(self) -> object:
        if self.check(";"):
            self.fail(self.peek(), "ARC212", "empty statements are not part of the Arc 0.1 subset")
        if self.check("{"):
            block = self.parse_block()
            terminator = self.expect(";", "ARC261", "expected `;` after the complete nested block")
            return replace(block, span=self.span_from(block.span or terminator.span, terminator.span))
        if self.check_word("var") or self.check_word("const"):
            return self.parse_variable_declaration()
        if self.looks_like_type_declaration():
            type_ref = self.parse_type()
            name = self.expect_identifier("ARC213", "expected a variable name after the type")
            self.expect("=", "ARC214", "a type-first local declaration requires `=`")
            initializer = self.parse_expression()
            self.expect(";", "ARC215", "expected `;` after the declaration")
            return VarDecl(name.lexeme, type_ref, initializer, False, self.span_from(type_ref.span or name.span, self.previous().span))
        if self.check_word("if"):
            return self.parse_if()
        if self.check_word("switch"):
            return self.parse_switch()
        if self.check_word("repeat"):
            return self.parse_repeat()
        if self.check_word("while"):
            return self.parse_while()
        if self.check_word("do"):
            return self.parse_do_while()
        if self.check_word("return"):
            keyword = self.advance()
            expression = None if self.check(";") else self.parse_expression()
            self.expect(";", "ARC216", "expected `;` after `return`")
            return ReturnStmt(expression, self.span_from(keyword.span, self.previous().span))
        if self.check_word("break"):
            keyword = self.advance()
            self.expect(";", "ARC217", "expected `;` after `break`")
            return BreakStmt(self.span_from(keyword.span, self.previous().span))
        if self.check_word("continue"):
            keyword = self.advance()
            self.expect(";", "ARC218", "expected `;` after `continue`")
            return ContinueStmt(self.span_from(keyword.span, self.previous().span))
        if self.check_word("function"):
            self.fail(
                self.peek(),
                "ARC219",
                "the `function` declaration keyword is obsolete; put the return type before the function name",
                "Function declarations must be at the top level; move this declaration outside the block.",
            )
        expression = self.parse_expression()
        self.expect(";", "ARC220", "expected `;` after the statement")
        return ExprStmt(expression, self.span_from(expression.span, self.previous().span))

    def parse_block(self) -> Block:
        with self._nested():
            return self._parse_block()

    def _parse_block(self) -> Block:
        opening = self.expect("{", "ARC221", "expected `{` to start a block")
        statements: list[object] = []
        while not self.at_end() and not self.check("}"):
            documentation = self.take_documentation_comments()
            statement_start = self.peek().span
            before_statement = self.index
            try:
                statement = self.parse_statement()
                statements.append(self.attach_documentation(statement, documentation, statement_start))
            except ParseError:
                self.synchronize({";", "}"})
                # Keep block recovery finite even if synchronization cannot
                # consume a token. A closing brace belongs to this block and
                # must remain for the loop condition and closing-brace parser.
                if self.index == before_statement and not self.at_end() and not self.check("}"):
                    self.advance()
        closing = self.expect("}", "ARC222", "expected `}` to close the block")
        return Block(statements, self.span_from(opening.span, closing.span))

    def take_documentation_comments(self) -> list[Token]:
        comments: list[Token] = []
        while self.peek().kind == "DOC_COMMENT":
            comments.append(self.advance())
        return comments

    def attach_documentation(self, declaration: object, comments: list[Token], target: SourceSpan) -> object:
        if not comments or not isinstance(declaration, (FunctionDecl, VarDecl)):
            return declaration
        source = comments[-1].span.source
        between = source.text[comments[-1].span.end:target.start]
        if re.search(r"\n[ \t]*\n", between):
            return declaration
        values = tuple(str(comment.value or "") for comment in comments)
        return replace(declaration, documentation=values)

    def parse_if(self) -> IfStmt:
        first = self.advance()
        branches: list[tuple[object, Block]] = []
        branches.append(self.parse_condition_block("if"))
        else_block = None
        while self.check_word("else"):
            self.advance()
            if self.check_word("if"):
                branches.append(self.parse_condition_block("else if"))
            elif self.check("("):
                self.fail(self.peek(), "ARC224", "expected `if` after `else`")
            else:
                else_block = self.parse_block()
                break
        self.expect(";", "ARC223", "expected `;` after the complete conditional")
        return IfStmt(branches, else_block, self.span_from(first.span, self.previous().span))

    def parse_condition_block(self, label: str) -> tuple[object, Block]:
        if label == "else if":
            self.expect("if", "ARC224", "expected `if` after `else`")
        self.expect("(", "ARC225", f"expected `(` after `{label}`")
        condition = self.parse_expression()
        self.expect(")", "ARC226", "expected `)` after the condition")
        return condition, self.parse_block()

    def parse_switch(self) -> SwitchStmt:
        opening = self.advance()
        self.expect("(", "ARC227", "expected `(` after `switch`")
        expression = self.parse_expression()
        self.expect(")", "ARC228", "expected `)` after the switch expression")
        self.expect("{", "ARC229", "expected `{` to start the switch")
        options: list[SwitchOption] = []
        default_block = None
        while not self.at_end() and not self.check("}"):
            if self.check_word("option"):
                if default_block is not None:
                    self.fail(self.peek(), "ARC262", "switch `option` clauses must precede `default`")
                option_token = self.advance()
                patterns = [self.parse_expression()]
                while self.match(","):
                    patterns.append(self.parse_expression())
                guard = None
                if self.match_word("if"):
                    guard = self.parse_expression()
                body = self.parse_block()
                options.append(SwitchOption(patterns, guard, body, self.span_from(option_token.span, body.span)))
            elif self.check_word("default"):
                if default_block is not None:
                    self.fail(self.peek(), "ARC230", "a switch can contain only one `default` option")
                self.advance()
                default_block = self.parse_block()
            else:
                self.fail(self.peek(), "ARC231", "expected `option`, `default`, or `}` inside the switch")
        closing = self.expect("}", "ARC232", "expected `}` to close the switch")
        self.expect(";", "ARC233", "expected `;` after the complete switch")
        return SwitchStmt(expression, options, default_block, self.span_from(opening.span, self.previous().span or closing.span))

    def parse_repeat(self) -> object:
        opening = self.advance()
        if self.match_word("each"):
            index_name = None
            if self.match("("):
                index_name = self.expect_identifier("ARC234", "expected an index binding").lexeme
                self.expect(",", "ARC235", "expected `,` between repeat bindings")
                name = self.expect_identifier("ARC236", "expected an item binding").lexeme
                self.expect(")", "ARC237", "expected `)` after repeat bindings")
            else:
                name = self.expect_identifier("ARC238", "expected an item binding after `repeat each`").lexeme
            self.expect("in", "ARC239", "expected `in` in a repeat-each loop")
            iterable = self.parse_expression()
            body = self.parse_block()
            self.expect(";", "ARC240", "expected `;` after the repeat-each loop")
            return RepeatEachStmt(name, iterable, body, index_name, self.span_from(opening.span, self.previous().span))
        name = self.expect_identifier("ARC241", "expected a loop variable after `repeat`").lexeme
        self.expect("from", "ARC242", "expected `from` in a repeat range")
        start = self.parse_expression()
        self.expect("to", "ARC243", "expected `to` in a repeat range")
        end = self.parse_expression()
        step = self.parse_expression() if self.match_word("step") else None
        body = self.parse_block()
        self.expect(";", "ARC244", "expected `;` after the repeat range")
        return RepeatRangeStmt(name, start, end, step, body, self.span_from(opening.span, self.previous().span))

    def parse_while(self) -> WhileStmt:
        opening = self.advance()
        self.expect("(", "ARC245", "expected `(` after `while`")
        condition = self.parse_expression()
        self.expect(")", "ARC246", "expected `)` after the while condition")
        body = self.parse_block()
        self.expect(";", "ARC247", "expected `;` after the while loop")
        return WhileStmt(condition, body, self.span_from(opening.span, self.previous().span))

    def parse_do_while(self) -> DoWhileStmt:
        opening = self.advance()
        body = self.parse_block()
        self.expect("while", "ARC248", "expected `while` after the `do` block")
        self.expect("(", "ARC249", "expected `(` after `do ... while`")
        condition = self.parse_expression()
        self.expect(")", "ARC250", "expected `)` after the do-while condition")
        self.expect(";", "ARC251", "expected `;` after the do-while condition")
        return DoWhileStmt(body, condition, self.span_from(opening.span, self.previous().span))

    def parse_type(self) -> TypeRef:
        token = self.peek()
        if token.kind not in {"IDENT", "KEYWORD"} or (token.kind == "KEYWORD" and token.lexeme not in TYPE_NAMES):
            self.fail(token, "ARC252", "expected a type name")
        self.advance()
        array = False
        type_span = token.span
        if self.match("["):
            closing = self.expect("]", "ARC253", "expected `]` in an array type")
            array = True
            type_span = self.span_from(token.span, closing.span)
        return TypeRef(token.lexeme, array, type_span)

    def parse_expression(self) -> object:
        return self.parse_assignment()

    def parse_assignment(self) -> object:
        expression = self.parse_binary(1)
        if self.peek().lexeme in ASSIGNMENT_OPERATORS:
            operator = self.advance()
            with self._nested():
                value = self.parse_assignment()
            if not isinstance(expression, (Name, Index, Member)):
                self.fail(operator, "ARC254", "the left side of an assignment must be a variable, index, or member")
            return Assign(expression, operator.lexeme, value, self.span_from(expression.span, value.span))
        return expression

    def parse_binary(self, minimum_precedence: int) -> object:
        left = self.parse_unary()
        while True:
            operator = self.peek().lexeme
            precedence = ARC_01_BINARY_PRECEDENCE.get(operator, -1)
            if precedence < minimum_precedence:
                break
            self.advance()
            next_minimum = precedence + (1 if ARC_01_BINARY_ASSOCIATIVITY[operator] == "left" else 0)
            with self._nested():
                right = self.parse_binary(next_minimum)
            left = Binary(operator, left, right, self.span_from(left.span, right.span))
        return left

    def parse_unary(self) -> object:
        if self.peek().lexeme in ARC_01_UNARY_OPERATORS:
            operator = self.advance()
            with self._nested():
                operand = self.parse_unary()
            return Unary(operator.lexeme, operand, self.span_from(operator.span, operand.span))
        return self.parse_postfix()

    def parse_postfix(self) -> object:
        expression = self.parse_primary()
        while True:
            if self.match("("):
                arguments: list[object] = []
                if not self.check(")"):
                    while True:
                        with self._nested():
                            arguments.append(self.parse_expression())
                        if not self.match(","):
                            break
                closing = self.expect(")", "ARC255", "expected `)` after arguments")
                expression = Call(expression, arguments, self.span_from(expression.span, closing.span))
            elif self.match("["):
                with self._nested():
                    index = self.parse_expression()
                closing = self.expect("]", "ARC256", "expected `]` after the index")
                expression = Index(expression, index, self.span_from(expression.span, closing.span))
            elif self.match("."):
                member = self.expect_identifier("ARC257", "expected a member name after `.`")
                expression = Member(expression, member.lexeme, self.span_from(expression.span, member.span))
            elif self.match("->"):
                target = self.parse_type()
                expression = Conversion(expression, target, self.span_from(expression.span, target.span))
            else:
                break
        return expression

    def parse_primary(self) -> object:
        token = self.peek()
        if token.kind == "INT":
            self.advance()
            return Literal("int", token.value, token.span, True, token.lexeme, token.numeric_base, token.numeric_suffix)
        if token.kind == "FLOAT":
            self.advance()
            return Literal("float", token.value, token.span, True, token.lexeme, token.numeric_base, token.numeric_suffix)
        if token.kind == "STRING":
            self.advance()
            return Literal("string", token.value, token.span, token.interpolated)
        if token.kind == "CHAR":
            self.advance()
            return Literal("char", token.value, token.span)
        if self.match_word("true"):
            return Literal("bool", True, token.span)
        if self.match_word("false"):
            return Literal("bool", False, token.span)
        if token.kind == "IDENT":
            self.advance()
            return Name(token.lexeme, token.span)
        if self.match("("):
            opening = self.previous()
            with self._nested():
                expression = self.parse_expression()
            closing = self.expect(")", "ARC258", "expected `)` after the expression")
            return replace(
                expression,
                span=self.span_from(opening.span, closing.span),
            )
        if self.match("["):
            items: list[object] = []
            if not self.check("]"):
                while True:
                    with self._nested():
                        items.append(self.parse_expression())
                    if not self.match(","):
                        break
            closing = self.expect("]", "ARC259", "expected `]` after the array literal")
            return ArrayLiteral(items, self.span_from(token.span, closing.span))
        self.fail(token, "ARC260", "expected an expression")

    def looks_like_type_declaration(self) -> bool:
        if self.peek().lexeme not in TYPE_NAMES:
            return False
        if self.peek(1).lexeme == "[" and self.peek(2).lexeme == "]":
            return self.peek(3).kind == "IDENT"
        return self.peek(1).kind == "IDENT"

    def synchronize(self, boundaries: set[str]) -> None:
        while not self.at_end() and self.peek().lexeme not in boundaries:
            self.advance()
        if self.check(";"):
            self.advance()

    def fail(self, token: Token, code: str, message: str, hint: str | None = None) -> None:
        self.diagnostics.add(code, message, token.span, hint=hint)
        raise ParseError(message)

    def expect(self, lexeme: str, code: str, message: str) -> Token:
        if self.check(lexeme):
            return self.advance()
        self.fail(self.peek(), code, message)

    def expect_identifier(self, code: str, message: str) -> Token:
        if self.peek().kind == "IDENT":
            return self.advance()
        self.fail(self.peek(), code, message)

    def check(self, lexeme: str) -> bool:
        return self.peek().lexeme == lexeme

    def check_word(self, word: str) -> bool:
        return self.peek().lexeme == word

    def check_any_word(self, words: set[str]) -> bool:
        return self.peek().lexeme in words

    def match(self, lexeme: str) -> bool:
        if self.check(lexeme):
            self.advance()
            return True
        return False

    def match_word(self, word: str) -> bool:
        return self.match(word)

    def expect_word(self, word: str, code: str, message: str) -> Token:
        return self.expect(word, code, message)

    def advance(self) -> Token:
        token = self.peek()
        if not self.at_end():
            self.index += 1
        return token

    def previous(self) -> Token:
        return self.tokens[max(0, self.index - 1)]

    def peek(self, offset: int = 0) -> Token:
        return self.tokens[min(self.index + offset, len(self.tokens) - 1)]

    def at_end(self) -> bool:
        return self.peek().kind == "EOF"

    @staticmethod
    def span_from(start, end):
        if start is None:
            return end
        if end is None:
            return start
        return type(start)(
            source=start.source,
            start=start.start,
            end=end.end,
            line=start.line,
            column=start.column,
            end_line=end.display_end_line,
            end_column=end.display_end_column,
        )
