# Global Task 8 — Terminal, filesystem, permissions, processes, and pipelines

**Status:** `verified`

Status: verified. Linux tools were not verified on the current Windows host;
the POSIX examples below are conceptual comparisons only.

**Exact authoritative definition from `Arc.md`:**

> Learn basic terminal use, filesystem paths, permissions, processes, and shell pipelines.

This is a systems-foundations learning record. It does not implement an Arc
compiler feature, change Arc syntax, or claim that the Arc compiler is native.
The examples were selected for the documented current bootstrap host: Windows
with PowerShell. POSIX commands are included as comparisons and useful future
equivalents; they were not claimed as verified commands on this host.

## 1. What a terminal is

A terminal is the interactive text interface through which a user exchanges
input and output with a shell or another program. The terminal window is the
host for the conversation; the shell is the command interpreter. PowerShell
parses a command, resolves a command name, binds arguments and parameters,
starts or invokes the selected command, and displays its output. `cmd.exe`,
PowerShell, Bash, and Zsh are different shells even when they are hosted by a
similar terminal application.

### Terminal-to-process diagram

The basic interaction is:

```text
keyboard / redirected input
          |
          v
terminal host <---- bytes / rendered text ----> shell
                                                |
                                                v
                                      command or child process
                                                |
                              stdout -----------+---------- stderr
```

A shell command normally has a verb, arguments, options, quoting, and a
current working directory. In PowerShell, many commands are cmdlets such as
`Get-Location`; aliases such as `pwd` and `ls` are conveniences, not proof
that PowerShell has the same semantics as POSIX `pwd` and `ls`.

Useful Windows/PowerShell basics:

```powershell
Get-Location
Get-Command Get-Process
Get-Help Get-ChildItem -Examples
Set-Location 'E:\Gpt Obsidian\Arc'
Get-ChildItem
Get-ChildItem -Force
```

The corresponding POSIX ideas are:

```sh
pwd
command -v ps
man ps
cd '/work/arc'
ls
ls -la
```

The commands are analogous, but syntax, output types, quoting, aliases, and
error behavior differ. A command's exit status is also distinct from whether
it printed a friendly message; scripts should check the documented status or
exception behavior.

## 2. Filesystem paths

A filesystem path names a location. The **current working directory** (CWD)
is the directory used to interpret a relative path. An **absolute path**
identifies a location from a filesystem root or volume naming point. A
**relative path** is resolved from the CWD and may contain `.` for the current
directory and `..` for its parent.

On this Windows host, examples include:

```text
E:\Gpt Obsidian\Arc\Arc.md       absolute drive-letter path
.\Arc.md                          relative path from the CWD
..\Project Memory Workflow.md    relative path through the parent
\\server\share\team\Arc.md       UNC network path
```

PowerShell examples:

```powershell
Get-Location
Resolve-Path '.\Arc.md'
Resolve-Path '..\Project Memory Workflow.md'
Join-Path (Get-Location) 'docs\learning'
Test-Path '.\docs\learning\task-007-linking-and-executable-foundations.md'
Get-ChildItem '.\docs\learning' -Filter '*.md'
```

The POSIX equivalents use `/` separators and a root such as `/`:

```sh
pwd
realpath ./Arc.md
realpath ../Project\ Memory\ Workflow.md
printf '%s\n' "$PWD/docs/learning"
test -f ./docs/learning/task-007-linking-and-executable-foundations.md
find ./docs/learning -maxdepth 1 -name '*.md' -type f
```

Path resolution is not the same as file access. `Resolve-Path` or `realpath`
can canonicalize a path, while `Test-Path` or `test -f` asks whether a
matching object exists. Opening the object still requires an access check.
Paths can also be syntactically valid while naming a missing file, a directory
when a file was expected, a reparse point/symlink, or an inaccessible object.

### Path relationships and comparisons

| Concept | Windows/PowerShell | POSIX equivalent | Important distinction |
|---|---|---|---|
| Current working directory | `Get-Location`, `$PWD` | `pwd`, `$PWD` | Belongs to each process; it is not automatically the script's directory. |
| Parent | `..` | `..` | Parent traversal is lexical until the filesystem resolves it. |
| Absolute path | `E:\Gpt Obsidian\Arc\Arc.md` | `/work/arc/Arc.md` | Starts at a volume/root context rather than the CWD. |
| Relative path | `.\Arc.md` | `./Arc.md` | Meaning changes when the CWD changes. |
| Path join | `Join-Path $base 'docs'` | `"$base/docs"` or `path_join` in a language API | Prefer an API over manual separator guessing. |
| Existence/type check | `Test-Path -PathType Leaf` | `test -f` | Existence is not permission to read or execute. |

Windows path spelling is commonly case-insensitive on the default NTFS
configuration, but case preservation and case-sensitive directories can exist.
POSIX paths are conventionally case-sensitive. Code and documentation should
not rely on Windows case folding when portability matters.

