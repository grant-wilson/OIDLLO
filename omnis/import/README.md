# omnis/import

This directory contains the Omnis 7 import program that reads a `.omnisproj` JSON file and constructs the corresponding Omnis 7 library objects.

## Usage

1. Open Omnis 7.
2. Run this import program.
3. When prompted, select a `.omnisproj` file.
4. The library described by the file will be created in Omnis 7.

## Source Files

- `import-program.omnisproj` — hand-authored `.omnisproj` bootstrapping the import program itself.
- `DESIGN.md` — architecture notes: Omnis commands and data structures used for programmatic library construction.
