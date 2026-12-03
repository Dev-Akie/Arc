# SPDX-License-Identifier: Apache-2.0
"""The frozen Arc 0.1 operator inventory and the Stage 0 boundary.

This module is a source-level policy seam, not a native backend.  The Arc 0.1
edition selects the complete operator vocabulary here.  The Stage 0 bootstrap
currently executes the smaller subset named by ``STAGE0_IMPLEMENTED_OPERATORS``;
the difference is intentional and is covered by the Task 43 policy tests until
the later operator implementation tasks add bitwise and shift lowering.
"""

from __future__ import annotations


ARC_01_ARITHMETIC_OPERATORS = frozenset({"+", "-", "*", "/", "%"})
ARC_01_COMPARISON_OPERATORS = frozenset({"<", "<=", ">", ">="})
ARC_01_EQUALITY_OPERATORS = frozenset({"==", "!="})
ARC_01_LOGICAL_CANONICAL_OPERATORS = frozenset({"&&", "||"})
ARC_01_LOGICAL_ALIASES = frozenset({"and", "or"})
ARC_01_LOGICAL_OPERATORS = ARC_01_LOGICAL_CANONICAL_OPERATORS | ARC_01_LOGICAL_ALIASES
ARC_01_UNARY_OPERATORS = frozenset({"!", "~", "+", "-"})
ARC_01_BITWISE_OPERATORS = frozenset({"&", "|", "^", "~"})
ARC_01_SHIFT_OPERATORS = frozenset({"<<", ">>"})
ARC_01_ASSIGNMENT_OPERATORS = frozenset({"="})
ARC_01_COMPOUND_ASSIGNMENT_OPERATORS = frozenset({"+=", "-=", "*=", "/=", "%="})

# ``not`` is an optional readable alias in the broad Arc syntax discussion,
# but it is not selected for the initial Arc 0.1 edition.  Keeping it explicit
# prevents the reserved word from being mistaken for implemented unary syntax.
DEFERRED_WORD_ALIASES = frozenset({"not"})

# Operators mentioned by later Arc editions or later expression tasks are not
# silently pulled into the 0.1 contract by this freeze.
DEFERRED_ARC_01_OPERATORS = frozenset({"**", "??", "?.", "?", "..", "..=", "|>"})

# Higher numbers bind more tightly.  The table includes every selected Arc
# 0.1 operator and deliberately omits ``**`` because Task 44 does not freeze
# a power operator contract for this edition.  Calls, indexing, member access,
# and conversions are expression postfix forms rather than token operators;
# their conceptual precedence is the highest level in the specification.
ARC_01_OPERATOR_PRECEDENCE = {
    "=": 1,
    "+=": 1,
    "-=": 1,
    "*=": 1,
    "/=": 1,
    "%=": 1,
    "||": 2,
    "or": 2,
    "&&": 3,
    "and": 3,
    "|": 4,
    "^": 5,
    "&": 6,
    "==": 7,
    "!=": 7,
    "<": 8,
    "<=": 8,
    ">": 8,
    ">=": 8,
    "<<": 9,
    ">>": 9,
    "+": 10,
    "-": 10,
    "*": 11,
    "/": 11,
    "%": 11,
    "!": 12,
    "~": 12,
}

ARC_01_OPERATOR_ASSOCIATIVITY = {
    **{operator: "left" for operator in ARC_01_OPERATOR_PRECEDENCE if operator not in {"=", "+=", "-=", "*=", "/=", "%="}},
    **{operator: "right" for operator in {"=", "+=", "-=", "*=", "/=", "%=", "!", "~"}},
}

ARC_01_BINARY_OPERATORS = frozenset(
    set(ARC_01_OPERATOR_PRECEDENCE)
    - set(ARC_01_ASSIGNMENT_OPERATORS)
    - set(ARC_01_COMPOUND_ASSIGNMENT_OPERATORS)
    - {"!", "~"}
)
ARC_01_BINARY_PRECEDENCE = {
    operator: precedence
    for operator, precedence in ARC_01_OPERATOR_PRECEDENCE.items()
    if operator in ARC_01_BINARY_OPERATORS
}
ARC_01_BINARY_ASSOCIATIVITY = {
    operator: ARC_01_OPERATOR_ASSOCIATIVITY[operator] for operator in ARC_01_BINARY_PRECEDENCE
}

ARC_01_SELECTED_OPERATORS = frozenset(
    set(ARC_01_ARITHMETIC_OPERATORS)
    | set(ARC_01_COMPARISON_OPERATORS)
    | set(ARC_01_EQUALITY_OPERATORS)
    | set(ARC_01_LOGICAL_OPERATORS)
    | set(ARC_01_UNARY_OPERATORS)
    | set(ARC_01_BITWISE_OPERATORS)
    | set(ARC_01_SHIFT_OPERATORS)
    | set(ARC_01_ASSIGNMENT_OPERATORS)
    | set(ARC_01_COMPOUND_ASSIGNMENT_OPERATORS)
)

# These are the forms that the current temporary Python Stage 0 can type-check,
# evaluate, and lower. The parser's Arc 0.1 syntax inventory is broader: it
# builds unary ASTs for all selected prefixes and binary ASTs for the complete
# frozen precedence table. Keeping syntax and executable subsets separate
# prevents parser coverage from being misreported as runtime or native support.
STAGE0_ASSIGNMENT_OPERATORS = frozenset({"=", "+=", "-=", "*=", "/=", "%="})
STAGE0_UNARY_OPERATORS = frozenset({"!", "+", "-"})
STAGE0_BINARY_OPERATORS = frozenset(
    {"+", "-", "*", "/", "%", "==", "!=", "<", "<=", ">", ">=", "&&", "||", "and", "or"}
)
STAGE0_BINARY_PRECEDENCE = {
    operator: ARC_01_OPERATOR_PRECEDENCE[operator] for operator in STAGE0_BINARY_OPERATORS
}
STAGE0_IMPLEMENTED_OPERATORS = frozenset(
    {
        "+", "-", "*", "/", "%", "==", "!=", "<", "<=", ">", ">=",
        "&&", "||", "and", "or", "!", *STAGE0_ASSIGNMENT_OPERATORS,
    }
)