## 3. Permissions and access decisions

Permissions answer whether an actor may perform an operation on a resource.
Typical operations are read, write, append, rename/delete, list a directory,
and execute or create a process. The final result is an access-control
decision made by the operating system, not merely a property printed by the
shell.

On Windows, the primary model is an access control list (ACL) containing
allow/deny entries for users and groups, with inheritance from parent
directories. PowerShell can inspect the ACL:

```powershell
Get-Acl '.\Arc.md' | Select-Object Path,Owner,AccessToString
icacls '.\Arc.md'
```

The output from the reproducible probe in this record showed a populated ACL
and the owner `BUILTIN\Administrators` for `E:\Gpt Obsidian\Arc\Arc.md` on
the current host. The exact access entries can vary with machine policy and
should be read from the command output rather than hard-coded into a lesson.

POSIX commonly exposes owner/group/other mode bits and extended ACLs:

```sh
ls -l ./Arc.md
stat ./Arc.md
getfacl ./Arc.md                 # when installed
chmod u+rw,go+r ./Arc.md
```

Those POSIX commands are useful equivalents, not evidence that Linux tools
were available or verified here. `chmod` changes mode bits; Windows ACL
management uses different concepts and tools. `execute` also differs by
platform: on POSIX it is a mode bit, while on Windows starting a program is
governed by executable format, ACLs, policy, and the process-creation API.

Directory permissions deserve special attention. Reading a directory's
listing and traversing it are separate ideas on many systems. A file can be
readable while its parent directory cannot be traversed, or a directory can
be listable while a particular child file is unreadable. A successful
`Test-Path` is not a guarantee that a later open, rename, or execute will
succeed: permissions can change, the object can disappear, or the operation
can require a different right.

### Permissions, paths, and processes together

```text
path text
   |
   v
filesystem name lookup ----> object (file / directory / executable)
                                  |
process identity + token --------+
                                  |
                                  v
                       OS access-control decision
                                  |
                    allow operation  /  deny operation
```

The shell supplies a command line, but the operating system evaluates the
request in the context of a running process identity and its privileges.
Administrative elevation changes the access context; it does not make every
path valid or eliminate the need to quote paths correctly.

## 4. Processes

A program is a file or other executable description. A **process** is a
running instance with a process ID (PID), virtual address space, registers,
handles/file descriptors, environment, current working directory, arguments,
standard streams, and an exit status. Multiple processes can run the same
program with different arguments and environments.

The relationship is:

```text
executable file + arguments + environment + CWD
                         |
                         v
                 process creation
                         |
       PID + memory + handles + standard streams
                         |
                 running / waiting / exited
                         |
                    exit status
```

PowerShell examples on Windows:

```powershell
$PID
Get-Process -Id $PID | Select-Object Id,ProcessName,Path,Responding
Get-Process pwsh | Select-Object -First 3 Id,ProcessName,CPU
Start-Process -FilePath 'cmd.exe' -ArgumentList '/c','exit 7' -Wait -PassThru
# Stop only a process that you intentionally identified:
# Stop-Process -Id $pidToStop
```

`Start-Process -Wait -PassThru` is useful for observing a child process and
its completion object; a process's exit code is an outcome, not the same thing
as the text it writes. `Stop-Process` is a state-changing operation and must
be scoped to a deliberately identified PID or process object.

POSIX equivalents are:

```sh
echo "$BASHPID"
ps -p "$BASHPID" -o pid,ppid,comm,args
sleep 30 & child=$!
wait "$child"
kill "$child"
```

POSIX `kill` requests a signal; Windows termination and console control events
have different details. Neither command should be used against an unverified
PID. A process can be blocked on input, sleeping, running, stopped, or already
exited. Its parent may reap or observe its exit status; a shell may also
transform or report the status of a pipeline rather than a single command.

## 5. Shell pipelines

### Pipeline diagram

A shell pipeline connects the output of one command to the input of another.
The first command is the **producer** and the next is the **consumer**. The
pipe is a live stream with buffering and backpressure; it is not a permanent
file or database.

PowerShell pipelines pass .NET objects between cmdlets. Formatting usually
happens near the display boundary. This lets a consumer filter properties
without reparsing the screen representation:

```powershell
Get-ChildItem -Recurse | Where-Object { $_.Extension -eq '.md' }

Get-ChildItem '.\docs\learning' -File |
    Where-Object { $_.Extension -eq '.md' } |
    Sort-Object Length -Descending |
    Select-Object -First 3 Name,Length

Get-Process |
    Where-Object { $_.ProcessName -like 'pwsh*' } |
    Select-Object -First 3 Id,ProcessName

Get-Content '.\Arc.md' |
    Select-String -Pattern 'Learn basic terminal use'
```

