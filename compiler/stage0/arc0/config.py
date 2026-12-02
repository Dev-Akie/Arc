# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import os
import platform
from dataclasses import dataclass
from pathlib import Path
from typing import Any


DEFAULT_EDITION = "0.1"
DEFAULT_TARGET = "x86_64-linux-elf"
DEFAULT_OPTIMIZATION_MODE = "none"
DEFAULT_DIAGNOSTICS_FORMAT = "text"
SUPPORTED_OPTIMIZATION_MODES = ("none", "debug", "release", "size", "speed")
SUPPORTED_DIAGNOSTICS_FORMATS = ("text", "json")


class CompilerConfigError(ValueError):
    """Raised when a compiler configuration value is not well-formed."""


def _required_text(name: str, value: object) -> str:
    text = str(value).strip()
    if not text:
        raise CompilerConfigError(f"{name} must not be empty")
    return text


@dataclass(frozen=True, slots=True)
class CompilerConfig:
    """Immutable configuration shared by Stage 0 compiler entry points."""

    edition: str = DEFAULT_EDITION
    target: str = DEFAULT_TARGET
    optimization_mode: str = DEFAULT_OPTIMIZATION_MODE
    output_path: Path | None = None
    diagnostics_format: str = DEFAULT_DIAGNOSTICS_FORMAT

    def __post_init__(self) -> None:
        edition = _required_text("edition", self.edition)
        target = _required_text("target", self.target)
        optimization_mode = _required_text("optimization mode", self.optimization_mode).lower()
        diagnostics_format = _required_text("diagnostics format", self.diagnostics_format).lower()
        if optimization_mode not in SUPPORTED_OPTIMIZATION_MODES:
            allowed = ", ".join(SUPPORTED_OPTIMIZATION_MODES)
            raise CompilerConfigError(
                f"unsupported optimization mode {optimization_mode!r}; expected one of: {allowed}"
            )
        if diagnostics_format not in SUPPORTED_DIAGNOSTICS_FORMATS:
            allowed = ", ".join(SUPPORTED_DIAGNOSTICS_FORMATS)
            raise CompilerConfigError(
                f"unsupported diagnostics format {diagnostics_format!r}; expected one of: {allowed}"
            )

        output_path: Path | None
        if self.output_path is None:
            output_path = None
        else:
            output_text = os.fspath(self.output_path)
            if not str(output_text).strip():
                raise CompilerConfigError("output path must not be empty")
            output_path = Path(output_text)

        object.__setattr__(self, "edition", edition)
        object.__setattr__(self, "target", target)
        object.__setattr__(self, "optimization_mode", optimization_mode)
        object.__setattr__(self, "output_path", output_path)
        object.__setattr__(self, "diagnostics_format", diagnostics_format)

    @classmethod
    def from_namespace(cls, namespace: Any) -> "CompilerConfig":
        """Build a configuration from an argparse namespace or similar object."""

        return cls(
            edition=getattr(namespace, "edition", DEFAULT_EDITION),
            target=getattr(namespace, "target", DEFAULT_TARGET),
            optimization_mode=getattr(namespace, "optimization_mode", DEFAULT_OPTIMIZATION_MODE),
            output_path=getattr(namespace, "output_path", None),
            diagnostics_format=getattr(namespace, "diagnostics_format", DEFAULT_DIAGNOSTICS_FORMAT),
        )

    def to_dict(self) -> dict[str, str | None]:
        """Return a deterministic, JSON-compatible configuration mapping."""

        return {
            "edition": self.edition,
            "target": self.target,
            "optimization_mode": self.optimization_mode,
            "output_path": None if self.output_path is None else str(self.output_path),
            "diagnostics_format": self.diagnostics_format,
        }


def build_report(version: str, config: CompilerConfig | None = None) -> dict[str, object]:
    config = config or CompilerConfig()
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
            "triple": config.target,
            "abi": "System V AMD64" if config.target == DEFAULT_TARGET else None,
            "available": False,
        },
        "configuration": config.to_dict(),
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
