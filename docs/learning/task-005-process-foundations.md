# Global Task 5 — Process startup and process I/O

## Exact roadmap requirement

The authoritative global roadmap in `Arc.md` defines Task 5 as:

> Learn process startup, environment variables, arguments, standard input, standard output, standard error, and exit codes.

This record is the Task 5 learning deliverable. It explains the operating-system
concepts that a compiler-generated program participates in. It does not claim
that Arc's native runtime or executable backend is complete. The Python Stage 0
bootstrap, the separate reference evaluator, and the existing compiler source
remain unchanged.

## 1. Process startup

A process is a running instance of a program. An executable file is a stored
artifact; a process is the operating-system-managed execution state created
when that artifact is launched. The process normally has a virtual address
space, at least one thread, CPU state, handles or file descriptors, access
rights, environment data, arguments, and three conventional I/O streams.

The exact startup contract is operating-system- and ABI-specific, but a useful
high-level process startup sequence is:

```text
shell, launcher, or parent process
             |
             | program path + argument strings + environment + I/O bindings
             v
operating system creates process state
             |
             v
operating system loader maps executable and required libraries
             |
             v
loader selects the executable entry point and creates initial thread state
             |
             v
language/runtime startup prepares argc, argv, environment, and streams
             |
             v
user entry function (for example, main)
             |
             v
program reads input, writes output/diagnostics, and returns a status
             |
             v
operating system finishes the process and reports its exit status to a parent
```

The loader can map code and data, resolve or prepare dynamic-library
dependencies, apply relocations, create the initial stack layout, and establish
the initial memory protections. A language runtime may perform additional
initialization before calling the source-level entry function: it can prepare
standard streams, initialize runtime state, run startup hooks, or decode
arguments according to the language contract. The source-level `main` function
is therefore usually not the first machine instruction executed.

The parent process or shell can wait for the child to finish and observe its
exit status. If the process is terminated by an operating-system event such as
a signal or exception, the parent may receive additional platform-specific
termination information rather than an ordinary return value. The portable
lesson is that startup and termination are operating-system boundaries, not
ordinary function calls between two source files.

## 2. Environment variables

Environment variables are string key/value entries associated with a process
launch. Examples include `PATH`, `HOME`, `TEMP`, locale settings, and an
application-specific value such as `ARC_MODE=demo`. The launcher commonly
passes a snapshot of its environment to the child. A child can usually read its
own copy and can often change what it passes to descendants, but changing the
child's environment does not retroactively change the parent process's copy.

Environment variables are useful for configuration that should vary between
invocations without changing the executable or argument list:

```text
ARC_MODE=demo arc-seed run examples/hello.Arc
```

On PowerShell, the equivalent setup is conceptually:

```text
$env:ARC_MODE = "demo"
arc-seed run examples/hello.Arc
```

The syntax for assigning a variable is shell-specific, but the process-level
idea is the same: the launcher supplies a key/value mapping when it creates the
child.

Environment names and values are strings. A program must decide how to parse a
value as a number, path, boolean, or other configuration type and what to do if
the key is absent or malformed. Environment variables are inherited by
default only according to the launcher's policy; a launcher can remove,
replace, or selectively construct the environment.

Environment variables are not a secure secret store. They can be visible to
the process, child processes, diagnostic tools, crash reports, or other users
with sufficient permission. They are appropriate for ordinary configuration,
but secrets require an explicit security design.

## 3. Arguments

Arguments are strings supplied for one invocation of a process. A runtime
usually exposes them as an ordered array such as `argv`, together with a count
such as `argc`:

```text
arc-seed run examples/hello.Arc --limit 3
         |   |                   |       |
       argv[0] ...              argv[2] argv[3]
```

The exact value of `argv[0]` is a convention. It commonly contains the
program name or launch path, but portable code should not assume it is a
canonical absolute path. The remaining entries preserve the argument tokens
provided by the launcher.

