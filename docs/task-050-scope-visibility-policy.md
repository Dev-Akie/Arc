# Global Task 50 — scope, visibility, and name-resolution policy

Status: `verified` after the focused, compiler/IR, complete-suite, audit,
project-board, toolchain, documentation-link, and clean-tree gates recorded
below.

## Exact authoritative definition

Arc.md defines Task 50 as:

> Freeze scope nesting, visibility, declaration-before-use rules, and name-resolution precedence.

This record preserves the exact definition. The reference evaluator remains separate from compiler/native compilation; this record is not native compilation and does not describe interpretation as native compilation.

## Frozen Arc 0.1 policy

### Scope nesting

The source scope tree is lexical:

```text
compilation unit
├── module-level value scope
└── function scope
    ├── parameter bindings
    └── function body and nested block scopes
        └── if/switch/loop child scopes
```

Every block creates a child scope. Lookup walks from the current block toward
its parents and returns the nearest value binding. A nested declaration may
shadow an enclosing binding, but the name disappears when control leaves the
block. Parameters and loop iteration names participate in the same lexical
value lookup; loop names are immutable under Task 49.

### Visibility

Functions are top-level declarations in the current one-module Stage 0 input.
`public` means exported and is required for `public int main()`. `private`,
`protected`, and `internal` mean non-exported module visibility. All four
spellings are callable inside the same compilation unit because imports,
multiple modules, and inheritance are later work; the policy does not pretend
to have cross-module enforcement before that infrastructure exists.

### Declaration-before-use

Local and global value declarations are sequential. The checker installs a
value only after its declaration initializer has been checked, so a later
statement can read it but an earlier statement cannot. An earlier value read
is `ARC324`; a self-read in the initializer is `ARC353` under Task 49.

Function signatures are collected in a module pre-pass. Forward calls and
recursion are therefore valid even when the function's textual declaration is
later in the file. Duplicate function declarations remain `ARC302`.

### Name-resolution precedence

Value expressions use nearest lexical binding first, including parameters and
module-level values. A bare function name is not a value and receives `ARC323`.
Calls use the intrinsic `print`/`input` namespace first and then the module
function namespace. A local value and a function may share a spelling: the
value resolves in a value expression and the function resolves in a call.
Unknown value names report `ARC324`; unknown called functions report `ARC340`.

```arc
int helper() { return 7; };

public int main() {
    var helper = 3;
    return helper(); // function namespace: 7
};
```

This explicit two-namespace rule prevents host-language dictionary accidents
from silently changing Arc's precedence.

## Implementation boundary

`compiler/stage0/arc0/semantics.py` builds the function-signature table before
checking bodies, uses `Scope.lookup` for nearest-first values, and retains the
sequential global/local declaration behavior. `evaluator.py` mirrors the
lexical `Environment` chain and module function map; `print` and `input` are
intrinsic calls. The implementation is the temporary Python Stage 0 and
reference evaluator, not native compilation; the future self-hosted Arc
compiler must carry this policy into its typed IR and native lowering.

## Evidence matrix

| Task 50 requirement | Evidence | Verification |
| --- | --- | --- |
| Scope nesting | Nested block scopes, nearest-first shadowing, and no value leakage | `test_nested_scopes_use_nearest_binding_and_do_not_leak` |
| Visibility | `public` entry point plus same-module `private`/`protected` calls; cross-module boundary documented | `test_functions_are_module_visible_for_forward_calls_and_recursion` |
| Declaration-before-use | Sequential value declarations and module-wide function signature pre-pass | scope test plus global-order and forward-call cases |
| Name-resolution precedence | Value namespace, intrinsic calls, function namespace, and bare-function diagnostic `ARC323` | `test_function_and_value_namespaces_have_explicit_precedence` and builtin case |
| Stable diagnostics | `ARC323` bare function, `ARC324` early value read, and `ARC340` unknown call boundary | focused negative assertions |
| Stage boundary | Separate evaluator and no native claim | record/spec coverage; Stage 0 `native_output: false` |

## Verification record

Task 50 is marked `verified` only after all of these pass:

- Focused Task 50 suite: 5 tests, all passed.
- Task 50 plus compiler/IR regression slice: 27 tests, all passed.
- Complete repository suite: 248 tests passed, 2 expected skips in 149.021
  seconds (`python -m unittest discover -s tests -q`).
- The unmodified `python scripts/generate_task_audit.py` passes its clean-clone
  gate and emits all 770 records; `python scripts/generate_project_board.py`
  emits 64 phases and 860 tasks; documentation links pass with
  `checked=123 local_links=53 errors=0`; `python scripts/build_stage0.py
  --check` reports `native_output: false`; toolchain validation reports
  `lock_valid: true` with native status `blocked`; and `git diff --check`
  passes.
- Task 777, Task 791, and Task 812 retain their independent Part XL statuses;
  Task 812 remains `completed_out_of_sequence` and does not advance the global
  sequence.

Implementation commit: `4e9fb59e93e83964866bbc132aa42722655d91e8`
(`feat: verify task 50 scope visibility policy`). Synchronized evidence
commit: `f0985ad04ce2c32b017090e87c09cab36836aea9`
(`docs: record task 50 verification evidence`).
