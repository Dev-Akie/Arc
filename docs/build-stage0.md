# Stage 0 deterministic build entry point

Official Task 783 is implemented by the bootstrap-only check:

```text
python scripts/build_stage0.py --check
```

The command parses every Python file under `compiler/stage0/arc0`, computes a
sorted SHA-256 source manifest, and prints a deterministic JSON document. It
does not emit an Arc executable, translate Arc source into Python, or replace
the future Arc-owned compiler. Its manifest explicitly reports
`"status": "bootstrap_compiler"` and `"native_output": false`.

The command is intentionally a foundation gate, not the native `arc build`
path. Native target selection, object emission, and linker integration remain
official Tasks 814–817 and are blocked until a reproducible target toolchain
is available.

The repository CI definition at
`.github/workflows/arc-bootstrap.yml` runs this check, byte-compilation, the
complete unittest suite, valid-example IR/formatter checks, invalid-fixture
rejection, and `git diff --check` on the declared Python 3.13 environment.
The workflow file is implemented but cannot be called `verified` until a
hosted CI run supplies evidence.
