# Implementation Plan: Omnis 7 Modernization Platform

**Branch**: `001-omnis-modernization` | **Date**: 2026-02-17 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-omnis-modernization/spec.md`

## Summary

Build a system that converts legacy Omnis 7 libraries into modern target-platform applications, starting with WinForms. The pipeline is: (1) Omnis-side import/export programs that serialize libraries to/from a versioned `.omnisproj` JSON format; (2) an ANTLR4 grammar that parses Omnis 7 method bodies from the JSON; (3) a C# object-model library with a visitor traversal API; (4) a platform-neutral code generation framework with a `ITargetEmitter` adapter interface; (5) a WinForms emitter and runtime backed by a Windows Desktop Core library; (6) a CLI tool; and (7) a real-world demo application that exercises the full pipeline.

## Technical Context

**Language/Version**: Omnis 7 (legacy source language — language reference: `docs/`); Omnis Studio 10+ (import/export host); C# on .NET 10 LTS (all tooling, runtime, CLI)
**Primary Dependencies**: Antlr4.Runtime.Standard 4.13.1; Microsoft.CodeAnalysis.CSharp (Roslyn SyntaxFactory); JsonSchema.Net; Spectre.Console.Cli; System.Data (SQL abstraction)
**Storage**: `.omnisproj` JSON files on disk (versioned schema v1.0); no database storage in the tooling itself
**Testing**: MSTest (all C# projects, `Microsoft.Testing.Platform` + `MSTest.TestFramework`); approval/snapshot testing for emitter output; Omnis Studio for import/export manual verification
**Target Platform**: .NET 10 WinForms (generated application); .NET 10 CLI (tooling); Omnis Studio 10+ (import/export host for Omnis 7 libraries)
**Project Type**: Multi-project C# solution + separate Omnis programs
**Performance Goals**: Full pipeline (parse + codegen) for a ≤1000-object library completes in under 60 seconds (SC-001 supports 30-minute human workflow)
**Constraints**: Generated solution must compile on a clean machine with only the runtime library reference; no WinForms imports in Windows Desktop Core library; JSON output must be deterministic (alphabetical key ordering, LF line endings)
**Scale/Scope**: Demo application — ~5–10 windows, ~30–50 methods, ~3 SQL operations; production Omnis libraries may have hundreds of windows

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Schema-First**: `.omnisproj` JSON Schema Draft-07 defined before import/export implementation; `$defs/FieldType` enum is single source of truth for Omnis 7 field types
- [x] **Round-Trip Fidelity**: Export → Import cycle is FR-005 and SC-004; method bodies stored as raw line arrays (no interpretation); `additionalProperties: false` on leaf types catches drift  
- [x] **Source Control Friendly**: Deterministic JSON (alphabetical keys, ordered arrays, 2-space indent, LF); integer coordinates (no float drift); absent preferred over null
- [x] **Omnis Language Preservation**: Grammar consumes raw Omnis source lines unchanged; IR layer preserves Omnis construct names; `UnknownConstruct` nodes prevent silent loss
- [x] **Modular Architecture**: `Core.Models` has zero external dependencies; `Core.CodeGen` defines `ITargetEmitter` with no target-specific knowledge; `Runtime.Core` has no WinForms references; each project independently testable

**Gate result: PASS** — all five principles satisfied by design decisions documented in research.md.

## Project Structure

### Documentation (this feature)

```text
specs/001-omnis-modernization/
├── plan.md              ← this file
├── research.md          ← Phase 0 output
├── data-model.md        ← Phase 1 output
├── quickstart.md        ← Phase 1 output
├── contracts/
│   └── omnisproj-schema-v1.0.json   ← Phase 1 output
└── tasks.md             ← Phase 2 output (/speckit.tasks)
```

### Source Code (repository root)

```text
omnis/
├── import/              # Omnis Studio import program (.omnisproj → Omnis library)
└── export/              # Omnis Studio export program (Omnis library → .omnisproj)

src/
├── Core.Models/         # Omnis semantic IR types — OmnisWindow, OmnisMethod, etc. (no external deps)
├── Core.Grammar/        # ANTLR4 Omnis7.g4 grammar + generated lexer/parser assembly
├── Core.Parser/         # Walks ANTLR4 parse tree → Core.Models IR; owns TranslationReport builder
├── Core.CodeGen/        # ITargetEmitter interface, emitter registry, traversal engine, UnknownConstruct types
├── Targets.WinForms/    # Implements ITargetEmitter via Roslyn SyntaxFactory; emits C# WinForms code
├── Runtime.Core/        # GlobalVariableStore, InstanceVariableStore, IWindowManager, IQueryRunner, RowList
├── Runtime.WinForms/    # OmnisFormBase, WinFormsWindowManager, WinFormsMenuBuilder, WinFormsQueryRunner
└── CLI/                 # dotnet tool entry point (Spectre.Console.Cli); commands: translate, validate, report

tests/
├── Core.Grammar.Tests/  # MSTest grammar tests — one class per construct group, DataRow-driven
├── Core.Parser.Tests/   # MSTest IR construction tests
├── Core.CodeGen.Tests/  # MSTest framework traversal + translation report tests
└── Targets.WinForms.Tests/ # MSTest + approval tests for emitter output

demo/
├── OmnisDemo/           # Hand-authored .omnisproj representing the demo Omnis 7 application
└── OmnisDemo.Generated/ # Generated WinForms solution output (gitignored until stabilized)
```

**Structure Decision**: Multi-project solution with strict dependency layering. `Core.*` projects flow one direction only (Models ← Grammar ← Parser ← CodeGen). `Targets.*` and `Runtime.*` depend on Core but not on each other. `CLI` is the only project that assembles the full pipeline. This enforces FR-018 (no WinForms in core) and SC-005 (new target requires only new `Targets.*` + `Runtime.*` projects).

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
