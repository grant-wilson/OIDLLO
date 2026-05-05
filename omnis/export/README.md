# omnis/export

This directory contains the Omnis 7 export program that reads an open Omnis 7 library and serializes it to a `.omnisproj` JSON file.

## Usage

1. Open Omnis 7 with the library you wish to export.
2. Run this export program from the Library Manager.
3. Select the source library and choose an output path.
4. The tool writes `<LibraryName>.omnisproj` to the specified location.

## Source Files

- `export-program.omnisproj` — hand-authored `.omnisproj` bootstrapping the export program itself.
- `DESIGN.md` — architecture notes: Omnis commands for enumerating library objects and reading their properties.
