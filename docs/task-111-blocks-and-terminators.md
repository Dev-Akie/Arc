# Global Task 111 — blocks and expression/statement termination rules

**Authoritative definition:** “Implement blocks and expression/statement termination rules.” (`Arc.md:8084`)

Status: `verified`

## Frozen syntax and implementation scope

The syntax remains governed by `spec/Arc.ebnf` and the verified Global Task 51
policy in `spec/block-policy.md`. Expressions used as statements end in `;`;
return, break, and continue statements end in `;`; standalone nested blocks
are `Block ";"`; and function declarations end after their body block with
`};`. This task does not change or extend that syntax.

`compiler/stage0/arc0/parser.py::Parser.parse_statement` already recognized
nested block statements and required the completed-block semicolon. Inspection
found that its AST `Block.span` ended at `}` even though the parser consumed
the required `;`. The focused Task 111 tests exposed that mismatch. The parser
now extends a standalone nested block's span through its semicolon. Other
statement AST spans already include their required terminators.

The focused contract also checks rejected missing terminators, formatting
round-trip, reference-evaluator execution, and verifier-valid IR lowering.
Those evaluator results are reference semantics; they are not native
compilation evidence.

## Verification boundary

The change is limited to the temporary Python Stage 0 parser and its source
span. Python remains the temporary Stage 0 bootstrap. The reference evaluator
remains separate from compiler/native compilation. Native output and Arc
self-hosting are not claimed; Arc self-hosting remains the long-term objective.

## Test-first and verification record

`tests/test_task_111_blocks_and_terminators.py` checks the exact roadmap and
frozen grammar, declaration/expression/return/break/continue terminator spans,
the nested block's `};` span, negative missing-terminator diagnostics, and
formatter/evaluator/IR-verifier integration. The initial red run failed on
the nested-block span because it omitted `;`. The parser span correction made
the focused contract pass (10/10). The tests are registered in GitHub Actions
and the clean-clone contributor gate.

Task 111 is `verified`. The independent public remote-clone gate for implementation
commit `d37af7a2d115fa7ecab623f4669d4ccb5586c49f` passes all 152 checks with a
clean clone/tree; its complete suite passes 567 tests in 68.589 seconds with
two expected nested-gate skips. The exact report is saved in
`docs/task-111-public-clone-report.json`. Current local results:

- Focused Task 111 contract: 10/10.
- Task 51/109/110, CLI, compiler, and IR regression group: 56/56.
- Full suite: 567 tests in 563.274 seconds, `OK`.
- Generated audit: 770 records; Task 111 `verified`.
- Project board: 64 phases/860 tasks; Task 111 `verified`.
- Documentation links: 227 checked, 53 local, zero errors.
- Stage 0 manifest: passed, `native_output=false`.
- Toolchain lock: `lock_valid=true`, no errors; native Linux/ELF tools remain
  unavailable on this Windows host.
- `compileall` and `git diff --check`: passed.

The generated audit and project board use the verified status after the
focused, full-suite, toolchain, and public-clone checks above. Verified-state
commit `866fff40ca67be3c71547bd0702fbf41d7b83876` is pushed to public
`Dev-Akie/Arc/main`; `git ls-remote` confirmed the public head matches, and the
local working tree was clean after the push. No Git history was rewritten.
