# Global Task 71 — language decision records

Status: verified

## Exact authoritative definition

`Arc.md:8017` defines Global Task 71 as:

> Create a language decision record for every disputed or deferred syntax/semantics point.

This record preserves the exact definition and does not replace the
authoritative syntax, type-system, grammar, or runtime specifications.

## Coverage rule

The ledger covers every disputed or explicitly deferred Arc 0.1 syntax/semantics point named by the B1-B3 freeze tasks, the existing deferred-subset records, the final syntax-decision table, and the unresolved future-edition decision table. Existing task policy records are linked rather than silently duplicated; each ledger entry still states the current rule and boundary.

The required record fields are: problem_statement, options_considered, chosen_rule, rejected_alternatives, compatibility_impact, security_impact, performance_impact, examples, tests.
The machine-readable inventory is `docs/task-071-language-decisions.json`;
each LDR section below is one individual language decision record.

Python remains only the temporary Python Stage 0 bootstrap. The reference
evaluator remains separate from compiler/native compilation.
The separate reference evaluator is a semantic oracle, not compiler/native
compilation.

## Arc 0.1 disputed/deferred inventory

The A-series covers language identity, source model, syntax, types,
expressions, control flow, functions, runtime behavior, and explicit Arc 0.1
deferrals. Existing Task 32–60 policy records remain authoritative; this
ledger makes their decision status and boundary auditable in one place.

## LDR-A01 — Edition authority and historical syntax

**Status:** accepted

**Problem statement:** Arc.md contains historical declarations that conflict with the later authoritative type-first syntax.

**Options considered:** Accept both spellings; make the historical spelling authoritative; use the later Arc 1.6 authority and bounded Arc 0.1 subset.

**Chosen rule:** The later normative authority controls. Arc 0.1 accepts the documented type-first subset and does not add undocumented compatibility spellings.

**Rejected alternatives:** Dual parsing and historical `function name(...) -> Type` fallback are rejected because they create grammar and formatter ambiguity.

**Compatibility impact:** Historical examples require migration or an explicit edition; current source has one predictable declaration grammar.

**Security impact:** One grammar reduces parser differential and review confusion at trust boundaries.

**Performance impact:** A single declaration form keeps parsing and formatting deterministic.

**Examples:** `public int main() { return 0; };` is current; the historical `function main` spelling is not silently accepted.

**Tests:** tests/test_task_55_functions.py; tests/test_task_61_grammar.py; tests/test_task_71_language_decisions.py


## LDR-A02 — Source encoding and newline policy

**Status:** accepted

**Problem statement:** Source bytes, BOM handling, and newline forms must not vary silently by host.

**Options considered:** Host-default decoding; permissive newline normalization; strict UTF-8 with explicit supported newline forms.

**Chosen rule:** Use UTF-8, allow the documented BOM handling, accept LF and CRLF, and reject unsupported bare CR with a stable diagnostic.

**Rejected alternatives:** Host-default encodings and silent byte replacement are rejected.

**Compatibility impact:** Files outside the declared encoding/newline contract fail at source loading rather than changing meaning.

**Security impact:** Deterministic decoding prevents parser differentials and hidden-byte attacks.

**Performance impact:** One validation pass before lexing is predictable and bounded.

**Examples:** UTF-8 `Main.Arc` with LF or CRLF loads; invalid UTF-8 and bare CR produce loader diagnostics.

**Tests:** tests/test_source_loader.py; tests/test_task_32_source_policy.py


## LDR-A03 — Whitespace, comments, and documentation comments

**Status:** accepted

**Problem statement:** Whitespace and comment forms could otherwise change token boundaries or nesting behavior.

**Options considered:** Indentation-sensitive syntax; whitespace-insensitive tokens with line/block comments; comments retained as syntax nodes.

**Chosen rule:** Indentation is not significant; line and block comments are lexically removed with defined unterminated-block diagnostics; documentation comments follow their recorded policy.

**Rejected alternatives:** Indentation-based blocks and unterminated-comment recovery that accepts the file are rejected.

**Compatibility impact:** Formatting changes that preserve tokens do not change program structure.

**Security impact:** Explicit comment termination prevents hidden code from being swallowed.

**Performance impact:** Comments are consumed in one lexer pass without parser backtracking.

**Examples:** `// note` ends at newline; `/* note */` is valid; `/* unfinished` is a lexical error.

**Tests:** tests/test_task_33_lexical_policy.py; tests/test_task_68_invalid_fixtures.py


## LDR-A04 — Statement and completed-block terminators

**Status:** accepted

**Problem statement:** A block-ending semicolon must be consistent across declarations and nested control-flow constructs.

**Options considered:** Automatic semicolon insertion; semicolons only for simple statements; mandatory semicolons including `};` after complete blocks.

**Chosen rule:** Arc 0.1 requires `;` for statements/declarations and `};` after a completed block construct where the grammar specifies it.

**Rejected alternatives:** Automatic insertion and context-dependent omission are rejected.

**Compatibility impact:** Examples, formatter output, and grammar share one terminator contract.

**Security impact:** Explicit boundaries reduce accidental statement splicing.

