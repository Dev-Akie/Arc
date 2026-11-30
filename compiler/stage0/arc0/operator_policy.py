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
ARC_01_UNARY_OPERATORS = frozenset({"!", "+", "-"})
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

# These are the forms that the current temporary Python Stage 0 can parse,
# type-check, evaluate, and lower.  They are deliberately kept separate from
# the selected 0.1 vocabulary so a policy freeze cannot be misreported as
# native compilation or as a completed implementation of future operators.
STAGE0_ASSIGNMENT_OPERATORS = frozenset({"=", "+=", "-=", "*=", "/=", "%="})
STAGE0_UNARY_OPERATORS = frozenset({"!", "+", "-"})
STAGE0_IMPLEMENTED_OPERATORS = frozenset(
    {
        "+", "-", "*", "/", "%", "==", "!=", "<", "<=", ">", ">=",
        "&&", "||", "and", "or", "!", *STAGE0_ASSIGNMENT_OPERATORS,
    }
)

