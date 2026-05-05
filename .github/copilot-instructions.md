# OIDLLO Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-02-17

## Active Technologies

- **Source language**: Omnis 7 (legacy). Language reference: `docs/` (Developer's Guide + Reference). **This project targets Omnis 7 exclusively — do NOT reference Omnis Studio 10+ anywhere.** The import/export programs are Omnis 7 programs that run inside Omnis 7.
- **C# tooling/runtime/CLI**: .NET 10 LTS — follow modern .NET 10 idioms (primary constructors, collection expressions, `IHostBuilder`, `ILogger<T>`, pattern matching, etc.)
- **Testing**: MSTest (`Microsoft.Testing.Platform` + `MSTest.TestFramework`); data-driven tests use `[DataTestMethod]`/`[DataRow]`. No xUnit.
- **Dependencies**: Antlr4.Runtime.Standard 4.13.1; Microsoft.CodeAnalysis.CSharp (Roslyn SyntaxFactory); JsonSchema.Net; Spectre.Console.Cli; System.Data (SQL abstraction) (001-omnis-modernization)

## Project Structure

```text
docs/          ← Omnis 7 language reference (Developer's Guide + Reference)
src/           ← C# projects (Core.Models, Core.Grammar, Core.Parser, Core.CodeGen, Targets.WinForms, Targets.PlainText, Runtime.Core, Runtime.WinForms, CLI)
tests/         ← MSTest projects (one per src project)
omnis/         ← Omnis 7 import/export programs
demo/          ← Demo .omnisproj + generated output
```

## Commands

```powershell
# Build all C# projects
cd src ; dotnet build OIDLLOTooling.slnx

# Run all tests (MSTest)
cd src ; dotnet test OIDLLOTooling.slnx

# Validate a .omnisproj file against the JSON schema
oidllo validate <path>.omnisproj

# Convert a .omnisproj to a plain-text manual (.omnisman.txt)
oidllo convert --input <path>.omnisproj [--output <outdir>]

# Translate an Omnis library to WinForms
oidllo translate --input <path>.omnisproj --target winforms --output <outdir>
```

## Code Style

- C# on .NET 10: use modern idioms — primary constructors, `required` properties, `file`-scoped namespaces, collection expressions, `ILogger<T>` for logging, `IOptions<T>` for configuration.
- MSTest: `[TestClass]`, `[TestMethod]`, `[DataTestMethod]`, `[DataRow]`, `[TestInitialize]`/`[TestCleanup]`. No NUnit or xUnit attributes.
- JSON: 2-space indent, LF, alphabetical keys, absent over null.
- ANTLR4: Visitor pattern (`-visitor -no-listener`); `DefaultErrorStrategy`; feed method body via `CharStreams.fromString()`.

## Omnis 7 Hard Limits

> These are engine constraints, not style preferences. Violating them causes silent truncation or runtime errors.

- **Maximum 120 commands per procedure.** This is an absolute Omnis 7 engine limit (documented in `docs/dev/Developer's Guide/Building Menus/_Introduction.md`). Every procedure body in every `.omnisproj` file and every Omnis 7 file **must stay at or below 120 lines**. If a procedure grows beyond this, split it into numbered sub-procedures and call them from the parent.
- **Maximum 501 procedures per menu object** (procedures 0–500).
- **Maximum 20 menu items** per menu (procedures 1–20; procedures 21+ are sub-procedures, not visible menu items).
- **Variable declaration syntax**: `Local variable name (Type)`, `Parameter name (Type)`, `Library variable name (Type)` — parentheses around type, never a comma.
- **No Omnis Studio 10+ APIs.** This project targets Omnis 7 exclusively.
- **`New format` always creates in the running (source) library, not the design library.** Even after `Set design library`, `New format {Menu/X}` creates the format in whichever library owns the executing procedure. To create formats in another library, use the notation method instead:
  ```omnis
  Calculate gNewObj as $libs.[gCurrentLib].$formats.$add(kMenu,'MyMenu')
  ```
  Valid type constants: `kMenu`, `kWindow`, `kFile`, `kReport`, `kSearch`.
- **Unqualified `$menus.[x]`, `$windows.[x]`, `$files.[x]`, `$searchs.[x]`, `$reports.[x]` resolve to the design library**, not the running library. When targeting another library, always qualify: `$libs.[gCurrentLib].$menus.[x]` etc.
- **`Save format {name}` acts on the design library's copy of the named format.** Ensure `Set design library {[gCurrentLib]}` is called before any `Save format` — but prefer qualifying all format object references via `$libs.[gCurrentLib]` so there is no hidden dependency on the design library setting.

## Recent Changes

- 004-format-creation: Replaced all `New format {X/[name]}` with `$libs.[gCurrentLib].$formats.$add(kX,name)` in the import program; qualified all `$windows.[x]`/`$menus.[x]`/`$files.[x]`/`$searchs.[x]`/`$reports.[x]` with `$libs.[gCurrentLib].`; documented `New format` source-library constraint in copilot-instructions and docs/index.md
- 003-procedure-limit: Added "Omnis 7 Hard Limits" section; split `P_BuildWindow` (206 lines) into `P_BuildWindow`/`P_BuildWin_Vars`/`P_BuildWin_Flds`/`P_BuildWin_Prcs` (STARTUP/60–63); added `gCurrentWin` library variable

- 001-omnis-modernization: Target clarified as Omnis 7 (legacy); docs/ is the language reference; testing switched to MSTest on .NET 10; added ANTLR4, Roslyn, JsonSchema.Net, Spectre.Console.Cli, System.Data
- 002-plaintext-target: Added `oidllo convert` command; `Targets.PlainText` project with `PlainTextEmitter`; `Core.Parser/OmnisProjReader` deserialises `.omnisproj` → `OmnisLibrary` IR; output format is `<Name>.omnisman.txt`

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