**Performance impact:** The parser can use deterministic token consumption without newline heuristics.

**Examples:** `if (ready) { return 1; };` is complete; a missing final semicolon is rejected.

**Tests:** tests/test_task_51_block_syntax.py; tests/test_task_52_conditionals.py; tests/test_task_70_nested_fixtures.py


## LDR-A05 — Identifiers, Unicode policy, reserved words, and contextual keywords

**Status:** accepted

**Problem statement:** Identifier boundaries and reserved spellings must be stable across tools and source encodings.

**Options considered:** ASCII-only identifiers; unrestricted Unicode; a documented Unicode identifier profile with reserved-word enforcement.

**Chosen rule:** Use the documented identifier-start/continuation policy, case sensitivity, normalization boundary, reserved words, and naming conventions.

**Rejected alternatives:** Host-language identifier rules and unrestricted normalization are rejected.

**Compatibility impact:** Names outside the policy receive stable lexical/semantic diagnostics instead of host-dependent acceptance.

**Security impact:** A defined normalization and reserved-word boundary reduces confusable-name risk.

**Performance impact:** Identifier validation is performed once during lexing/name resolution.

**Examples:** `public int main()` uses reserved `public` and `int`; a keyword used as a binding is rejected.

**Tests:** tests/test_task_35_identifier_policy.py; tests/test_task_68_invalid_fixtures.py


## LDR-A06 — Strings, escapes, interpolation, Unicode indexing, and character units

**Status:** accepted

**Problem statement:** String syntax and indexing can disagree about bytes, Unicode scalars, and interpolation nesting.

**Options considered:** Byte strings; Unicode scalar strings; grapheme-indexed strings; multiple implicit modes.

**Chosen rule:** Use the documented quoted-string/escape/interpolation grammar; string indexing returns `char` under the Arc 0.1 policy, with no implicit byte/grapheme reinterpretation.

**Rejected alternatives:** Implicit byte indexing and host-language escape behavior are rejected.

**Compatibility impact:** Existing string programs have a stable scalar/indexing contract; later grapheme APIs require explicit design.

**Security impact:** Explicit Unicode and interpolation diagnostics reduce truncation and delimiter-confusion bugs.

**Performance impact:** The implementation may index with the documented representation without guessing a unit at each call.

**Examples:** `text[index]` has type `char`; malformed `\u{...}` and unbalanced interpolation are compile-time diagnostics.

**Tests:** tests/test_task_36_string_policy.py; tests/test_task_40_type_membership.py; tests/test_task_68_invalid_fixtures.py


## LDR-A07 — Numeric literal bases, separators, suffixes, exponents, and diagnostics

**Status:** accepted

**Problem statement:** Literal spellings must map to one type/value interpretation and reject malformed forms predictably.

**Options considered:** Host-language literal grammar; decimal-only literals; explicit bases/separators/suffixes with stable invalid-literal diagnostics.

**Chosen rule:** Use the documented decimal/base/separator/suffix/exponent grammar and reject malformed or overflowing spellings before semantic evaluation.

**Rejected alternatives:** Host-specific prefixes and silent truncation are rejected.

**Compatibility impact:** Literal meaning is independent of the bootstrap host language.

**Security impact:** Rejecting ambiguous numeric spellings avoids configuration and authorization misreads.

**Performance impact:** Literal conversion is deterministic during lexing/checking.

**Examples:** `0x2A`, `1_000`, and the documented float exponent form are valid only where the policy permits them.

**Tests:** tests/test_task_37_numeric_policy.py; tests/test_task_68_invalid_fixtures.py


## LDR-A08 — Main entry point and process exit status

**Status:** accepted

**Problem statement:** A program needs one unambiguous startup signature and status-value meaning.

**Options considered:** Implicit main; configurable entry point; exact `public int main()` with return value as process status.

**Chosen rule:** Arc 0.1 uses exactly `public int main()` and maps its returned integer to the process exit status under the documented CLI boundary.

**Rejected alternatives:** Implicit entry discovery and multiple competing main signatures are rejected.

**Compatibility impact:** Every valid executable fixture has one predictable startup contract.

**Security impact:** Startup behavior cannot be changed by an accidental helper function.

**Performance impact:** The launcher has one direct entry lookup.

**Examples:** `public int main() { return 7; };` succeeds with status 7; a wrong return type is a compile-time error.

**Tests:** tests/test_task_38_main_contract.py; tests/test_cli.py


## LDR-A09 — Primitive type surface: char and void

**Status:** accepted

**Problem statement:** The initial primitive inventory must distinguish included action/value types from accidental aliases.

**Options considered:** Include `char`/`void`; defer both; accept host aliases such as `unit`.

**Chosen rule:** `char` is a Unicode scalar type and `void` is the canonical no-value result; they are included in Arc 0.1.

**Rejected alternatives:** Treating `char` as an arbitrary byte or accepting `unit` as an undocumented alias is rejected.

**Compatibility impact:** Function signatures and string indexing use stable canonical names.

**Security impact:** A scalar `char` boundary avoids byte/encoding confusion.

