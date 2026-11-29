# SPDX-License-Identifier: Apache-2.0

"""Generate the repository-controlled Arc roadmap project board.

The task definitions and phase boundaries are read from Arc.md.  The board is
not a replacement specification and it does not claim that a hosted GitHub
Projects board exists.  Statuses are imported from the existing individual
audits/tracker so that this artifact cannot silently invent completion.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
ARC_PATH = ROOT / "Arc.md"
AUDIT_PATH = ROOT / "docs" / "task-audit-1-770.json"
TRACKER_PATH = ROOT / "docs" / "task-tracker.md"
JSON_PATH = ROOT / "docs" / "project-board.json"
MARKDOWN_PATH = ROOT / "docs" / "project-board.md"

STATUS_VOCABULARY = (
    "verified",
    "implemented_not_verified",
    "partially_implemented",
    "not_started",
    "blocked",
    "deferred",
    "completed_out_of_sequence",
)

PART_NAMES = (
    "XXXI",
    "XXXVI",
    "XXXVII",
    "XXXVIII",
    "XXXIX",
    "XL",
)
PHASE_RE = re.compile(r"^(?:## \d+\. Phase|### Phase) ([A-Z]+) — (.+)$")
PART_RE = re.compile(r"^# Part ([A-Z]+) — .+$")
TASK_RE = re.compile(r"^(\d+)\.\s+(.+)$")
STATUS_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|.*?\|\s*`([^`]+)`\s*\|"
)


def load_statuses() -> dict[int, tuple[str, str]]:
    """Load status/evidence origins without changing any existing status."""

    audit = json.loads(AUDIT_PATH.read_text(encoding="utf-8"))
    statuses: dict[int, tuple[str, str]] = {
        int(record["task"]): (record["status"], "docs/task-audit-1-770.json")
        for record in audit["records"]
    }

    for line in TRACKER_PATH.read_text(encoding="utf-8").splitlines():
        match = STATUS_ROW_RE.match(line)
        if not match:
            continue
        task_id = int(match.group(1))
        if task_id >= 771:
            statuses[task_id] = (match.group(2), "docs/task-tracker.md")

    return statuses


def parse_roadmap() -> list[dict[str, Any]]:
    lines = ARC_PATH.read_text(encoding="utf-8").splitlines()
    parts: list[tuple[str, int, int]] = []
    for index, line in enumerate(lines):
        match = PART_RE.match(line)
        if match and match.group(1) in PART_NAMES:
            parts.append((match.group(1), index, len(lines)))
    for index in range(len(parts) - 1):
        part_name, start, _ = parts[index]
        parts[index] = (part_name, start, parts[index + 1][1])

    phases: list[dict[str, Any]] = []
    for part_name, part_start, part_end in parts:
        part_phases: list[tuple[str, str, int]] = []
        for index in range(part_start, part_end):
            match = PHASE_RE.match(lines[index])
            if match:
                part_phases.append((match.group(1), match.group(2), index))
        for index, (phase_id, title, phase_start) in enumerate(part_phases):
            phase_end = part_phases[index + 1][2] if index + 1 < len(part_phases) else part_end
            phases.append(
                {
                    "id": phase_id,
                    "title": title,
                    "source_part": f"Part {part_name}",
                    "source_line": phase_start + 1,
                    "start_line": phase_start,
                    "end_line": phase_end,
                    "tasks": [],
                }
            )

    statuses = load_statuses()
    next_task_id = 1
    for phase in phases:
        for line_index in range(phase["start_line"] + 1, phase["end_line"]):
            match = TASK_RE.match(lines[line_index])
            if not match:
                continue
            task_id = int(match.group(1))
            if task_id < next_task_id:
                # Later roadmap text contains explanatory numbered lists.  It
                # cannot replace the monotonic global task sequence.
                continue
            if task_id != next_task_id:
                raise ValueError(
                    f"roadmap task sequence gap before {task_id} at Arc.md:{line_index + 1}; "
                    f"expected {next_task_id}"
                )
            status, status_source = statuses.get(task_id, ("not_started", "Arc.md status default"))
            if status not in STATUS_VOCABULARY:
                raise ValueError(f"unsupported status {status!r} for task {task_id}")
            phase["tasks"].append(
                {
                    "id": task_id,
                    "definition": match.group(2),
                    "status": status,
                    "status_source": status_source,
                    "source_line": line_index + 1,
                }
            )
            next_task_id += 1

    if next_task_id != 861:
        raise ValueError(f"expected tasks 1–860, stopped before {next_task_id}")
    if len(phases) != 64:
        raise ValueError(f"expected 64 phases, found {len(phases)}")
    if sum(len(phase["tasks"]) for phase in phases) != 860:
        raise ValueError("phase/task board does not contain exactly 860 tasks")
    return phases


def board_document(phases: list[dict[str, Any]]) -> dict[str, Any]:
    clean_phases: list[dict[str, Any]] = []
    for phase in phases:
        tasks = phase["tasks"]
        clean_phases.append(
            {
                "id": phase["id"],
                "title": phase["title"],
                "source_part": phase["source_part"],
                "source_line": phase["source_line"],
                "task_start": tasks[0]["id"],
                "task_end": tasks[-1]["id"],
                "task_count": len(tasks),
                "tasks": tasks,
            }
        )
    return {
        "schema": "arc-project-board-v1",
        "source": "Arc.md",
        "board_scope": "repository-controlled",
        "external_hosted_board_claim": False,
        "phase_count": len(clean_phases),
        "task_count": sum(phase["task_count"] for phase in clean_phases),
        "status_vocabulary": list(STATUS_VOCABULARY),
        "phases": clean_phases,
    }


def markdown_document(board: dict[str, Any]) -> str:
    lines = [
        "<!-- SPDX-License-Identifier: Apache-2.0 -->",
        "",
        "# Arc project board",
        "",
        "This repository-controlled board is generated from the authoritative `Arc.md` roadmap.",
        "It contains all 64 roadmap phases and all 860 global task IDs. Each task is a separate",
        "card under its phase lane; the project is not represented as one issue.",
        "",
        "No external hosted project board is claimed by this artifact. GitHub repository governance",
        "is recorded separately in `docs/task-025-governance-configuration.md`; this board does not",
        "invent or imply GitHub Projects permissions, a hosted board URL, or external credentials.",
        "",
        "Status values are imported from `docs/task-audit-1-770.json` and `docs/task-tracker.md`.",
        "Tasks without implementation evidence retain the roadmap's documented `not_started`",
        "default. The task definition and source line remain authoritative in `Arc.md`.",
        "",
        "## Board index",
        "",
        "| Phase | Task IDs | Cards | Source |",
        "|---|---:|---:|---|",
    ]
    for phase in board["phases"]:
        lines.append(
            f"| Phase {phase['id']} — {phase['title']} | "
            f"{phase['task_start']}–{phase['task_end']} | {phase['task_count']} | "
            f"{phase['source_part']}, `Arc.md:{phase['source_line']}` |"
        )

    for phase in board["phases"]:
        lines.extend(
            [
                "",
                f"## Phase {phase['id']} — {phase['title']}",
                "",
                f"Source: {phase['source_part']}, `Arc.md:{phase['source_line']}`. "
                f"Task cards {phase['task_start']}–{phase['task_end']}; {phase['task_count']} cards.",
            ]
        )
        for task in phase["tasks"]:
            lines.extend(
                [
                    "",
                    f"### Task {task['id']}: `{task['status']}`",
                    "",
                    f"- Definition: {task['definition']}",
                    f"- Source: `Arc.md:{task['source_line']}`",
                    f"- Status source: `{task['status_source']}`",
                ]
            )
    return "\n".join(lines) + "\n"


def main() -> int:
    board = board_document(parse_roadmap())
    JSON_PATH.write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MARKDOWN_PATH.write_text(markdown_document(board), encoding="utf-8")
    print(
        f"wrote {JSON_PATH} ({board['phase_count']} phases, {board['task_count']} tasks) and "
        f"{MARKDOWN_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