The equivalent POSIX pipelines normally pass bytes or newline-delimited text:

```sh
find ./docs/learning -maxdepth 1 -type f -name '*.md' -print |
    sort |
    head -n 3

ps -ef | grep '[p]wsh'
cat ./Arc.md | grep -F 'Learn basic terminal use'
```

The final `grep` example is intentionally a text-processing comparison. A
PowerShell `Where-Object` predicate receives an object with properties; POSIX
`grep` receives text. In either shell, a pipeline can hide the origin of an
error if each stage's status is not checked. A useful pipeline should keep
data structured where possible, choose a bounded input, and make the final
selection or formatting explicit.

### Pipeline and stream relationship

```text
producer process/cmdlet
        |
        | stdout: object stream in PowerShell
        |         byte/text stream in POSIX shells
        v
      pipe buffer  ---> consumer stdin
                            |
                            +--> stdout onward
                            +--> stderr (separate unless redirected)
```

Standard error is normally a separate stream. Redirecting it into standard
output changes what a downstream consumer sees. A pipeline does not imply that
all diagnostic output participates in the data stream.

## 6. Windows/PowerShell versus POSIX

| Topic | Windows/PowerShell observation | POSIX comparison | Boundary for this task |
|---|---|---|---|
| Shell values | Cmdlets commonly emit objects. | Utilities commonly emit bytes/text. | Both support composition, but consumers are not interchangeable. |
| Path separators | `\`, drive letters, UNC paths. | `/`, one-root convention, mount points. | Use platform path APIs in programs. |
| Permissions | ACLs, inheritance, identities, policy. | Mode bits plus ACLs, owner/group/other. | Do not translate `chmod` output into a Windows ACL claim. |
| Process inspection | `Get-Process`, `Stop-Process`, `$PID`. | `ps`, `kill`, `$BASHPID`, `/proc` where available. | Process lifecycle concepts transfer; APIs and signals differ. |
| Environment | `$env:NAME`. | `$NAME`, `env`, `export`. | Environment belongs to the process and is inherited at creation. |
| Exit status | `$LASTEXITCODE` for native programs; cmdlet failures can be exceptions. | `$?` and `$PIPESTATUS`/shell-specific rules. | Check the command's documented status semantics. |
| Pipeline data | Object properties can be filtered directly. | Text must be parsed or delimited. | A pipe is a stream, not durable storage. |

The current host is Windows. No Linux installation, POSIX shell, Linux
permission database, `/proc` filesystem, or POSIX process command was available
for this verification. The POSIX snippets above are accurate conceptual
equivalents and future portability guidance, not claimed host evidence.

## 7. Common mistakes and misconceptions

One deliberately false claim to reject is: **sudo is a Windows command**.
Windows uses different elevation and token mechanisms; this is a POSIX
convenience, not a portable permission command.

- **A relative path always starts at the script's directory.** It starts at
  the process's current working directory unless the program explicitly
  changes or anchors it elsewhere.
- **Read permission means a file can be executed.** Reading bytes and starting
  a program are different operations with different checks.
- **A process is the same thing as a program file.** A program is a description;
  a process is a live execution context.
- **A pipe stores output permanently.** A pipe transports a stream while the
  connected endpoints are active; redirect to a file when durable storage is
  required.
- **`sudo` is a Windows command.** `sudo` is a common POSIX elevation tool;
  Windows uses different elevation and token mechanisms. It is not a
  portable permission command.
- **The terminal is the shell.** A terminal hosts interaction; the shell
  parses and launches commands inside that host.
- **`ls` and `Get-ChildItem` have identical behavior because PowerShell has an
  `ls` alias.** The alias may produce PowerShell objects and accepts
  PowerShell parameters; a POSIX `ls` produces formatted text with different
  options.
- **A visible error line proves the pipeline failed.** Diagnostics may be on
  standard error while a producer still exits successfully, or a consumer may
  fail after earlier output was produced. Check statuses and exception rules.

## 8. Knowledge-check questions and answers

1. **What determines the meaning of `./Arc.md`?**

   **Answer:** The current working directory. It is a relative path, not an
   automatic reference to the directory containing the script.

2. **What does a permission check ultimately decide?**

   **Answer:** An access-control decision: whether the process identity and
   context may perform a requested operation on the resource.

3. **What is the difference between an executable and a process?**

   **Answer:** A running process is the operating system's live execution
   context for an executable artifact, with a PID, memory, handles, streams,
   environment, and lifecycle state.

4. **What does the pipe connect?**

   **Answer:** The pipe connects a producer's standard output to a consumer's
   standard input as a live stream; it does not create permanent storage.

5. **What does PowerShell pass through a pipeline compared with a typical
   POSIX pipeline?**

   **Answer:** PowerShell passes objects between cmdlets, while typical POSIX
   pipelines pass bytes or text. Both models still require explicit handling
   of standard error and command status.

6. **Why can the same relative path work in one shell invocation and fail in
   another?**

   **Answer:** The invocations may have different current working directories,
   environment, identities, mounts, or permissions.

## 9. Actual reproducible command/test evidence

The following probes were run from `E:\Gpt Obsidian\Arc` on the current
Windows host. They are intentionally bounded and read-only.

```powershell
Get-Location | Select-Object -ExpandProperty Path
# E:\Gpt Obsidian\Arc

