# ADR 0005: Apache License 2.0 decision

Status: Approved and verified — Apache License, Version 2.0 adopted for Arc-owned repository content

## Scope and authoritative requirement

This record addresses Global Task 21 exactly as defined in `Arc.md` at line 7947:

> 21. Choose and record the project license after considering compiler, runtime, SDK, package-registry, documentation, and contribution goals.

The project owner explicitly approved Apache License, Version 2.0 for Arc on
2026-11-29. The complete unmodified official Apache-2.0 text is now in
`LICENSE`, and Arc-owned source files identify the license with SPDX headers.
This decision applies to Arc-owned repository content unless a file carries a
separate, preserved third-party notice. It does not relicense Python, host
toolchain programs, or any future bundled dependency; those retain their
upstream terms.

The comparison is project guidance rather than legal advice. Before adopting a
license, the project should obtain appropriate legal review and explicitly
approve the exact license text, copyright notices, contribution terms, patent
handling, trademark policy, and any separate terms for generated programs,
runtime components, or bundled third-party material.

## Decision criteria

Arc is intended to become a self-hosted programming language with a compiler
and toolchain, a runtime and standard library, an SDK and development tools, a
package registry and ecosystem, documentation and examples, and contributions
from external developers. The decision therefore evaluates each candidate for:

1. compiler and toolchain distribution;
2. runtime and standard-library distribution;
3. SDK and development tools;
4. package registry and ecosystem compatibility;
5. documentation and examples;
6. external contributions and governance;
7. commercial use and redistribution;
8. patent protection and patent-risk handling;
9. copyleft obligations; and
10. future project governance, including the cost of changing or combining
    licensing terms later.

## Executive comparison

| Candidate | Main permission model | Patent position | Copyleft shape | Main Arc fit | Main concern |
|---|---|---|---|---|---|
| MIT | Very permissive; use, modify, distribute, sublicense, and sell with the notice preserved | No express patent grant in the short license text | None | Lowest friction for compiler, runtime, SDK, packages, examples, and commercial users | Less explicit patent protection and fewer reciprocal obligations for downstream improvements |
| BSD-3-Clause | Permissive, like MIT, with notice preservation and a no-endorsement condition | No express patent grant in the short license text | None | Familiar permissive option with an explicit endorsement safeguard | Similar patent and downstream-sharing limitations to MIT, plus one more redistribution condition |
| Apache-2.0 | Permissive copyright license with explicit redistribution conditions | Express contributor patent license, with patent-litigation termination provisions | None | Strong default for a broad compiler/toolchain and commercial ecosystem | More notices, modification notices, NOTICE handling, and patent-language complexity than MIT/BSD |
| MPL-2.0 | File-level reciprocal licensing while allowing a larger work to use other terms | Express patent grant with defined limitations | File-level copyleft | Balances open improvements to covered files with proprietary integration around them | Requires careful file-boundary, source-availability, notice, and compatibility governance |
| GPL-3.0 | Strong reciprocal copyleft for covered distributed works | Express contributor patent license and anti-retaliation provisions | Strong, including corresponding-source and installation-information obligations in applicable cases | Maximizes the chance that distributed compiler/toolchain improvements remain under the same freedoms | Can limit proprietary embedding, package/runtime combinations, and commercial integration choices |

This table is an orientation only. The detailed obligations below control the
analysis and must be checked against the official license text before a final
decision.

## Candidate analysis

### MIT

Advantages for Arc:

