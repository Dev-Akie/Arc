<!-- SPDX-License-Identifier: Apache-2.0 -->

# Fuzz tests

This directory is reserved for bounded fuzzing and adversarial-input tests.
No unbounded fuzz campaign or completeness claim is made by creating it.

`parser_fuzz.py` runs the Task 120 deterministic parser campaign over bounded
arbitrary-byte and Unicode input plus adversarial nesting shapes. Every case
uses the public `SourceFile -> Lexer -> Parser` seam. The report rejects
uncaught host exceptions and invalid source spans; it does not claim exhaustive
fuzzing or native compiler coverage.