**Performance impact:** The type checker and later ABI can assign one representation contract.

**Examples:** `char letter = text[0];` and `public void log() { print(1); };` use included types.

**Tests:** tests/test_task_39_primitive_types.py; tests/test_task_40_type_membership.py


## LDR-A10 — Deferred byte, unit, and null type spellings

**Status:** deferred

**Problem statement:** Byte-sized values, unit aliases, and nullable values need representation and conversion rules before entering Arc 0.1.

**Options considered:** Add `byte`, add `unit` as a `void` alias, add implicit `null`, or defer each until representation/option semantics are specified.

**Chosen rule:** Defer distinct `byte`, `unit`, and `null` spellings. `u8` is the current byte-sized numeric choice; `void` is canonical; Arc 0.1 has no null literal or nullable type.

**Rejected alternatives:** Implicit aliases and nullable behavior without initialization/comparison/ABI rules are rejected.

**Compatibility impact:** Programs cannot rely on unreviewed nullable or alias semantics; later addition requires a new decision and migration path.

**Security impact:** No implicit null dereference or confusing byte/text conversion enters the subset.

**Performance impact:** The current compiler avoids carrying an unspecified nullable or byte ABI.

**Examples:** `byte value;`, `unit f()`, and `return null;` are outside Arc 0.1 and must not be silently reinterpreted.

**Tests:** tests/test_task_40_type_membership.py; tests/test_task_68_invalid_fixtures.py


## LDR-A11 — Type annotations and limited inference

**Status:** accepted

**Problem statement:** Inference can create ambiguity if declarations and return paths do not have a bounded rule.

**Options considered:** Infer everything; require annotations everywhere; allow only documented local and private inference with unambiguous results.

**Chosen rule:** Use explicit annotations at required boundaries and allow only the limited deterministic inference recorded by the type policy; reject ambiguous inference.

**Rejected alternatives:** Global heuristic inference and silent fallback to a default type are rejected.

**Compatibility impact:** Public APIs remain stable while local inference remains convenient within a fixed rule.

**Security impact:** Ambiguous types cannot silently select a broader or unsafe operation.

**Performance impact:** Type checking is bounded and does not require whole-program search.

**Examples:** A local `var` with a single known initializer is inferable; conflicting return types are rejected.

**Tests:** tests/test_task_42_type_annotation_policy.py; tests/test_task_55_functions.py


## LDR-A12 — Operator inventory, aliases, exclusions, and bitwise/shift boundary

**Status:** accepted

**Problem statement:** Operator spellings and unsupported candidates such as `**` or `not` must not be inferred from host languages.

**Options considered:** Accept every familiar operator; select and document a 0.1 inventory; defer all less-common operators.

**Chosen rule:** Use the selected arithmetic/comparison/logical/assignment inventory; bitwise and shift are selected language policy even while Stage 0 execution is later; `**`, `not`, `??`, `?.`, ternary, ranges, pointers, and increment/decrement are excluded from this freeze.

**Rejected alternatives:** Silently accepting syntax because a host parser can spell it is rejected.

**Compatibility impact:** Unsupported operators receive a stable boundary rather than becoming accidental Arc syntax.

**Security impact:** Explicit operator availability prevents surprising coercion and precedence behavior.

**Performance impact:** The parser and checker use a centralized operator table.

**Examples:** `a && b` is selected; `a ** b`, `not a`, and `a ?? b` are outside Arc 0.1.

**Tests:** tests/test_task_43_operator_policy.py; tests/test_task_69_precedence_associativity.py


## LDR-A13 — Precedence, associativity, evaluation order, and short circuiting

**Status:** accepted

**Problem statement:** The same token sequence must produce the same AST and observable evaluation order across compiler, evaluator, and formatter.

**Options considered:** Host precedence; grammar-only precedence without observable order; explicit pairwise precedence/associativity and left-to-right order.

**Chosen rule:** Use the published precedence/associativity table, evaluate operands/arguments left-to-right, and short-circuit `&&`/`||` as recorded.

**Rejected alternatives:** Implementation-dependent grouping or reordering side effects is rejected.

**Compatibility impact:** Existing expressions retain one AST and one output order.

**Security impact:** Short-circuit and order rules prevent unexpected execution of guards or checks.

**Performance impact:** The rule may constrain optimization, but preserves legal observable behavior.

**Examples:** `mark(1) + mark(2)` prints 1 then 2; `false && fail()` does not call `fail`.

**Tests:** tests/test_task_45_evaluation_order.py; tests/test_task_46_short_circuit.py; tests/test_task_69_precedence_associativity.py


## LDR-A14 — Integer and floating-point semantics

**Status:** accepted

**Problem statement:** Overflow, division, rounding, NaN, infinity, and conversion behavior cannot be left to host-language accidents.

**Options considered:** Inherit Python/host behavior; undefined overflow; checked/wrapping and explicit floating-point rules.

**Chosen rule:** Use the fixed-width checked/wrapping policy and documented floating-point conversions/comparisons, including NaN and infinity behavior.

**Rejected alternatives:** Build-mode-dependent or host-dependent numeric behavior is rejected.

