# OIDLLO Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-02-17

## Active Technologies

- **Source language**: Omnis 7 (legacy). Language reference: `docs/` (Developer's Guide + Reference). Omnis Studio 10+ is the host environment for loading and running Omnis 7 libraries via the import/export programs.
- **C# tooling/runtime/CLI**: .NET 10 LTS — follow modern .NET 10 idioms (primary constructors, collection expressions, `IHostBuilder`, `ILogger<T>`, pattern matching, etc.)
- **Testing**: MSTest (`Microsoft.Testing.Platform` + `MSTest.TestFramework`); data-driven tests use `[DataTestMethod]`/`[DataRow]`. No xUnit.
- **Dependencies**: Antlr4.Runtime.Standard 4.13.1; Microsoft.CodeAnalysis.CSharp (Roslyn SyntaxFactory); JsonSchema.Net; Spectre.Console.Cli; System.Data (SQL abstraction) (001-omnis-modernization)

## Project Structure

```text
docs/          ← Omnis 7 language reference (Developer's Guide + Reference)
src/           ← C# projects (Core.Models, Core.Grammar, Core.Parser, Core.CodeGen, Targets.WinForms, Runtime.Core, Runtime.WinForms, CLI)
tests/         ← MSTest projects (one per src project)
omnis/         ← Omnis Studio import/export programs
demo/          ← Demo .omnisproj + generated output
```

## Commands

```powershell
# Build all C# projects
cd src ; dotnet build OIDLLOTooling.sln

# Run all tests (MSTest)
cd src ; dotnet test OIDLLOTooling.sln

# Translate an Omnis library to WinForms
oidllo translate --input <path>.omnisproj --target winforms --output <outdir>
```

## Code Style

- C# on .NET 10: use modern idioms — primary constructors, `required` properties, `file`-scoped namespaces, collection expressions, `ILogger<T>` for logging, `IOptions<T>` for configuration.
- MSTest: `[TestClass]`, `[TestMethod]`, `[DataTestMethod]`, `[DataRow]`, `[TestInitialize]`/`[TestCleanup]`. No NUnit or xUnit attributes.
- JSON: 2-space indent, LF, alphabetical keys, absent over null.
- ANTLR4: Visitor pattern (`-visitor -no-listener`); `DefaultErrorStrategy`; feed method body via `CharStreams.fromString()`.

## Recent Changes

- 001-omnis-modernization: Target clarified as Omnis 7 (legacy); docs/ is the language reference; testing switched to MSTest on .NET 10; added ANTLR4, Roslyn, JsonSchema.Net, Spectre.Console.Cli, System.Data

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