The shell or launcher normally performs command-line parsing before the
program starts. Quoting, escaping, wildcard expansion, variable expansion,
and pipelines can change which strings reach `argv`. The program receives
tokens; it does not automatically receive the original unparsed command-line
text. A program may then apply its own option grammar, such as interpreting
`--limit` followed by `3`.

Arguments are a good fit for per-invocation choices such as an input path,
mode, or numeric limit. Environment variables are often a better fit for
ambient configuration shared by many child processes. Neither mechanism
should be confused with compile-time constants.

## 4. Standard input

Standard input, commonly called `stdin`, is the process's conventional input
stream. On POSIX-like systems it is conventionally file descriptor 0; other
systems expose an equivalent standard handle. It may be connected to a
terminal, a file, a pipe, a socket, or another producer. It is not guaranteed
to be a keyboard.

A read can block while waiting for data, can return fewer bytes or characters
than requested, or can report end-of-file (EOF). Interactive input often has
line buffering or terminal editing controlled by the terminal, while redirected
input behaves like a file or pipe. Programs should distinguish successful data,
EOF, and errors.

For example, the input side of a pipeline can supply data without a terminal:

```text
echo input.txt | arc-seed run examples/reader.Arc
```

The reader sees the bytes or characters produced by the left side through
`stdin`. It does not need to know whether the producer was `echo`, a file
redirect, or another process.

## 5. Standard output

Standard output, commonly called `stdout`, is the conventional stream for a
program's normal results. It is conventionally file descriptor 1 on POSIX-like
systems. A terminal often displays it, but a caller can redirect it to a file,
pipe it into another process, or capture it in an API.

Output may be buffered. A program that writes a line may not make the bytes
visible immediately if the stream is fully buffered, and a process that exits
normally usually flushes its standard streams as part of orderly termination.
The exact buffering policy depends on the runtime and whether the destination
is interactive. Explicit flushing is important when another process must see
progress before the producer finishes.

Keeping normal results on `stdout` allows a pipeline to consume them without
also consuming diagnostics. For example:

```text
arc-seed run examples/report.Arc > result.txt
```

The program's standard output is written to `result.txt` instead of the
terminal. The shell performs the redirection; the process still writes to its
standard-output stream.

## 6. Standard error

Standard error, commonly called `stderr`, is the conventional stream for
diagnostics, warnings, and failure explanations. It is conventionally file
descriptor 2 on POSIX-like systems. It is separate from `stdout` so that a
caller can preserve machine-readable results while displaying or logging
diagnostics elsewhere.

A common command-line arrangement is:

```text
arc-seed run examples/report.Arc > result.txt 2> errors.log
```

Normal results go to `result.txt`; diagnostics go to `errors.log`. A caller can
also combine the streams or leave both attached to the terminal. The shell's
redirection syntax is not the process's language syntax, but it binds the
process's standard handles before startup.

`stderr` is often configured with different buffering behavior from `stdout`,
especially for interactive diagnostics, but code should not rely on a universal
buffering rule. “Standard error” does not mean that every error is automatically
written there: the program or runtime must choose to emit a diagnostic.

## 7. Exit codes

An exit code is a small status value reported when a process terminates
normally. A parent process, shell, test runner, or operating-system API can
inspect it. By convention, `0` means success and a nonzero value means some
kind of failure or special condition. The meaning of a particular nonzero value
is an application contract; for example, a program might return `42` to signal
a particular result.

An exit code is not the same as text printed to `stdout` or `stderr`. A program
can print a successful result and still return a failure status, or return zero
without printing anything. The streams carry bytes or characters; the exit
status carries a compact outcome to the parent.

The width and range of the status exposed to a parent can be operating-system
specific, so portable programs should use a documented small set of values and
avoid depending on unportable high bits. Abnormal termination can also add
signal- or exception-related information. A language's `main` return contract
normally connects a source-level integer result to the process exit status,
but the runtime and operating system perform the final conversion.

For example:

