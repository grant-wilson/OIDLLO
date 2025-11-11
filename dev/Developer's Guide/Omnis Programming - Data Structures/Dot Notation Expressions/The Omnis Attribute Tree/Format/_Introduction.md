# Format

The format type is an abstract type that represents all the different kinds of format object: file formats, windows, menus, reports, and searches.

## Format Properties

- `$createdate`
- `$disksize`
- `$external`
- `$formatdata`
- `$formattype`
- `$fvardefs`
- `$fvars`
- `$head`
- `$moddate`
- `$protected`
- `$version`

## Format Types

### Procedural Format

- `$procs`

### Container Format

- `$toolgroup`
- `$objs`

### Header Format

- `$head`

### Search

Inherits from Header Format.

### Menu

Inherits from Header Format.

### Window

Inherits from Container Format.

- `$bobjs`

### File Format

Inherits from Header Format.

- `$datahead`
- `$vals`

### Report

Inherits from Container Format.