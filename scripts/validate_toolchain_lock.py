# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LOCK = ROOT / "docs" / "toolchain-lock.json"
NATIVE_BLOCK_REASON = "The current Windows host has no verified x86-64 Linux/ELF assembler-linker path."
REQUIRED_HOST_TOOL_ROLES = {
    "compiler/toolchain",
    "assembler",
    "linker",
    "debugger",
    "build utilities",
    "test tools",
}


def validate_toolchain_lock(lock: dict[str, Any]) -> dict[str, Any]:
    """Validate declared pins without hiding an unavailable native toolchain."""

    errors: list[str] = []
    if lock.get("schema") != "arc-toolchain-lock-v1":
        errors.append("schema")

    bootstrap = lock.get("bootstrap")
    if not isinstance(bootstrap, dict):
        errors.append("bootstrap")
        bootstrap = {}
    if not bootstrap.get("language"):
        errors.append("bootstrap.language")
    if not bootstrap.get("version"):
        errors.append("bootstrap.version")

    host_tools = lock.get("host_tools")
    if not isinstance(host_tools, list) or not host_tools:
        errors.append("host_tools")
        host_tools = []
    else:
        observed_roles: set[str] = set()
        for index, tool in enumerate(host_tools):
            if not isinstance(tool, dict):
                errors.append(f"host_tools[{index}]")
                continue
            for field in ("name", "version", "role", "executable_path"):
                if not tool.get(field):
                    errors.append(f"host_tools[{index}].{field}")
            role = tool.get("role")
            if isinstance(role, str):
                observed_roles.add(role)
        for role in sorted(REQUIRED_HOST_TOOL_ROLES - observed_roles):
            errors.append(f"host_tools.role:{role}")

    native = lock.get("native_backend")
    if not isinstance(native, dict):
        errors.append("native_backend")
        native = {}
    native_status = native.get("status")
    if not native_status:
        errors.append("native_backend.status")

    if native_status == "not_available_on_current_host":
        native_report = {
            "status": "blocked",
            "reason": native.get("reason", NATIVE_BLOCK_REASON),
            "assembler": native.get("assembler"),
            "linker": native.get("linker"),
        }
    else:
        native_report = {
            "status": "pinned" if native_status == "pinned" else "unverified",
            "reason": native.get("reason", "native toolchain status requires review"),
            "assembler": native.get("assembler"),
            "linker": native.get("linker"),
        }

    return {
        "lock_valid": not errors,
        "errors": errors,
        "bootstrap": {
            "language": bootstrap.get("language"),
            "version": bootstrap.get("version"),
        },
        "host_tools": {
            "status": "pinned" if host_tools and not errors else "unverified",
            "count": len(host_tools),
            "roles": sorted({tool.get("role") for tool in host_tools if isinstance(tool, dict) and tool.get("role")}),
        },
        "native": native_report,
    }


def main(argv: list[str] | None = None) -> int:
    path = Path(argv[0]) if argv else DEFAULT_LOCK
    lock = json.loads(path.read_text(encoding="utf-8"))
    report = validate_toolchain_lock(lock)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["lock_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