```text
public int main() {
    print("completed");
    return 42;
}
```

The text is normal output, while `42` is the status observed by the caller.
Whether a shell displays that status, stores it in a variable, or uses it to
control a script is shell-specific.

## Relationships between startup, streams, and termination

The major relationships can be summarized as follows:

```text
parent / shell
      |
      | path, argv strings, environment, stdin/stdout/stderr bindings
      v
operating system loader
      |
      v
process + address space + initial thread + standard streams
      |
      v
runtime startup -> main(argc, argv, environment)
      |
      +--> read stdin
      +--> write normal results to stdout
      +--> write diagnostics to stderr
      |
      v
return / termination -> exit status observed by parent
```

Arguments and environment describe configuration at startup. Standard input,
standard output, and standard error are live streams during execution. The
exit code summarizes termination after execution. Redirection and pipelines
change stream bindings without changing the program's source-level logic.

### Comparison table

| Mechanism | Direction | Typical content | Lifetime/availability | Common use |
|---|---|---|---|---|
| Arguments | launcher to child | ordered invocation tokens | fixed at startup | file paths, options, one-run choices |
| Environment | launcher/parent to child | string key/value configuration | initialized at startup; inherited by descendants | ambient mode, paths, locale |
| `stdin` | producer to process | input bytes/characters | open during execution; may reach EOF | terminal input, files, pipelines |
| `stdout` | process to consumer | normal result bytes/characters | open during execution; may be redirected | results, data pipelines |
| `stderr` | process to observer | diagnostics and warnings | open during execution; independently redirectable | logs, human-readable errors |
| Exit code | process to parent | compact status value | available after termination | success/failure control flow |

## Practical examples

### Example 1: startup values are distinct channels

Imagine launching:

```text
ARC_MODE=demo arc-tool input.txt --limit 3
```

The launcher supplies `ARC_MODE=demo` through the environment. It supplies
`input.txt` and `--limit`/`3` as argument tokens. The program can read data from
`stdin` independently, write its result to `stdout`, write a warning to
`stderr`, and finally return an exit code. These channels have different
contracts even though they are configured by the same launch operation.

### Example 2: a pipeline connects processes

```text
producer | arc-tool > result.txt 2> errors.log
```

The shell starts the processes and connects the producer's `stdout` to
`arc-tool`'s `stdin`. It redirects `arc-tool`'s `stdout` to `result.txt` and
`stderr` to `errors.log`. The program does not need to open those paths to use
the streams; the shell establishes the bindings before startup.

### Example 3: a caller uses an exit status

```text
arc-tool input.txt
if the status is 0: continue the build
otherwise: stop and report the failure
```

The exact conditional syntax belongs to the calling shell or build system.
The important relationship is that the parent observes a status after the
child terminates. A diagnostic line in `errors.log` can explain the failure,
but the exit code is what makes automated control flow reliable.

### Example 4: an interactive program reaches EOF

A program reading `stdin` from a terminal may wait for a user line. The same
program reading from a redirected file eventually receives EOF. It should stop
at EOF rather than treating the absence of another line as an arbitrary empty
value. This is why a stream's source must not be assumed to be a terminal.

### Example 5: output and diagnostics remain separable

An Arc compiler could write a machine-readable token dump to `stdout` and a
warning about a deprecated construct to `stderr`. A test runner can capture the
token dump for comparison while displaying or separately asserting the warning.
Combining the streams would lose that separation, so the caller should choose
redirection intentionally.

## Common mistakes and misconceptions

1. **“A process is the same thing as an executable file.”** An executable is a
   stored program artifact; a process is a running instance with state and
   resources.
2. **“The source-level `main` is the first instruction.”** The loader and
   runtime startup code normally execute before `main`.
3. **“The shell's original command line arrives unchanged.”** The shell or
   launcher parses quoting, expansion, and pipelines, then supplies argument
   tokens.
