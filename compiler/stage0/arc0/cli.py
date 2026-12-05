# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import replace
from pathlib import Path

from .ast import ast_to_data
from .buildlog import BuildLog
from .config import (
    DEFAULT_DIAGNOSTICS_FORMAT,
    DEFAULT_EDITION,
    DEFAULT_OPTIMIZATION_MODE,
    DEFAULT_TARGET,
    SUPPORTED_DIAGNOSTICS_FORMATS,
    SUPPORTED_OPTIMIZATION_MODES,
    CompilerConfig,
    CompilerConfigError,
    build_report,
)
from .diagnostics import Diagnostic, DiagnosticBag, RuntimeFailure, format_diagnostic
from .formatter import format_source
from .ir import IRVerificationError, IRVerifier
from .lowering import LoweringError, lower_program
from .pipeline import compile_source, run_source
from .source import SourceLoadError, load_source_file


VERSION = "arc-seed 0.1.0-stage0"
SOURCE_COMMANDS = ("tokens", "ast", "check", "run", "build", "ir", "fmt")
REQUIRED_TASK_78_COMMANDS = ("check", "tokens", "ast", "build", "run", "version")


def terminal_color_enabled(stream=None) -> bool:
    """Return whether human-readable output should use ANSI terminal colors."""
    output_stream = sys.stderr if stream is None else stream
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("TERM", "").lower() == "dumb":
        return False
    try:
        return bool(output_stream.isatty())
    except (AttributeError, OSError, ValueError):
        return False


def add_json_option(command: argparse.ArgumentParser) -> None:
    """Allow the diagnostic/report format flag before or after a command."""
    command.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        default=argparse.SUPPRESS,
        help="render diagnostics or reports as JSON",
    )


