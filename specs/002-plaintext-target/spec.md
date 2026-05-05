# Feature 002 — Plain Text Manual Target

## Summary

Add a `convert` CLI command that reads a `.omnisproj` file and produces a plain-text
"manual instructions" document. The output is designed for humans: sections are clearly
labelled, procedure bodies are raw multi-line text (not JSON arrays), and every field,
variable, and format object gets a readable table entry — making the file easy to read,
print, and copy-paste from when recreating a library manually in Omnis 7.

## Motivation

The `.omnisproj` JSON format is the canonical machine-readable representation. The plain
text format fills a different niche:
- Onboarding: a developer can read _what_ a library contains without understanding the
  schema.
- Manual recreation: if the import program is unavailable, a developer can follow the
  document like a recipe, copying procedure bodies verbatim into Omnis 7.
- Review / diff: plain text is easier to read in a code review or diff than a JSON array
  of strings.

## CLI Usage

```powershell
oidllo convert --input path/to/library.omnisproj [--output path/to/outdir]
```

- `--input` (required): path to a valid `.omnisproj` file.
- `--output` (optional): output directory. Defaults to the directory containing the input
  file.
- Output file: `<LibraryName>.omnisman.txt` in the output directory.

## Output Format Design

The file extension is `.omnisman.txt` ("omnis manual"). It is UTF-8, LF line endings.

```
OIDLLO Plain Text Manual
Library: <name>
Schema:  <version>
Date:    <YYYY-MM-DD>

================================================================================

LIBRARY VARIABLES
─────────────────
  <name padded to 24>  <omnisType>
  ...

FILE FORMAT: <name>  [memory-only | table: <sqlTableName>]
──────────────────────────────────────────────────────────────
  <fieldName padded to 24>  <omnisType>
  ...

SEARCH FORMAT: <name>
─────────────────────
  <field padded to 20>  <mode padded to 12>  <value>
  ...

REPORT FORMAT: <name>  [stub — not translated]
──────────────────────────────────────────────
  (procedure bodies preserved for round-trip; shown below)

MENU: <name>
────────────
  Format variables:
    <name padded to 24>  <omnisType>

  Procedure <n>  ──  <label>
  ────────────────────────────────────────────────────────────────
  <body line 1>
  <body line 2>
  ...

WINDOW: <name>
──────────────
  Title:    <title>
  Position: x=<x>, y=<y>
  Size:     <w> × <h>
  Modal:    Yes|No

  Background objects:
    <type padded to 12>  <text|"">  x=<x>  y=<y>  w=<w>  h=<h>

  Format variables:
    <name padded to 24>  <omnisType>

  Fields:
    #<n pad 3>  <name pad 20>  <type pad 14>  x=<x>  y=<y>  w=<w>  h=<h>

  Procedure <n>  ──  <label>
  ────────────────────────────────────────────────────────────────
  <body line 1>
  ...
```

### Key readability rules

- Procedure bodies are indented by two spaces. Each procedure is preceded by a dashed
  separator line so the body can be selected and copied independently.
- Empty procedures show `(empty)` in place of a body.
- Menu procedures 1–20 that have an empty label show `(divider)` in the label position.
- All sections are separated by a blank line.
- The file starts and ends with a `════` rule.

## Tasks

| ID   | Description |
|------|-------------|
| T200 | Create `specs/002-plaintext-target/spec.md` (this file) |
| T201 | Implement `Core.Parser/OmnisProjReader.cs` — deserialize `.omnisproj` JSON → `OmnisLibrary` IR using `System.Text.Json` with internal DTOs |
| T202 | Create `src/Targets.PlainText/` project (`net10.0`, references `Core.Models`, `Core.CodeGen`) |
| T203 | Implement `src/Targets.PlainText/PlainTextEmitter.cs` — `static string Render(OmnisLibrary)` that produces the format described above |
| T204 | Add `Targets.PlainText` to `OIDLLOTooling.slnx` solution and as a project reference in `CLI.csproj` |
| T205 | Implement `CLI/Commands/ConvertCommand.cs` — `oidllo convert --input <file> [--output <dir>]` |
| T206 | Register `convert` command in `CLI/Program.cs` |
| T207 | Build and verify round-trip: `oidllo convert --input omnis/import/import-program.omnisproj` produces a valid `.omnisman.txt` |