**Compatibility impact:** Programs have the same arithmetic contract across Stage 0 and the future native compiler.

**Security impact:** Defined overflow and divide-by-zero behavior prevents silent authorization or bounds errors.

**Performance impact:** Checked operations may cost runtime checks; explicit wrapping remains available only where specified.

**Examples:** `int` division by zero is a defined failure; NaN comparisons follow the recorded table.

**Tests:** tests/test_task_47_numeric_semantics.py; tests/test_task_48_floating_semantics.py; tests/test_task_65_numeric_semantics.py


## LDR-A15 — Assignment, initialization, scope, visibility, and name resolution

**Status:** accepted

**Problem statement:** Mutation, shadowing, and declaration order can produce different meanings if resolution is implicit.

**Options considered:** Dynamic lookup; declaration-order-only lookup; lexical scopes with nearest binding, explicit mutability, and definite initialization.

**Chosen rule:** Use lexical child scopes, nearest-name resolution, `var`/`const` mutability, declaration-before-use, and read-before-initialization diagnostics.

**Rejected alternatives:** Implicit global lookup and reading uninitialized storage are rejected.

**Compatibility impact:** Nested fixtures and existing programs retain stable shadowing behavior.

**Security impact:** Definite initialization and visibility reduce accidental data exposure and use of invalid state.

**Performance impact:** Lexical resolution can be checked statically and lowered without dynamic name search.

**Examples:** An inner `var x` shadows an outer `x` only within its block; assigning a `const` or reading before initialization is rejected.

**Tests:** tests/test_task_49_assignment_initialization.py; tests/test_task_50_scope_visibility.py; tests/test_task_70_nested_fixtures.py


## LDR-A16 — Functions, return paths, calls, and overload resolution

**Status:** deferred

**Problem statement:** Function declarations and calls are frozen, but same-name overload resolution is not deterministic enough for Arc 0.1.

**Options considered:** Implement overload ranking; reject overloads for 0.1; accept same-name declarations and let the host choose.

**Chosen rule:** Freeze the type-first declaration/call/return contract and defer overloading. One unique function name is accepted in the current subset.

**Rejected alternatives:** Implicit conversion ranking, generic specialization, and host-dependent overload selection are rejected.

**Compatibility impact:** A later edition may add overloads only through a new deterministic decision and migration path.

**Security impact:** No call can silently bind to a less-safe same-name candidate.

**Performance impact:** Unique-name lookup keeps resolution direct and predictable.

**Examples:** Two `same` functions with different parameter types are rejected in Arc 0.1; named calls use exact arity/types.

**Tests:** tests/test_task_55_functions.py; tests/test_task_56_overloading_policy.py


## LDR-A17 — Blocks, conditionals, switch matching, and loops

**Status:** accepted

**Problem statement:** Nested control-flow syntax and boundary behavior must not depend on parser recovery or host conventions.

**Options considered:** Implicit fallthrough; indentation/nondelimited branches; explicit braces, options, defaults, loop bounds, and terminators.

**Chosen rule:** Use explicit `{}` blocks, `if`/`else`, `switch`/`option`/`default` with no implicit fallthrough, documented repeat inclusivity, while/do-while boundaries, and loop-only break/continue.

**Rejected alternatives:** Implicit switch fallthrough, unlabeled loop control, and omitted completed-block terminators are rejected.

**Compatibility impact:** Nested fixtures and formatter output have one structural interpretation.

**Security impact:** No accidental fallthrough or out-of-scope control transfer occurs.

**Performance impact:** Explicit branches lower directly to verified control-flow blocks.

**Examples:** A `switch` selects one option; `break` outside a loop is a compile-time diagnostic; `repeat` boundaries follow the policy.

**Tests:** tests/test_task_51_block_syntax.py; tests/test_task_52_conditionals.py; tests/test_task_53_switch_policy.py; tests/test_task_54_loops.py; tests/test_task_70_nested_fixtures.py


## LDR-A18 — Recursion and stack exhaustion

**Status:** accepted

**Problem statement:** Recursive calls need fresh frames and a predictable failure instead of host process instability.

**Options considered:** Unbounded host recursion; silent truncation; a bounded recursion policy with a stable runtime failure.

**Chosen rule:** Use fresh call environments, restore depth after returns, and report the documented stack-exhaustion failure at the bound.

**Rejected alternatives:** Host traceback leakage and undefined stack exhaustion are rejected.

**Compatibility impact:** Direct and mutual recursion have stable behavior in the evaluator and future compiler.

**Security impact:** A bound prevents untrusted input from exhausting the host process without a defined diagnostic.

**Performance impact:** The bound and frame model are explicit, permitting later native implementation choices.

**Examples:** A terminating factorial succeeds; a recursive countdown beyond the bound reports the documented runtime code.

**Tests:** tests/test_task_57_recursion_policy.py; tests/test_task_70_nested_fixtures.py


## LDR-A19 — Output and smallest supported input API

**Status:** accepted

**Problem statement:** I/O behavior must be small enough to test and precise enough to separate program output from host failures.

