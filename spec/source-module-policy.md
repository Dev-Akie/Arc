<!-- SPDX-License-Identifier: Apache-2.0 -->

# Arc 0.1 source-module policy

## Exact roadmap requirement

Arc.md Task 60 is:

> Freeze source module boundaries and whether multiple source files are accepted in 0.1.

## Normative rule

Arc 0.1 accepts one source file per command invocation and treats it as one
single compilation unit. The Stage 0 APIs `compile_source(text, path)` and
`run_source(text, path)` likewise operate on one source buffer and one source
identity per call. The file loader reads one selected file and does not scan
its directory for siblings.

Multiple source paths, cross-file declarations, imports, exports, module
resolution, package manifests, and cross-file linking are not Arc 0.1
semantics. A second positional source path is an invocation error. Unsupported
import syntax is a compile-time diagnostic; it never triggers implicit file
discovery or fabricated module behavior.

The later module/build roadmap beginning at Arc.md Task 241 is responsible for
changing this boundary. It must define module naming, imports, exports,
visibility, cycles, manifests, dependency resolution, deterministic build
inputs, and multi-file tests before Arc accepts multiple source files.

This is a specification for the temporary Python Stage 0 implementation and
its separate reference evaluator. It is not native compilation, does not make
Python permanent, and does not establish evaluator/native equivalence or
self-hosting.

