# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import platform


def build_report(version: str) -> dict[str, object]:
    architecture = platform.machine().lower().replace("amd64", "x86_64")
    return {
        "version": version,
        "status": "bootstrap_compiler",
        "bootstrap": {
            "language": "Python",
            "version": platform.python_version(),
            "permanent": False,
        },
        "host": {
            "os": platform.system().lower(),
            "architecture": architecture,
        },
        "target": {
            "triple": "x86_64-linux-elf",
            "abi": "System V AMD64",
            "available": False,
        },
        "features": [
            "source-loader",
            "lexer",
            "parser",
            "semantic-checker",
            "reference-evaluator",
            "typed-ir",
            "verified-cfg",
            "formatter",
        ],
        "build": {
            "entry_point": "scripts/build_stage0.py --check",
            "native_backend": "unavailable",
        },
    }