- The [MIT License](https://opensource.org/license/mit) is short and familiar.
  It grants broad permission to use, copy, modify, merge, publish, distribute,
  sublicense, and sell copies of the software.
- A compiler, runtime, standard library, SDK, command-line tool, documentation
  example, or package utility can normally be reused with little licensing
  friction, including inside commercial products and services.
- Downstream package authors can combine Arc libraries and tools with other
  licenses more easily than under a strong copyleft license.
- The small notice requirement is easy to automate in source distributions,
  binary distributions, archives, registry metadata, and generated SDK bundles.

Obligations and limitations:

- Copyright and permission notices must remain in copies or substantial
  portions of the software.
- The software is provided without warranty, and the license disclaims
  liability to the extent stated in its text.
- MIT does not contain an express patent grant comparable to Apache-2.0,
  MPL-2.0, or GPL-3.0. The project would need a separate patent policy or
  contributor agreement if its patent position required more explicit handling.
- MIT does not require downstream distributors to publish modifications. A
  vendor could improve an Arc compiler, runtime, SDK, or package and keep the
  changes private, subject to other applicable rights.

Long-term implications:

- MIT maximizes adoption and minimizes governance overhead, but it provides
  the project with the least leverage to ensure that improvements to the core
  toolchain flow back to the public project.
- If Arc later needs explicit contributor patent terms, a DCO/CLA, or stronger
  reciprocity, those policies would need to supplement or coexist with the
  license; changing the license for existing contributors and downstream code
  would not be automatic.

### BSD-3-Clause

Advantages for Arc:

- The [BSD-3-Clause license](https://opensource.org/license/bsd-3-clause) is
  permissive and allows redistribution in source and binary form, with or
  without modification.
- It is suitable for a compiler, runtime, standard library, SDK, documentation,
  examples, and package tools that should be usable by commercial and
  non-commercial downstream projects.
- Its explicit no-endorsement condition helps prevent a distributor from
  implying that the Arc project or its contributors endorse a derivative
  product.
- Like MIT, it is comparatively easy to explain to package authors and to
  include in registry metadata and release archives.

Obligations and limitations:

- Source redistributions must retain the copyright notice, conditions, and
  disclaimer.
- Binary redistributions must reproduce those notices and disclaimers in the
  documentation or other materials provided with the distribution.
- The project name or contributor names cannot be used to endorse or promote
  products without permission.
- The short BSD-3-Clause text does not provide an express patent grant. It also
  does not require downstream publication of modifications.

Long-term implications:

- BSD-3-Clause is a good fit if Arc values permissive reuse and the explicit
  endorsement safeguard more than explicit patent language.
- Its practical governance profile is close to MIT. The additional notice and
  endorsement condition create a small amount of release-process work but not
  a reciprocal contribution obligation.
- As with MIT, a future desire for patent commitments or mandatory upstreaming
  would require additional policy and contributor-management work.

### Apache-2.0

Advantages for Arc:

- The [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) is
  permissive and supports commercial use, modification, redistribution, and
  integration into larger works.
- It provides an express contributor patent license for patent claims that the
  contributor can license and that are necessarily infringed by the
  contribution or combination described by the license.
- It includes a patent-litigation termination mechanism: initiating certain
  patent litigation over the work can terminate the patent license received
  under the license.
- Its explicit treatment of modified files, copyright/patent/trademark/attribution
  notices, and a `NOTICE` file gives Arc a clearer release and attribution
  process as the toolchain and ecosystem grow.
- It works well for a compiler and SDK intended to be embedded in commercial
  build systems while retaining a clear open-source contribution baseline.

Obligations and limitations:

- Redistributors must provide a copy of the license, mark modified files where
  required, preserve relevant notices, and follow the `NOTICE` requirements
  when applicable.
- The license does not grant trademark rights. Arc's name, logo, and marks
  need a separate trademark or branding policy.
- The patent grant has defined scope and exceptions; it is not a guarantee that
  Arc has no patent risk or that every third-party dependency is covered.
- It is longer and more operationally demanding than MIT or BSD-3-Clause.

Long-term implications:

- Apache-2.0 gives Arc a strong permissive foundation with an explicit patent
  framework and enough notice structure for a multi-component toolchain.
- It does not force a downstream proprietary product to publish its changes,
  which improves commercial adoption but means Arc cannot rely on copyleft to
  guarantee ecosystem reciprocity.
- The project would need disciplined `NOTICE`, dependency-license, contributor,
  and trademark processes. That overhead is an intentional governance cost,
  not a reason to omit required notices.

### MPL-2.0

Advantages for Arc:

- The [Mozilla Public License 2.0](https://www.mozilla.org/en-US/MPL/2.0/)
  provides an express patent grant and permits a larger work to contain MPL
  files alongside code under other terms.
- Its file-level copyleft can require changes to covered Arc files to remain
  available under MPL-2.0 while allowing proprietary or differently licensed
  code to surround or combine with those files under the license's conditions.
- This can protect improvements to core compiler, runtime, or SDK files without
  automatically imposing strong copyleft on every application that uses an Arc
  package or tool.
- The model may be attractive if Arc wants visible upstream improvements to
  selected core files while retaining practical commercial integration.

Obligations and limitations:

- Distributors must understand which files are covered, preserve notices, and
  make source available for covered code and covered modifications according to
  the license.
- Executable distribution and larger-work combinations require careful handling
  of source-availability, notices, and license boundaries.
- The file-level boundary must be maintained as code is moved, generated,
  vendored, split, or combined. This makes package-registry metadata and
  monorepo governance more complex than under MIT, BSD, or Apache.
- Compatibility with other licenses and any secondary-license choice must be
  reviewed component by component; compatibility cannot be inferred from the
  project name alone.

Long-term implications:

- MPL-2.0 is a middle position between permissive licensing and strong
  copyleft. It can preserve an open core while keeping integration options
  available.
- It places a continuing burden on maintainers to track file boundaries and
  source-distribution obligations across compiler, runtime, SDK, packages,
  generated code, and examples.
- It may produce a more deliberate governance model, but that complexity could
  discourage small package authors or make future relicensing of mixed files
  difficult.

### GPL-3.0

Advantages for Arc:

- The [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.en.html)
  strongly protects the freedoms to use, study, modify, and redistribute
  covered software by requiring corresponding source and the same essential
  freedoms for covered distributions.
- It includes an express contributor patent license and patent-retaliation
  protections described in the license.
- It can ensure that improvements to a distributed Arc compiler, runtime, SDK,
  or other covered tool remain available to the community under the same
  license, subject to the license's detailed rules.
- GPL-3.0 permits charging for copies and support; copyleft is not a ban on
  commercial activity.

Obligations and limitations:

- Distribution of a covered work generally requires the corresponding source,
  license notices, and preservation of recipients' rights under GPL-3.0.
- Covered combinations and derivative works can bring the combined work under
  strong copyleft. Linking, bundling, plugins, runtimes, and package-level
  integration therefore need careful legal analysis rather than informal
  assumptions.
- Distribution of covered software in certain consumer products can trigger
  installation-information obligations under the license.
- GPL-3.0 can be incompatible with proprietary embedding or with dependencies
  whose licenses cannot be combined under GPL terms. Package authors and
  commercial toolchain integrators may therefore face higher adoption costs.

Long-term implications:

- GPL-3.0 gives Arc the strongest default protection against closed
  redistributions of the covered compiler/toolchain and covered improvements.
- It may reduce commercial embedding, proprietary SDK integration, and package
  combinations that Arc otherwise wants to encourage.
- It requires a mature compliance and support process: source corresponding to
  binaries, notices, dependency review, contribution provenance, and clear
  guidance for generated programs and runtime linking.
- Choosing GPL-3.0 would be a deliberate governance commitment to reciprocity,
  not merely a technical packaging choice.

## Implications by Arc component

| Arc component | MIT/BSD-3-Clause | Apache-2.0 | MPL-2.0 | GPL-3.0 |
|---|---|---|---|---|
| Compiler and toolchain | Broad reuse and proprietary integration; no required upstreaming | Same broad reuse plus explicit patent/notice framework | Covered-file changes remain reciprocal; surrounding tools can use other terms | Distributed covered compiler improvements remain strongly reciprocal |
| Runtime and standard library | Easy to embed in applications and vendor products | Easy to embed with stronger patent/notice handling | File boundaries and linking/source duties must be managed | Embedding can impose strong copyleft depending on the covered combination |
| SDK and development tools | Lowest adoption friction | Low friction with more formal notices | Moderate friction from covered-file source duties | Highest integration/compliance friction |
| Package registry/ecosystem | Simple metadata and broad compatibility | Manage license plus NOTICE/dependency metadata | Must track covered files and compatible combinations | Must enforce/communicate strong copyleft and source obligations |
| Documentation/examples | Simple reuse with notices | Reuse with license and attribution/NOTICE handling | Covered example files may carry reciprocal duties | Examples may impose GPL terms on redistributed covered code |
| External contributions | Simple copyright and notice process; no automatic patent grant | Add contributor copyright plus explicit patent framework and NOTICE discipline | Add file-level ownership and boundary tracking | Add contributor provenance, patent, and strong-copyleft compliance |
| Commercial redistribution | Most permissive | Permissive and patent-explicit | Commercial use possible with file/source obligations | Commercial use possible, but covered redistribution must preserve GPL freedoms |

The exact treatment of a runtime, generated code, standard library, or package
must be decided with the final license text and the project's architecture. A
license recommendation cannot by itself settle whether generated Arc output is
covered, whether a runtime is linked or distributed separately, or how third-
party dependencies interact with the project.

## Approved decision — Apache License 2.0

Arc adopts **Apache License, Version 2.0** for Arc-owned repository content.
The approval authorizes the repository license change and the corresponding
notice/header updates. It does not assert that third-party tools are owned by
Arc or that their upstream licenses may be replaced.

The recommendation follows from the current goals:

1. Arc wants compiler, runtime, SDK, documentation, examples, and packages to
   be usable by both open and commercial projects.
2. Arc needs a permissive ecosystem license rather than a default requirement
   that every downstream application or tool be distributed under strong
   copyleft.
3. A self-hosting compiler project benefits from an express patent grant and a
   clear contribution/redistribution notice process as its toolchain grows.
4. Apache-2.0 supplies that patent and notice framework while avoiding the
   file-boundary complexity of MPL-2.0 and the stronger integration constraints
   of GPL-3.0.
5. The alternatives remain documented for historical decision context, but
   they are not the adopted project license.

If Arc later considers a relicensing or component-specific exception, it must
be recorded in a new decision record and must not silently replace this
project-wide Apache-2.0 decision.

## Decision

The approved project license is Apache License, Version 2.0 for Arc-owned
repository content. This section makes the Task 27 architecture-record scope
explicit; the detailed comparison, adoption evidence, and third-party boundary
above and below remain part of the Task 21 decision.

## Consequences

Arc must preserve the official license text, applicable notices, modification
and attribution information, and separate upstream licenses for third-party
material. The Apache-2.0 decision provides a permissive copyright and patent
framework but does not grant Arc trademarks, prove legal clearance, or decide
the licensing of generated programs or future dependencies. Those boundaries
must remain explicit in release and package metadata.

## Adoption and compliance checklist

The following adoption evidence is now present:

- `LICENSE` contains the complete unmodified official Apache License 2.0 text.
- `NOTICE` contains no invented copyright owner, author, or third-party
  attribution and points to the reviewed dependency boundary.
- Arc-owned Python, workflow, grammar, examples, fixtures, scripts, and tests
  have `SPDX-License-Identifier: Apache-2.0` headers in their native comment
  syntax.
- `docs/third-party-notices.md` records that no third-party source or binary is
  bundled and that temporary Python and host tools retain their upstream terms.
- `README.md` identifies the project license and links the notice records.
- Future external contributions must be reviewed for provenance, notices, and
  compatibility with Apache-2.0. The license does not grant Arc trademarks;
  branding policy remains a separate governance concern.

## Current evidence and status

- `Arc.md:7947` contains the authoritative Task 21 definition.
- `LICENSE` is the complete official Apache License 2.0 text from
  `https://www.apache.org/licenses/LICENSE-2.0.txt`; normalized UTF-8/SHA-256
  evidence is `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30`.
- `NOTICE`, `docs/third-party-notices.md`, README links, and SPDX headers are
  present for the adopted license boundary.
- Task 21 is `verified` after the focused license tests, full suite, audit
  generation, toolchain validation, and diff checks passed.
- The focused documentation test is
  `tests/test_task_21_license_comparison.py`; it verifies coverage and the
  adopted license, notice boundary, and Task 21 status.

## Official sources consulted

- [MIT License — Open Source Initiative](https://opensource.org/license/mit)
- [BSD 3-Clause License — Open Source Initiative](https://opensource.org/license/bsd-3-clause)
- [Apache License, Version 2.0 — Apache Software Foundation](https://www.apache.org/licenses/LICENSE-2.0)
- [Mozilla Public License, version 2.0](https://www.mozilla.org/en-US/MPL/2.0/)
- [GNU General Public License, version 3](https://www.gnu.org/licenses/gpl-3.0.en.html)