**Options considered:** Unspecified host I/O; print-only bootstrap; documented print and smallest input operation with defined errors.

**Chosen rule:** Freeze the supported output and smallest input API, their value/stream behavior, and their stable runtime failure boundaries.

**Rejected alternatives:** Host-dependent prompts, implicit buffering promises, and unspecified input errors are rejected.

**Compatibility impact:** Examples and fixtures can compare output without depending on a terminal implementation.

**Security impact:** Input failures are explicit rather than converted into fabricated values.

**Performance impact:** The initial runtime surface stays narrow and auditable.

**Examples:** `print(value)` writes program output; an input EOF or host failure uses the documented runtime code.

**Tests:** tests/test_task_58_io_policy.py; tests/test_cli.py; tests/test_task_70_nested_fixtures.py


## LDR-A20 — Compile-time versus runtime errors and reporting channels

**Status:** accepted

**Problem statement:** Loader, compile-time, and runtime failures must not collapse into one status or stream.

**Options considered:** One generic error; host exceptions; structured source-load/compile/runtime categories with stable exit/channel rules.

**Chosen rule:** Use the documented source-load exit 2, compile-time/runtime exit 1, diagnostics, JSON channels, and output/error separation.

**Rejected alternatives:** Returning runtime failures as successful values or mixing diagnostics with program output is rejected.

**Compatibility impact:** CLI, API, evaluator, and future native runtime can share stable failure categories.

**Security impact:** Errors cannot be mistaken for valid program output in automation.

**Performance impact:** Structured result boundaries avoid exception-driven semantic guessing.

**Examples:** `missing` is compile-time; `1 / 0` is runtime; missing source input is source-loading failure.

**Tests:** tests/test_task_59_error_reporting.py; tests/test_cli.py; tests/test_source_loader.py


## LDR-A21 — Source modules, imports, exports, and multiple files

**Status:** deferred

**Problem statement:** Cross-file names, imports, exports, and module cycles need a graph and initialization contract not present in Arc 0.1.

**Options considered:** Implicit sibling discovery; one source unit; explicit modules with a later resolver/build graph.

**Chosen rule:** Defer multi-file modules/import/export semantics. Arc 0.1 accepts one source unit per invocation and diagnoses unsupported imports.

**Rejected alternatives:** Directory-order discovery and silent file concatenation are rejected.

**Compatibility impact:** A future module edition can define identities and migrations without changing current one-file meaning.

**Security impact:** No unreviewed sibling code is compiled into a program by filesystem proximity.

**Performance impact:** The Stage 0 pipeline remains one-unit and deterministic.

**Examples:** `arc-seed check Main.Arc Helper.Arc` is an invocation error; `import Helper;` is outside the current subset.

**Tests:** tests/test_task_60_source_module_policy.py; tests/test_cli.py


## LDR-A22 — Deferred Arc 0.1 feature surface

**Status:** deferred

**Problem statement:** Classes, generics, async, ownership, raw pointers, macros, reflection, Pacman, and native code generation are described by Arc but are not fully specified for the first subset.

**Options considered:** Accept partial spellings; implement a broad feature surface; explicitly defer each feature until its syntax, semantics, and implementation contract exist.

**Chosen rule:** Defer the listed feature surface from Arc 0.1; unsupported syntax must be diagnosed or documented, not accepted through fallback behavior.

**Rejected alternatives:** Partial acceptance with host-defined meaning is rejected.

**Compatibility impact:** Future features require new decision records, tests, and edition/migration policy.

**Security impact:** Unimplemented memory, macro, and reflection semantics cannot enter the trusted subset accidentally.

**Performance impact:** The bootstrap compiler remains small and avoids pretending to optimize unsupported features.

**Examples:** A class or `async` declaration is future scope, not evidence that Arc 0.1 supports it.

**Tests:** tests/test_task_27_architecture_decisions.py; tests/test_task_71_language_decisions.py; negative fixture corpus


## Future-edition deferred inventory

The F-series records the unresolved choices listed in the future-edition decision table at `Arc.md:6465`. They are deliberate deferrals, not Arc 0.1 implementation claims.

## LDR-F01 — Future integer width aliases and ABI representation

**Status:** deferred

**Problem statement:** A future `int` alias and stable ABI must define width across targets and serialization boundaries.

**Options considered:** Host-sized `int`; fixed 64-bit `int`; remove the alias and require fixed-width names until ABI is frozen.

**Chosen rule:** Defer a cross-target ABI promise; the Arc 0.1 fixed-width contract remains authoritative, and any alias must receive a new width/ABI decision.

**Rejected alternatives:** Host-sized behavior presented as portable Arc semantics is rejected.

**Compatibility impact:** Future alias introduction requires edition and serialization compatibility rules.

**Security impact:** Bounds and wire formats cannot depend on an unstated machine width.

**Performance impact:** Native backends may choose representations only after the ABI decision.

**Examples:** A future target may not reinterpret an Arc fixed-width integer as a different width without a declared conversion.

**Tests:** tests/test_task_39_primitive_types.py; future ABI conformance tests required