Resolve-Path '.'
Resolve-Path '.\Arc.md'
Resolve-Path '..'
# E:\Gpt Obsidian\Arc
# E:\Gpt Obsidian\Arc\Arc.md
# E:\Gpt Obsidian

Get-Process -Id $PID | Select-Object Id,ProcessName,Path,Responding
# observed the current pwsh process with a PID, executable path, and Responding=True

Get-Acl '.\Arc.md' | Select-Object Path,Owner,AccessToString
# observed a populated Windows ACL for Arc.md and owner BUILTIN\Administrators

Get-ChildItem '.\docs\learning' -File |
    Where-Object { $_.Name -like 'task-00*.md' } |
    Sort-Object Name |
    Select-Object -Last 3 Name,Length
# observed the existing Task 5, Task 6, and Task 7 learning records
```

The public artifact test was first run before this record existed:

```text
python -m unittest tests.test_learning_task_8 -v
Ran 4 tests ...
FAILED (errors=4)
FileNotFoundError: ... docs\learning\task-008-terminal-filesystem-process-foundations.md
```

After this record was added, the reproducible focused verification command is:

```powershell
python -m unittest tests.test_learning_task_8 -v
python -m unittest tests.test_roadmap_audit -v
```

The audit generator and full-suite commands for the completed milestone are:

```powershell
python scripts/generate_task_audit.py
python -m unittest discover -s tests -v
git diff --check
git status --short
```

The generator must emit exactly 770 records. The full suite and focused tests
must pass, `git diff --check` must be clean, and the final status check must be
clean after the commit. These commands verify documentation/audit evidence;
they do not verify a Linux shell, Linux permissions, a native Arc executable,
or self-hosting.

## 10. Evidence coverage matrix

| Required topic or acceptance point | Record coverage | Reproducible evidence | Limitation / honest boundary |
|---|---|---|---|
| Basic terminal use | Shell versus terminal, command parsing, CWD, PowerShell examples, POSIX equivalents | `Get-Location`, `Get-Command`, bounded test commands | Windows terminal/shell only was executed. |
| Filesystem paths | Absolute/relative/parent/UNC paths, joining, existence/type checks, Windows/POSIX comparison | `Resolve-Path`, `Test-Path`, `Get-ChildItem` | No POSIX path resolver was run. |
| Permissions | Windows ACLs, identity/context, directory traversal, POSIX mode-bit comparison | `Get-Acl`, `icacls` command examples; observed populated ACL | No claim of Linux `chmod`, `getfacl`, or POSIX permission verification. |
| Processes | Program/process distinction, PID, environment, CWD, streams, lifecycle, safe termination | `Get-Process -Id $PID`; bounded `Start-Process` example | No Linux `/proc`, signal, or POSIX process inspection was run. |
| Shell pipelines | Producer/consumer, pipe buffer, object versus text streams, stderr and status | Bounded PowerShell object pipeline and `Select-String` example | POSIX pipeline snippets are comparison guidance only. |
| Relationships/comparisons | Path-to-object-to-access decision and producer-to-consumer diagrams; Windows/POSIX table | Focused public-artifact test checks these sections | Platform differences remain explicit. |
| Common mistakes | Relative paths, read versus execute, process versus program, pipe durability, `sudo` boundary | Focused public-artifact test checks misconception text | Educational coverage, not a security audit. |
| Answered knowledge checks | Six questions with explicit answers | Focused public-artifact test checks answer phrases | Knowledge checks do not replace hands-on platform testing. |
| Actual command/test evidence | Windows command transcript, intentional red result, focused/audit/full/diff commands | Test and audit commands are rerunnable from the repository root | Exact PIDs, ACL entries, and output formatting can vary. |

## Verification conclusion

Task 8 is `verified` because its exact definition has a dedicated record,
all five required topics are explained with relationships and comparisons,
Windows/PowerShell examples and honest POSIX equivalents are provided,
diagrams, common mistakes, answered checks, and an evidence matrix are
present, and the public artifact plus roadmap audit tests pass. The next
global task is Task 9, which remains `not_started`; no Task 9 or later work is
started by this milestone. Active Part XL still begins at Task 777, Task 812
remains `completed_out_of_sequence`, Python remains a temporary Stage 0
implementation boundary, the evaluator remains separate, and self-hosting is
still a future requirement rather than a completed claim.