def add_config_options(command: argparse.ArgumentParser, *, suppress_defaults: bool) -> None:
    """Add the shared compiler configuration options to a parser."""

    default = argparse.SUPPRESS if suppress_defaults else DEFAULT_EDITION
    command.add_argument("--edition", default=default, help="language edition (default: 0.1)")
    default = argparse.SUPPRESS if suppress_defaults else DEFAULT_TARGET
    command.add_argument("--target", default=default, help="compiler target triple")
    default = argparse.SUPPRESS if suppress_defaults else DEFAULT_OPTIMIZATION_MODE
    command.add_argument(
        "--optimization-mode",
        "--optimization",
        "--opt-level",
        dest="optimization_mode",
        choices=SUPPORTED_OPTIMIZATION_MODES,
        default=default,
        help="optimization mode",
    )
    default = argparse.SUPPRESS if suppress_defaults else None
    command.add_argument("-o", "--output", dest="output_path", default=default, help="compiler output path")
    default = argparse.SUPPRESS if suppress_defaults else DEFAULT_DIAGNOSTICS_FORMAT
    command.add_argument(
        "--diagnostics-format",
        choices=SUPPORTED_DIAGNOSTICS_FORMATS,
        default=default,
        help="diagnostic format (default: text)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="arc-seed", description="Arc 0.1 Stage 0 compiler and reference evaluator")
    parser.add_argument("--json", action="store_true", dest="json_output", help="render diagnostics or reports as JSON")
    add_config_options(parser, suppress_defaults=False)
    sub = parser.add_subparsers(dest="command", required=True)
    version = sub.add_parser("version", help="show the Stage 0 version and capability report")
    add_json_option(version)
    add_config_options(version, suppress_defaults=True)
    for name in SOURCE_COMMANDS[:-1]:
        command = sub.add_parser(name)
        command.add_argument("source", help="path to a .Arc source file")
        add_json_option(command)
        add_config_options(command, suppress_defaults=True)
    fmt = sub.add_parser("fmt")
    fmt.add_argument("source", help="path to a .Arc source file")
    fmt.add_argument("--check", action="store_true", help="fail if the file is not formatted")
    add_json_option(fmt)
    add_config_options(fmt, suppress_defaults=True)
    return parser


def read_source(path_text: str | None, diagnostics: DiagnosticBag):
    if not path_text:
        diagnostics.add("ARC001", "a source file path is required")
        return None
    try:
        return load_source_file(path_text).text
    except SourceLoadError as error:
        diagnostics.add(error.code, error.message, file=path_text)
        return None


def read_source_bytes(path_text: str | None, diagnostics: DiagnosticBag) -> bytes | None:
    """Read the original file bytes for byte-exact formatter check mode."""
    if not path_text:
        diagnostics.add("ARC001", "a source file path is required")
        return None
    try:
        return Path(path_text).read_bytes()
    except FileNotFoundError:
        diagnostics.add("ARC002", f"source file not found: {path_text}", file=path_text)
    except OSError as error:
        detail = error.strerror or error.__class__.__name__
        diagnostics.add("ARC004", f"cannot read source file: {path_text}: {detail}", file=path_text)
    return None


def print_diagnostics(
    diagnostics: DiagnosticBag,
    as_json: bool,
    *,
    editor_json: bool = False,
    command: str = "check",
    source: str | None = None,
    configuration: CompilerConfig | None = None,
) -> None:
    if not diagnostics.items:
        return
    if as_json:
        if editor_json:
            print(
                diagnostics.as_editor_json(
                    command=command,
                    source=source,
                    configuration=configuration,
                )
            )
        else:
            print(diagnostics.as_json())
    else:
        color = terminal_color_enabled(sys.stderr)
        for diagnostic in diagnostics.items:
            print(format_diagnostic(diagnostic, color=color), file=sys.stderr)


def print_runtime_failure(
    failure: RuntimeFailure,
    as_json: bool,
    *,
    editor_json: bool = False,
    command: str = "run",
    source: str | None = None,
    configuration: CompilerConfig | None = None,
) -> None:
    diagnostic = Diagnostic(failure.code, "error", failure.message, failure.span)
    if as_json:
        if editor_json:
            bag = DiagnosticBag()
            bag.items.append(diagnostic)
            print(
                bag.as_editor_json(
                    command=command,
                    source=source,
                    configuration=configuration,
                ),
                file=sys.stderr,
            )
        else:
            print(json.dumps([diagnostic.to_dict()], indent=2, sort_keys=True), file=sys.stderr)
    else:
        print(format_diagnostic(diagnostic, color=terminal_color_enabled(sys.stderr)), file=sys.stderr)


def print_build_log(log: BuildLog, *, as_json: bool) -> None:
    if as_json:
        print(log.as_json())
    else:
        print(log.as_text(), file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        config = CompilerConfig.from_namespace(args)
    except CompilerConfigError as error:
        print(f"arc-seed: invalid compiler configuration: {error}", file=sys.stderr)
        return 2
    legacy_json = bool(getattr(args, "json_output", False))
    if legacy_json and config.diagnostics_format != "json":
        config = replace(config, diagnostics_format="json")
    as_json = config.diagnostics_format == "json" or legacy_json
    editor_json = config.diagnostics_format == "json" and not legacy_json
    if args.command == "version":
        report = build_report(VERSION, config)
        if as_json:
            print(json.dumps(report, indent=2, sort_keys=True))
        else:
            print(VERSION)
            print(f"status: {report['status']}")
            print(f"bootstrap: {report['bootstrap']['language']} {report['bootstrap']['version']} (temporary)")
            print(f"host: {report['host']['os']}-{report['host']['architecture']}")
            print(f"target: {report['target']['triple']} ({report['target']['abi']})")
            print(f"edition: {config.edition}")
            print(f"optimization: {config.optimization_mode}")
            print(f"output: {config.output_path if config.output_path is not None else '<none>'}")
            print(f"diagnostics: {config.diagnostics_format}")
            print(f"features: {', '.join(report['features'])}")
            print(f"native backend: {report['build']['native_backend']}")
            print(f"build: {report['build']['entry_point']}")
        return 0

    if args.command == "fmt":
        diagnostics = DiagnosticBag()
        original_bytes = read_source_bytes(args.source, diagnostics) if args.check else None
        if args.check and original_bytes is None:
            print_diagnostics(
                diagnostics,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 2
        text = read_source(args.source, diagnostics)
        if text is None:
            print_diagnostics(
                diagnostics,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 2
        formatted, result = format_source(text, args.source)
        if formatted is None:
            print_diagnostics(
                result,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 1
        if args.check:
            if formatted.encode("utf-8") != original_bytes:
                print(f"{args.source}: not formatted")
                return 1
            print(f"{args.source}: formatted")
            return 0
        try:
            Path(args.source).write_bytes(formatted.encode("utf-8"))
        except OSError as error:
            detail = error.strerror or error.__class__.__name__
            print(f"arc-seed: cannot write formatted source: {args.source}: {detail}", file=sys.stderr)
            return 2
        print(f"formatted {args.source}")
        return 0

    if args.command == "build":
        build_log = BuildLog(args.command, args.source, config)
        diagnostics = DiagnosticBag()
        text = read_source(args.source, diagnostics)
        if text is None:
            build_log.record("source.load", "failed", diagnostic_count=len(diagnostics.items))
            build_log.add_diagnostics(diagnostics.items)
            build_log.finish("failed", exit_code=2)
            if editor_json:
                print_build_log(build_log, as_json=True)
            else:
                print_build_log(build_log, as_json=False)
                print_diagnostics(diagnostics, as_json=False)
            return 2

        build_log.record("source.load", "succeeded", encoding="utf-8")
        result = compile_source(text, args.source)
        if not result.ok:
            build_log.record("compile", "failed", diagnostic_count=len(result.diagnostics.items))
            build_log.add_diagnostics(result.diagnostics.items)
            build_log.finish("failed", exit_code=1)
            if editor_json:
                print_build_log(build_log, as_json=True)
            else:
                print_build_log(build_log, as_json=False)
                print_diagnostics(result.diagnostics, as_json=False)
            return 1

        build_log.record("compile", "succeeded", diagnostic_count=0)
        build_log.record("native.backend", "unavailable", reason="stage0")
        build_log.add_diagnostics(
            [Diagnostic("ARC517", "error", "native backend is not implemented in Stage 0")]
        )
        build_log.finish("failed", exit_code=2)
        if editor_json:
            print_build_log(build_log, as_json=True)
        else:
            print_build_log(build_log, as_json=False)
            print(
                "arc-seed: native backend is not implemented in Stage 0; use `run` for the reference evaluator",
                file=sys.stderr,
            )
        return 2

    diagnostics = DiagnosticBag()
    text = read_source(args.source, diagnostics)
    if text is None:
        print_diagnostics(
            diagnostics,
            as_json,
            editor_json=editor_json,
            command=args.command,
            source=args.source,
            configuration=config,
        )
        return 2
    result = compile_source(text, args.source)
    if args.command == "ir":
        if not result.ok:
            print_diagnostics(result.diagnostics, as_json)
            return 1
        try:
            module = lower_program(result.program)
            IRVerifier.assert_valid(module)
        except LoweringError as failure:
            diagnostics = DiagnosticBag()
            diagnostics.add(failure.code, failure.message, failure.span)
            print_diagnostics(
                diagnostics,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 1
        except IRVerificationError as failure:
            diagnostics = DiagnosticBag()
            diagnostics.add("ARC516", str(failure))
            print_diagnostics(
                diagnostics,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 1
        print(module.render(), end="")
        print("verified arc-ir-v1")
        return 0
    if args.command == "tokens":
        for token in result.tokens:
            print(token.describe())
        print_diagnostics(
            result.diagnostics,
            as_json,
            editor_json=editor_json,
            command=args.command,
            source=args.source,
            configuration=config,
        )
        return 1 if result.diagnostics.has_errors else 0
    if args.command == "ast":
        print(json.dumps(ast_to_data(result.program), indent=2, sort_keys=True))
        print_diagnostics(
            result.diagnostics,
            as_json,
            editor_json=editor_json,
            command=args.command,
            source=args.source,
            configuration=config,
        )
        return 1 if result.diagnostics.has_errors else 0
    if args.command == "check":
        if editor_json:
            print(
                result.diagnostics.as_editor_json(
                    command=args.command,
                    source=args.source,
                    configuration=config,
                )
            )
        else:
            print_diagnostics(result.diagnostics, as_json)
        if result.ok:
            if not editor_json:
                print(f"ok {args.source}")
            return 0
        return 1
    if args.command == "run":
        if not result.ok:
            print_diagnostics(
                result.diagnostics,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 1
        evaluator_result, execution, failure = run_source(text, args.source, output=sys.stdout)
        if failure is not None:
            print_runtime_failure(
                failure,
                as_json,
                editor_json=editor_json,
                command=args.command,
                source=args.source,
                configuration=config,
            )
            return 1
        assert execution is not None
        return execution.exit_code
    return 2