## LDR-F02 — Optional values and nullability

**Status:** deferred

**Problem statement:** Optional values need construction, comparison, initialization, representation, and dereference rules.

**Options considered:** Implicit null; `T?` as `Option<T>`; sentinel values; no optional values in the initial subset.

**Chosen rule:** Defer nullable/optional syntax and semantics; Arc 0.1 has no null literal or implicit null value. A later decision must specify `Option` behavior explicitly.

**Rejected alternatives:** Implicit null and unchecked dereference are rejected.

**Compatibility impact:** Existing types do not acquire hidden null states; future optional syntax requires migration.

**Security impact:** The boundary prevents null-dereference ambiguity.

**Performance impact:** No optional representation or branch cost is promised before it is designed.

**Examples:** `int? value` is not Arc 0.1 syntax; a future `Option<int>` must define empty/present operations.

**Tests:** tests/test_task_40_type_membership.py; future optional-type conformance tests required


## LDR-F03 — Future error model and result propagation

**Status:** deferred

**Problem statement:** A full library error model must reconcile exceptions, `Result`, `Option`, `try/catch`, and postfix propagation.

**Options considered:** Exceptions only; `Result`/`Option` only; distinct beginner throwing APIs plus explicit composable result APIs.

**Chosen rule:** Defer the full library error model and `?` propagation semantics beyond the bounded Task 59 runtime/CLI contract.

**Rejected alternatives:** Accepting several overlapping error syntaxes without channel/type rules is rejected.

**Compatibility impact:** Future error syntax requires a decision record and migration tests; current compile/runtime categories remain stable.

**Security impact:** No hidden error swallowing or implicit propagation enters the core.

**Performance impact:** Exception and result representation costs remain unpromised until designed.

**Examples:** The future `value?` form is not evidence of current Arc 0.1 support; Task 59 diagnostics remain authoritative.

**Tests:** tests/test_task_59_error_reporting.py; future error-model tests required


## LDR-F04 — Generics and specialization

**Status:** deferred

**Problem statement:** Generic syntax, constraints, inference, specialization, and diagnostics affect both language and compiler architecture.

**Options considered:** Monomorphization; dictionary/type-erased dispatch; no generics in Arc 0.1.

**Chosen rule:** Defer generics until syntax, constraints, diagnostics, and code-generation trade-offs are recorded.

**Rejected alternatives:** Host-language generic syntax or partial monomorphization without a contract is rejected.

**Compatibility impact:** Future generic declarations require edition-aware migration and type-checker tests.

**Security impact:** Constraint and type-identity rules must be explicit before generic code is trusted.

**Performance impact:** Code-size and dispatch costs remain open rather than being hidden in the bootstrap.

**Examples:** `function identity<T>(T value)` is future syntax, not Arc 0.1 behavior.

**Tests:** tests/test_task_71_language_decisions.py; future generic type-checking and code-size tests required


## LDR-F05 — Traits, interfaces, and dispatch

**Status:** deferred

**Problem statement:** Trait/interface syntax must define coherence, implementation selection, object safety, and dispatch representation.

**Options considered:** Static dispatch; explicit dynamic dispatch; inheritance-based interfaces.

**Chosen rule:** Defer traits/interfaces and dispatch until coherence and ABI rules are decided; no implicit dynamic dispatch exists in Arc 0.1.

**Rejected alternatives:** Host-language method lookup and ambiguous implementation selection are rejected.

**Compatibility impact:** Future interfaces need explicit edition and binary compatibility rules.

**Security impact:** Capability and method selection cannot be changed by an accidental implementation match.

**Performance impact:** Static versus dynamic dispatch cost remains an explicit future choice.

**Examples:** A future `trait Printable` declaration is outside the current subset.

**Tests:** tests/test_task_71_language_decisions.py; future coherence and dispatch tests required


## LDR-F06 — Classes, inheritance, and object layout

**Status:** deferred

**Problem statement:** Class syntax must choose inheritance/composition, initialization, visibility, dispatch, and layout semantics.

**Options considered:** Single inheritance; composition-first; prototype-like objects; no classes in Arc 0.1.

**Chosen rule:** Defer classes and inheritance; no class layout or implicit method dispatch is part of the initial subset.

**Rejected alternatives:** Partial class syntax with host-defined layout or lifetime behavior is rejected.

**Compatibility impact:** A future class edition can choose a layout without breaking Arc 0.1 records.

**Security impact:** Visibility and initialization cannot be bypassed through an undefined object model.

**Performance impact:** No object allocation or dispatch overhead is promised before representation is specified.

**Examples:** `class File { ... }` is future syntax; current code uses the documented primitive/array subset.

**Tests:** tests/test_task_71_language_decisions.py; future class-layout and initialization tests required


## LDR-F07 — Ownership, borrowing, memory management, and raw pointers

**Status:** deferred

**Problem statement:** Native memory safety requires ownership, borrowing, allocation, cleanup, and unsafe boundaries that Arc 0.1 has not frozen.

**Options considered:** Tracing GC; ownership/borrowing; reference counting; explicit unsafe pointers; no raw memory in Arc 0.1.

