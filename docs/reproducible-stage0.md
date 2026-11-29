# Stage 0 clean-build and reproducibility check

Official Task 788 is implemented by:

```text
python scripts/check_reproducible_stage0.py
```

The command computes the deterministic Stage 0 manifest in the working tree,
copies the repository to a clean temporary directory without `.git` or Python
cache files, recomputes the manifest, and runs the complete unittest suite in
that clean copy. It emits a machine-readable report only when the manifests
match and the clean-copy tests pass.

This is a bootstrap reproducibility gate. It does not prove native output,
target ABI correctness, self-hosting, or independence from Python; those
remain later official tasks.