4. **“Environment variables are a secure secret store.”** They are ordinary
   process-visible configuration and can be exposed through inheritance,
   diagnostics, or inspection.
5. **“`stdin` is always the keyboard.”** It can be a file, pipe, socket, or
   another redirected source.
6. **“`stdout` and `stderr` are interchangeable.”** They are separate streams
   so normal results and diagnostics can be redirected independently.
7. **“Printing an error means the process failed.”** A diagnostic is text; the
   parent should also inspect the exit status.
8. **“A nonzero exit code has one universal meaning.”** The zero/nonzero
   convention is common, but particular nonzero values are application and
   platform contracts.
9. **“A write is immediately visible.”** Buffering can delay output until a
   flush, newline policy, or orderly termination.

The misconception “stdout and stderr are interchangeable” is false: they are
separate streams with independent bindings so callers can preserve normal
results while routing diagnostics elsewhere.

## Knowledge-check questions and answers

1. **Question:** What does the operating system loader do before a normal
   source-level `main` function begins?

   **Answer:** The operating system loader maps the executable and required
   libraries, establishes initial process/thread state, selects the entry point,
   and the runtime then prepares arguments, environment, and streams before
   calling `main`.

2. **Question:** What are environment variables?

   **Answer:** Environment variables are string key/value configuration entries
   supplied with a process launch and commonly inherited by child processes.

3. **Question:** How are arguments different from environment variables?

   **Answer:** Arguments are ordered tokens for one invocation, while
   environment variables are a string key/value mapping normally used for
   ambient configuration.

4. **Question:** What is `stdin`?

   **Answer:** Stdin is the input stream bound to a process at startup; it can
   come from a terminal, file, pipe, socket, or another producer.

5. **Question:** Why are `stdout` and `stderr` separate?

   **Answer:** Standard output carries normal results and standard error carries
   diagnostics, allowing a caller to redirect or capture them independently.

6. **Question:** What is an exit code?

   **Answer:** An exit code is a compact status value reported when a process
   terminates normally so a parent, shell, or test runner can decide whether it
   succeeded.

7. **Question:** Does returning `42` mean that the text `42` is printed?

   **Answer:** No. Returning `42` supplies an exit status; printing `42` writes
   characters to a stream, usually `stdout`.

8. **Question:** What happens when `stdout` is redirected to a file?

   **Answer:** The process still writes to its standard-output stream, but the
   launcher or shell binds that stream to the file instead of the terminal.

9. **Question:** Why must a program handle EOF on `stdin`?

   **Answer:** Input may come from a finite file or pipe, so the producer can
   finish without another line; EOF tells the consumer to stop reading.

## Evidence coverage matrix

| Required Task 5 topic | Record evidence | Verification evidence |
|---|---|---|
| Process startup | Section 1; process definition, loader/runtime sequence, entry point, parent observation | `test_task_005_record_covers_exact_definition_and_all_topics`; startup relationship assertions |
| Environment variables | Section 2; inheritance, key/value strings, `ARC_MODE`, shell examples, security limits | Topic assertions and misconception/knowledge-check assertions |
| Arguments | Section 3; `argc`/`argv`, `argv[0]`, shell tokenization, options | Topic assertions and `argv[0]` practical-example assertion |
| Standard input | Section 4; terminal/file/pipe sources, blocking, EOF, pipeline example | Topic assertions and `echo input.txt` example assertion |
| Standard output | Section 5; normal results, buffering, redirection | Topic assertions and redirection assertions |
| Standard error | Section 6; diagnostics, independent redirection, logging | Topic assertions and `stderr`/diagnostic assertions |
| Exit codes | Section 7; zero/nonzero convention, `42` example, parent observation | Topic assertions, `42` assertion, and answered-check assertions |

The independent verification test checks the exact Task 5 wording, all seven
required topics, the startup/stream/exit relationships, practical examples,
misconceptions, answered knowledge checks, and this coverage matrix. Task 5 is
verified only when that test and the complete repository suite pass.
