# Arc 0.1 block syntax policy

## Global Task 51

Freeze block syntax using `{` and `}`, including nested blocks.

Status: `verification_in_progress`

Authoritative definition: `Arc.md:7994`

The syntax boundary is explicit: an Arc block starts with `{`, contains zero
or more statements, and ends with `}`. A function body and each structured
control-flow body use this same block production. A standalone nested block is
also a statement and must be followed by the frozen completed-block semicolon
(`};`). Braces are structural tokens, not indentation markers.

```ebnf
Statement = VariableDeclaration
          | Expression ";"
          | "return" [ Expression ] ";"
          | Block ";"
          | IfStatement
          | SwitchStatement
          | RepeatStatement
          | WhileStatement
          | DoWhileStatement
          | "break" ";"
          | "continue" ";" ;

Block = "{" { Statement } "}" ;
```

Nested blocks create nested lexical scopes. A binding declared inside a nested
block is available to that block and its descendants, but is not available
after the completed block. Assignments still resolve an enclosing mutable
binding when no nearer binding exists. This is the same scope boundary frozen
by Global Tasks 41, 49, and 50.

```arc
public int main() {
    var total = 1;
    {
        var inner = 2;
        {
            total += inner;
        };
    };
    return total;
};
```

The parser reports `ARC221` when a block opening brace is missing and `ARC222`
when a closing brace is missing. A standalone nested block without its
completed-block semicolon reports `ARC261`. Recovery never treats a closing
brace as an expression or silently drops an unmatched brace.

## Implementation boundary

`compiler/stage0/arc0/parser.py` recognizes standalone nested blocks and
enforces `};`. `semantics.py` checks a nested `Block` in a child lexical scope;
`evaluator.py` executes it through a child `Environment`; `formatter.py`
preserves its braces and semicolon; and `lowering.py` lowers the existing
`Block` AST node into the typed IR path. This is temporary Python Stage 0 and
reference-evaluator evidence, not native compilation. The reference evaluator
remains separate from compiler/native compilation, and no self-hosting claim
follows from this task.
