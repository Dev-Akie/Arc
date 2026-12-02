# SPDX-License-Identifier: Apache-2.0

"""Deterministic Stage 0 build events and editor-facing output."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .config import CompilerConfig
from .diagnostics import Diagnostic, EDITOR_DIAGNOSTICS_SCHEMA


BUILD_LOG_SCHEMA = "arc-build-log-v1"


def _json_value(value: object) -> object:
    """Normalize the small deterministic value set allowed in event details."""

    if isinstance(value, Path):
        return str(value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(key): _json_value(item) for key, item in sorted(value.items(), key=lambda item: str(item[0]))}
    if isinstance(value, (list, tuple)):
        return [_json_value(item) for item in value]
    raise TypeError(f"build-log detail is not JSON-compatible: {type(value).__name__}")


@dataclass(frozen=True, slots=True)
class BuildEvent:
    """One ordered, timestamp-free build event."""

    sequence: int
    name: str
    status: str
    details: tuple[tuple[str, object], ...] = ()

    def __post_init__(self) -> None:
        if self.sequence < 1:
            raise ValueError("build-event sequence must be positive")
        if not str(self.name).strip():
            raise ValueError("build-event name must not be empty")
        if not str(self.status).strip():
            raise ValueError("build-event status must not be empty")
        normalized = tuple(
            (str(key), _json_value(value))
            for key, value in sorted(self.details, key=lambda item: str(item[0]))
        )
        object.__setattr__(self, "name", str(self.name))
        object.__setattr__(self, "status", str(self.status))
        object.__setattr__(self, "details", normalized)

    def to_dict(self) -> dict[str, object]:
        item: dict[str, object] = {
            "sequence": self.sequence,
            "name": self.name,
            "status": self.status,
        }
        item.update({key: value for key, value in self.details})
        return item


class BuildLog:
    """Collect a deterministic build trace without wall-clock or host IDs.

    The log is a public Stage 0 seam for command-line/editor tooling. Events
    are recorded in call order and serialized with stable key ordering. It is
    intentionally a build report; it does not imply that the unavailable
    native backend has emitted an executable.
    """

    def __init__(
        self,
        command: str,
        source: str | None,
        configuration: CompilerConfig | None = None,
    ) -> None:
        self.command = str(command).strip()
        if not self.command:
            raise ValueError("build-log command must not be empty")
        self.source = None if source is None else str(source)
        self.configuration = configuration or CompilerConfig()
        self._events: list[BuildEvent] = []
        self._diagnostics: list[Diagnostic] = []
        self._result: dict[str, object] | None = None
        self.record("command.start", "started")

    @property
    def events(self) -> tuple[BuildEvent, ...]:
        return tuple(self._events)

    @property
    def diagnostics(self) -> tuple[Diagnostic, ...]:
        return tuple(self._diagnostics)

    @property
    def result(self) -> dict[str, object] | None:
        return None if self._result is None else dict(self._result)

    def record(self, name: str, status: str, **details: object) -> BuildEvent:
        if self._result is not None:
            raise ValueError("cannot append a build event after the log is finished")
        event = BuildEvent(len(self._events) + 1, name, status, tuple(details.items()))
        self._events.append(event)
        return event

    def add_diagnostics(self, diagnostics: Iterable[Diagnostic]) -> None:
        if self._result is not None:
            raise ValueError("cannot append diagnostics after the log is finished")
        self._diagnostics.extend(diagnostics)

    def finish(self, status: str, *, exit_code: int) -> None:
        if self._result is not None:
            raise ValueError("build-log is already finished")
        self.record("command.finish", status, exit_code=exit_code)
        self._result = {"status": str(status), "exit_code": int(exit_code)}

    def to_dict(self) -> dict[str, object]:
        result = self._result or {"status": "running", "exit_code": None}
        return {
            "schema": BUILD_LOG_SCHEMA,
            "tool": "arc-seed",
            "command": self.command,
            "source": self.source,
            "configuration": self.configuration.to_dict(),
            "events": [event.to_dict() for event in self._events],
            "diagnostics": [diagnostic.to_dict() for diagnostic in self._diagnostics],
            "result": dict(result),
        }

    def as_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2, sort_keys=True)

    def as_text(self) -> str:
        """Render the same ordered events as deterministic human-readable lines."""

        lines: list[str] = []
        for event in self._events:
            details = " ".join(
                f"{key}={value}" for key, value in event.details
            )
            suffix = f" {details}" if details else ""
            lines.append(f"build: [{event.sequence}] {event.name} {event.status}{suffix}")
        return "\n".join(lines)


__all__ = ["BUILD_LOG_SCHEMA", "EDITOR_DIAGNOSTICS_SCHEMA", "BuildEvent", "BuildLog"]
