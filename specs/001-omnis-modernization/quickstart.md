# Quickstart: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17

> **Target language**: Omnis 7 (legacy). The authoritative language reference is in `docs/` — consult the Developer's Guide and Reference for command syntax, built-in functions, constants, and attributes.

---

## Prerequisites

- Omnis Studio 10+ (host environment for loading and running Omnis 7 libraries)
- .NET 10 SDK (`dotnet --version` should show `10.x`)
- Git

---

## Repository Structure

```
omnis/
├── import/          ← Omnis import program source (.omnisproj → Omnis library)
└── export/          ← Omnis export program source (Omnis library → .omnisproj)

src/
├── Core.Models/     ← Semantic IR types (no external deps)
├── Core.Grammar/    ← ANTLR4 grammar + generated parser
├── Core.Parser/     ← Parse tree → IR converter
├── Core.CodeGen/    ← ITargetEmitter interface + traversal engine
├── Targets.WinForms/← WinForms code emitter (Roslyn SyntaxFactory)
├── Runtime.Core/    ← GlobalVariableStore, IQueryRunner, RowList
├── Runtime.WinForms/← OmnisFormBase, WinFormsWindowManager, etc.
└── CLI/             ← dotnet tool entry point

tests/               ← xUnit test projects (one per src project)
demo/
├── OmnisDemo/       ← Hand-authored demo .omnisproj
└── OmnisDemo.Generated/ ← Generated WinForms output
```

---

## Step 1: Bootstrap the Export Program into Omnis

The export program ships as a hand-authored `.omnisproj` file. Before you can export any Omnis library, you must first import the export program using the Omnis import program.

1. Open Omnis Studio.
2. Run the import utility Omnis program (located at `omnis/import/`).
3. When prompted, select `omnis/export/export-program.omnisproj`.
4. The resulting Omnis library (`OIDLLOExport`) will appear in the Omnis Library Manager.

---

## Step 2: Export an Omnis Library to `.omnisproj`

1. In Omnis Studio, open the library you want to export.
2. Run the `OIDLLOExport` library (imported in Step 1).
3. Select the source library and choose an output path.
4. The tool produces `<LibraryName>.omnisproj` at the specified path.

**Tip**: To export the demo library, open `demo/OmnisDemo/` in Omnis and export it to `demo/OmnisDemo/demo.omnisproj`.

---

## Step 3: Build the C# Tooling

```powershell
cd src
dotnet build OIDLLOTooling.sln
```

All projects build in dependency order. The CLI tool is built to `src/CLI/bin/`.

To install the CLI globally as a dotnet tool (optional):

```powershell
dotnet tool install --global --add-source ./src/CLI/nupkg OIDLLO.CLI
```

---

## Step 4: Validate a `.omnisproj` File

```powershell
oidllo validate path/to/library.omnisproj
```

Validates against `contracts/omnisproj-schema-v1.0.json`. Reports schema errors and unknown control types.

---

## Step 5: Generate a WinForms Solution

```powershell
oidllo translate \
  --input  path/to/library.omnisproj \
  --target winforms \
  --output path/to/output/directory
```

The tool:
1. Loads and validates the `.omnisproj`.
2. Parses all method bodies with the ANTLR4 grammar.
3. Builds the semantic IR.
4. Runs the WinForms emitter via the core generation framework.
5. Writes the generated C# solution to `--output`.
6. Prints a translation report (warnings for untranslatable constructs).

---

## Step 6: Build and Run the Generated WinForms Application

```powershell
cd path/to/output/directory
dotnet build
dotnet run --project <GeneratedAppName>.csproj
```

The generated project references `Runtime.WinForms` — no other Omnis knowledge is required.

**Configure the database provider** before running (edit `appsettings.json` or the generated startup file):

```json
{
  "Database": {
    "ConnectionString": "your-connection-string-here",
    "Provider": "System.Data.SqlClient"
  }
}
```

---

## Step 7: Run the Full Demo

```powershell
# Export the demo (from Omnis Studio, per Step 2)
# Then:
oidllo translate --input demo/OmnisDemo/demo.omnisproj --target winforms --output demo/OmnisDemo.Generated
cd demo/OmnisDemo.Generated
dotnet build
dotnet run --project OmnisDemo.csproj
```

---

## Running the Test Suite

```powershell
cd src
dotnet test OIDLLOTooling.sln
```

All test projects use **MSTest** (`Microsoft.Testing.Platform` + `MSTest.TestFramework`).

Key test projects:
- `Core.Grammar.Tests` — grammar correctness, one class per Omnis construct group (`[DataTestMethod]`/`[DataRow]`)
- `Core.Parser.Tests` — IR construction from parse trees
- `Core.CodeGen.Tests` — traversal engine, translation report
- `Targets.WinForms.Tests` — emitter output approval tests (snapshot files in `tests/Targets.WinForms.Tests/snapshots/`)

---

## Adding a New Target Platform

1. Create a new project `Targets.<Platform>/` implementing `ITargetEmitter` from `Core.CodeGen`.
2. Create `Runtime.<Platform>/` implementing `IWindowManager`, `IQueryRunner`, and registering with the core.
3. Register the emitter in `CLI/Commands/TranslateCommand.cs` under a new `--target` option name.
4. Zero changes to `Core.Models`, `Core.Grammar`, `Core.Parser`, `Core.CodeGen`, or `Runtime.Core`.

See `Targets.WinForms/WinFormsEmitter.cs` as the reference implementation.

---

## Key Files Reference

| File | Purpose |
|---|---|
| `contracts/omnisproj-schema-v1.0.json` | JSON Schema for `.omnisproj` format |
| `src/Core.CodeGen/ITargetEmitter.cs` | Extensibility interface all emitters implement |
| `src/Runtime.Core/IQueryRunner.cs` | Abstract SQL interface |
| `src/Runtime.Core/GlobalVariableStore.cs` | App-lifetime global variable singleton |
| `src/Runtime.Core/RowList.cs` | Eagerly-materialized SQL result type |
| `src/Core.Grammar/Omnis7.g4` | ANTLR4 grammar for Omnis 7 method bodies |
| `demo/OmnisDemo/demo.omnisproj` | Reference demo library (hand-authored) |