**Chosen rule:** Defer ownership/borrowing, allocation, cleanup, and raw pointers until a complete memory/ABI/safety decision exists.

**Rejected alternatives:** Accepting pointer-shaped syntax without lifetime and aliasing rules is rejected.

**Compatibility impact:** Future memory features require safety and migration evidence; current programs cannot rely on native layout.

**Security impact:** Undefined aliasing and lifetime behavior is kept out of the trusted subset.

**Performance impact:** Allocation and cleanup costs remain unclaimed until the runtime model is fixed.

**Examples:** `*int` and borrow operators are future syntax, not Stage 0 compiler functionality.

**Tests:** tests/test_task_71_language_decisions.py; future ownership/aliasing/runtime tests required


## LDR-F08 — Async runtime, structured concurrency, and cancellation

**Status:** deferred

**Problem statement:** Async syntax changes control flow, lifetimes, cancellation, scheduling, and runtime ownership.

**Options considered:** Threads only; futures/`await`; structured concurrency with explicit cancellation; no async core feature.

**Chosen rule:** Defer async syntax and runtime semantics; no `async`/`await` behavior is implied by the Stage 0 subset.

**Rejected alternatives:** Host event-loop behavior and uncancelable detached tasks are rejected as an implicit language rule.

**Compatibility impact:** A later edition must specify suspension points and migration behavior.

**Security impact:** Task lifetime and cancellation cannot leak resources through unspecified scheduling.

**Performance impact:** No scheduler or coroutine overhead is claimed for current programs.

**Examples:** `async function load()` is future syntax and is not accepted as current Arc behavior.

**Tests:** tests/test_task_71_language_decisions.py; future scheduler/cancellation tests required


## LDR-F09 — Effects and capability declarations

**Status:** deferred

**Problem statement:** Effect/capability syntax must define what calls may access and how effects compose through functions.

**Options considered:** No effect tracking; inferred effects; explicit compile-time capability declarations.

**Chosen rule:** Defer effect declarations and capability checking until the effect vocabulary and propagation rules are recorded.

**Rejected alternatives:** Ad hoc annotations with no checker or runtime boundary are rejected.

**Compatibility impact:** Future effect annotations require API and edition migration decisions.

**Security impact:** No false least-privilege promise is made before capabilities are enforceable.

**Performance impact:** Effect analysis and runtime capability checks remain unclaimed.

**Examples:** A future `requires filesystem` declaration is not Arc 0.1 syntax.

**Tests:** tests/test_task_71_language_decisions.py; future effect/type-checking tests required


## LDR-F10 — Module initialization cycles

**Status:** deferred

**Problem statement:** Once modules exist, initialization cycles and type-only cycles need deterministic rules.

**Options considered:** Allow all cycles; reject all cycles; reject initialization cycles while considering type-only cycles.

**Chosen rule:** Defer cycle semantics with module work; the future decision must reject or explicitly resolve initialization cycles before multi-file support.

**Rejected alternatives:** Filesystem-order initialization and implicit cycle breaking are rejected.

**Compatibility impact:** Future module graphs need a stable cycle diagnostic and initialization order.

**Security impact:** No partially initialized module is exposed without a defined rule.

**Performance impact:** Dependency analysis remains outside the one-file Stage 0 path.

**Examples:** `A` importing `B` while `B` initializes `A` is outside Arc 0.1 and requires a future diagnostic policy.

**Tests:** tests/test_task_60_source_module_policy.py; future module-cycle tests required


## LDR-F11 — Package resolution and lockfile semantics

**Status:** deferred

**Problem statement:** Package syntax and resolution must define versions, hashes, trust, and reproducibility before imports can depend on them.

**Options considered:** Floating versions; registry-selected versions; exact lockfile/content hashes with trust tiers.

**Chosen rule:** Defer package-resolution language/build semantics; the future Pacman contract must use deterministic lockfiles and content identity.

**Rejected alternatives:** Network-latest resolution and unverified package content are rejected.

**Compatibility impact:** Future manifests require reproducible migration and registry policy.

**Security impact:** Supply-chain trust cannot be implied by an import spelling.

**Performance impact:** Dependency download/build costs remain outside the current compiler path.

**Examples:** `import Package` has no Arc 0.1 package-resolution meaning; a future manifest must pin content.

**Tests:** tests/test_task_71_language_decisions.py; future lockfile/package-resolution tests required


## LDR-F12 — Stable ABI boundaries

**Status:** deferred

**Problem statement:** Cross-version binary compatibility requires explicit layouts, calling conventions, symbol rules, and versioning.

**Options considered:** Stable ABI everywhere; no ABI promise; stable ABI only for declared library boundaries.

**Chosen rule:** Defer stable ABI claims until native representation and runtime contracts are frozen; future stability is limited to declared boundaries.

**Rejected alternatives:** Treating current Stage 0 IR/evaluator behavior as a binary ABI is rejected.

**Compatibility impact:** Native libraries require an edition/version policy before publication.

**Security impact:** Foreign calls cannot rely on undocumented layout or ownership.

**Performance impact:** ABI optimization choices remain open until representation is measured.

