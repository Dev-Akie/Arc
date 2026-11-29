# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import io
import unittest

from compiler.stage0.arc0.ast import ast_to_data
from compiler.stage0.arc0.formatter import format_source
from compiler.stage0.arc0.lexer import Lexer
from compiler.stage0.arc0.pipeline import compile_source, run_source
from compiler.stage0.arc0.source import SourceFile


class ArcCompilerTests(unittest.TestCase):
    def test_lexer_preserves_case_and_locations(self):
        diagnostics = __import__("compiler.stage0.arc0.diagnostics", fromlist=["DiagnosticBag"]).DiagnosticBag()
        tokens = Lexer(SourceFile("Case.Arc", "if (ready) { If = 1; };"), diagnostics).tokenize()
        self.assertFalse(diagnostics.has_errors)
        self.assertEqual(tokens[0].lexeme, "if")
        self.assertEqual(tokens[0].kind, "KEYWORD")
        self.assertEqual(tokens[5].lexeme, "If")
        self.assertEqual(tokens[5].kind, "IDENT")
        self.assertEqual(tokens[0].span.line, 1)
        self.assertEqual(tokens[0].span.column, 1)

    def test_lexer_reports_unterminated_literals(self):
        diagnostics = __import__("compiler.stage0.arc0.diagnostics", fromlist=["DiagnosticBag"]).DiagnosticBag()
        Lexer(SourceFile("Bad.Arc", '"not closed'), diagnostics).tokenize()
        self.assertTrue(diagnostics.has_errors)
        self.assertEqual(diagnostics.items[-1].code, "ARC105")

    def test_hello_arc_checks_and_runs(self):
        source = '''
public int main() {
    print("Hello, Arc!");
    return 0;
};
'''
        result, execution, failure = run_source(source, "Hello.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "Hello, Arc!\n")
        self.assertEqual(execution.exit_code, 0)

    def test_control_flow_and_arrays(self):
        source = '''
public int main() {
    int total = 0;
    repeat i from 1 to 3 {
        total += i;
    };
    int[] values = [2, 4, 6];
    repeat each (index, value) in values {
        print("{index}:{value}");
    };
    if (total == 6 && values.length == 3) {
        print("ok");
    } else {
        print("bad");
    };
    switch (total) {
        option 6 { print("six"); }
        default { print("other"); }
    };
    return total;
};
'''
        result, execution, failure = run_source(source, "Control.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "0:2\n1:4\n2:6\nok\nsix\n")
        self.assertEqual(execution.exit_code, 6)

    def test_functions_conversions_and_interpolation(self):
        source = '''
public int add(int left, int right) {
    return left + right;
};
public string greet(string name) {
    return "Hello, {name}!";
};
public int main() {
    print(greet("Arc"));
    int value = "41" -> int;
    print(value + 1);
    return add(value, 1);
};
'''
        result, execution, failure = run_source(source, "Functions.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "Hello, Arc!\n42\n")
        self.assertEqual(execution.exit_code, 42)

    def test_short_circuit_does_not_evaluate_right_operand(self):
        source = '''
public int main() {
    bool safe = false && (1 / 0 == 0);
    bool alsoSafe = true || (1 / 0 == 0);
    print(safe);
    print(alsoSafe);
    return 0;
};
'''
        result, execution, failure = run_source(source, "ShortCircuit.Arc")
        self.assertTrue(result.ok, [item.message for item in result.diagnostics.items])
        self.assertIsNone(failure)
        self.assertEqual(execution.output, "false\ntrue\n")

    def test_compile_failures_are_rejected(self):
        cases = {
            "unknown": "public int main() { print(nope); return 0; };",
            "const": "public int main() { const x = 1; x = 2; return 0; };",
            "type": "public int main() { bool ready = 1; return 0; };",
            "legacy": "function main() -> int { return 0; };",
        }
        for name, source in cases.items():
            with self.subTest(name=name):
                result = compile_source(source, name + ".Arc")
                self.assertFalse(result.ok)
                self.assertTrue(result.diagnostics.items)

    def test_formatter_is_idempotent_and_reparsable(self):
        source = '''public int main(){int x=1+2; if(x==3){print("ok");}else{print("bad");};return 0;};'''
        formatted, diagnostics = format_source(source, "Format.Arc")
        self.assertIsNotNone(formatted, [item.message for item in diagnostics.items])
        formatted_again, diagnostics_again = format_source(formatted, "Format.Arc")
        self.assertFalse(diagnostics_again.has_errors)
        self.assertEqual(formatted, formatted_again)
        self.assertIn("public int main()", formatted)

    def test_ast_output_is_deterministic(self):
        source = "public int main() { return 0; };"
        left = compile_source(source, "Ast.Arc")
        right = compile_source(source, "Ast.Arc")
        self.assertEqual(ast_to_data(left.program), ast_to_data(right.program))


if __name__ == "__main__":
    unittest.main()
