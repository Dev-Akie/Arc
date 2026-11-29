<!-- SPDX-License-Identifier: Apache-2.0 -->

# ADR 0013: Arc package trust model

Status: Accepted as the future package-ecosystem security policy; package manager and registry implementation are not started

Authority: Global Task 27, the package/registry requirements in `Arc.md`, and
the project's supply-chain and self-hosting boundaries.

## Context

Arc's future package registry must make dependency selection reproducible and
must not turn package installation into silent arbitrary code execution. A
package name or version is not proof of identity, and a checksum alone proves
integrity only relative to a trusted expected value. The model must also
preserve license metadata and distinguish project policy from third-party
ownership.

## Decision

Use a fail-closed, signed-metadata and content-addressed trust model:

1. Every package is identified by a normalized registry namespace/name and an
   immutable version plus source/artifact digest. A manifest expresses the
   requested compatibility range; a lockfile records the exact resolved
   package version, source, digest, edition, target/ABI constraints, and
   dependency graph.
2. The registry publishes signed package metadata and signed release/index
   statements. The client verifies the configured registry trust root and
   maintainer key, then verifies the downloaded content digest before using a
   package. Signature, digest, edition, license, or metadata mismatch is a
   hard error rather than a warning that silently proceeds.
3. Trust is explicit and tiered: official Arc packages, verified maintainer
   packages, and community packages are distinguishable in metadata. A tier is
   provenance information, not a promise that code is bug-free or safe.
4. Package builds are data-only by default. Build scripts, native code, FFI,
   network access, and filesystem access require explicit manifest declarations
   and a user-selected capability policy. A package must not gain authority
   merely because it is present in the dependency graph.
5. Registries support key rotation, revocation/yanking, audit history, and
   reproducible release metadata. A lockfile remains usable only while its
   recorded content and trust policy continue to validate; a revoked package
   must be reported with an actionable error and never silently substituted.
6. Package metadata carries the package license, notices, source provenance,
   and dependency licenses. Apache-licensed Arc content does not relicense
   third-party packages or tools; each dependency keeps its upstream terms.

The initial implementation may support only a local, signed-offline registry
fixture or a restricted registry protocol, but it must use the same identity,
digest, signature, and policy concepts before a public ecosystem is declared.

## Consequences

- Reproducible lockfiles and content hashes make dependency resolution
  auditable and prevent an index update from silently replacing bytes.
- Signature/key management becomes a real operational dependency: trust roots,
  maintainer keys, rotation, revocation, and recovery must be documented.
- Capability prompts and fail-closed policy reduce surprise install/build code
  execution but can make packages with native or generated build steps more
  explicit and less convenient.
- A registry can distinguish provenance without claiming that a community
  package has been security-audited.
- Package tooling, compiler editions, targets, licenses, and the runtime must
  remain separately versioned; a package trust decision does not implement any
  of those systems.

## Evidence

- `Arc.md` specifies package identity, manifests, lockfiles, reproducible
  builds, release signing, security, and registry requirements across its
  package/toolchain sections.
- `decisions/0005-license-status.md` and `docs/third-party-notices.md`
  establish the license and third-party boundary that package metadata must
  preserve.
- `docs/toolchain-lock.json` and the Stage 0 build/audit scripts demonstrate
  the project's existing preference for explicit pins and reproducible checks;
  they are not package-registry implementation evidence.

## Review and exit criteria

Revisit this ADR before implementing the package manifest schema, registry
protocol, signing/key service, native capability model, or public package
publishing. The package manager must add protocol tests, signature/digest
negative tests, lockfile reproducibility tests, revocation tests, and
permission-boundary tests before this policy can be called implemented.