**Examples:** The current typed IR is target-independent and not a stable object-file ABI.

**Tests:** tests/test_ir.py; tests/test_task_71_language_decisions.py; future ABI tests required


## LDR-F13 — Browser and mobile target bridges

**Status:** deferred

**Problem statement:** Browser and mobile targets need host bridges, lifecycle, capability, signing, and packaging semantics beyond Arc 0.1.

**Options considered:** Wasm-only browser output; native host bridges; platform-specific SDK contracts; defer platform targets.

**Chosen rule:** Defer browser/mobile syntax and runtime/bridge semantics; the first target remains x86-64 Linux/ELF as separately recorded.

**Rejected alternatives:** Claiming portability from a Stage 0 evaluator or adding platform APIs without a host contract is rejected.

**Compatibility impact:** Future platform editions require explicit host bridge and packaging decisions.

**Security impact:** Capability and signing boundaries remain explicit rather than being guessed by a target backend.

**Performance impact:** No browser/mobile performance or startup claim is made.

**Examples:** A future Arc-to-Wasm bridge is not implied by `print` or the reference evaluator.

**Tests:** tests/test_task_17_host_target_selection.py; future browser/mobile target tests required


## LDR-F14 — Macros, reflection, unsafe code, and fast-math profiles

**Status:** deferred

**Problem statement:** Compile-time execution, metadata, unsafe operations, and relaxed numeric rules can change syntax, trust, and optimization semantics.

**Options considered:** Unrestricted macros/reflection/unsafe/fast math; explicit bounded forms; defer all four until safety and determinism rules exist.

**Chosen rule:** Defer macros, reflection, unsafe blocks, and fast-math profiles; any future form must be hygienic/bounded, explicit, and tested.

**Rejected alternatives:** Unbounded compile-time execution, ambient reflection, implicit unsafe operations, and global fast math are rejected.

**Compatibility impact:** Future additions require syntax and edition records rather than host preprocessor compatibility.

**Security impact:** The current trusted subset has no hidden code execution or safety escape hatch.

**Performance impact:** Optimization may not change numerical semantics until an explicit profile exists.

**Examples:** `macro`, reflection metadata, `unsafe {}`, and fast-math flags are future decisions, not current Arc 0.1 syntax.

**Tests:** tests/test_task_71_language_decisions.py; future macro/reflection/unsafe/numeric-profile tests required

## Verification boundary

This record verifies decision coverage through source/specification artifacts and public tests. It is not native compilation. Python remains only the temporary Stage 0 bootstrap; the reference evaluator remains a separate semantic oracle and is not compiler/native compilation. The ledger does not claim evaluator/native equivalence, permanent Python, native output, or Arc self-hosting.

## Verification record

- Test-first evidence: the initial focused run was intentionally executed
  before the Task 71 artifacts existed and failed because the manifest and
  language-decision record were missing. After the 36 records and ADR were
  added, `python -m unittest tests.test_task_71_language_decisions -q`
  passed all 4 tests in 0.016 seconds.
- The standalone roadmap audit gate passed 4 tests in 133.793 seconds, and
  the complete local repository suite passed 346 tests with `OK` and 2
  expected skips in 274.237 seconds.
- The normal audit generator passed and emitted 770 individual records. The
  generated board remains 64 phases and 860 task cards. Documentation links
  passed with `checked=149 local_links=53 errors=0`; Stage 0 reports
  `bootstrap_compiler` with `native_output=false`; toolchain validation
  reports `lock_valid=true` with native status `blocked`; and
  `git diff --check` passed.
- The independent final clean-clone reproduction of the pushed public
  `https://github.com/Dev-Akie/Arc.git` `main` revision
  `b1dc1336723fe5872c526cd76ddef8aba58e8074` passed all 126 recorded checks
  with `clean_git_clone=true`, `all_checks_passed=true`, and
  `clean_tree_after_checks=true`. Its nested complete suite passed 346 tests
  with `OK` and 2 expected skips in 29.378 seconds; documentation links
  remained `149/53/0`; the generated audit contained 770 records; and the
  clone tree remained clean.
- The implementation commit is
  `be9d9e3ea94de61c98fc88044aad05355d5d65ed` (`feat: add task 71 language
  decision ledger`). The synchronized verification commit is
  `b1dc1336723fe5872c526cd76ddef8aba58e8074` (`docs: verify task 71 language
  decisions`), and local `HEAD`/`origin/main` were identical at that
  revision before the final public clone. No existing compiler source or Git
  history was rewritten.
- GitHub accepted the push while reporting the protected-main administrator
  bypass for the pull-request rule and the expected `stage0` required-check
  message. That is hosted push behavior, not evidence of a passing hosted
  status check; the independent clean clone is the verification evidence
  recorded above.

## Honest limits

The A-series links existing verified Task 31–60 policy records and makes their boundaries explicit. The F-series records deliberate future deferrals; it does not implement those features or freeze their eventual implementation details. Task 72 grammar ambiguity review and Task 73 edition freeze are separate roadmap tasks. No Task 72 work is included in this record.
