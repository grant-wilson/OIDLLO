# Library

## Notation

```omnis
[$root.]LIBRARYNAME.Attribute
```

## Description

A library attribute provides access to properties and components of an Omnis library.

A library file stores all the formats, variables, and preferences associated with a library. In particular, a library file contains the groups `$files`, `$windows`, `$reports`, `$menus`, and `$searches` that contain all the formats for the library.

To add a new library, use `$libs.$add(pathname,kTrue,libraryname)`. This will overwrite a library if it already exists.

## Attributes

A library has all the standard attributes together with the following:

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$name` | YES | Name of the library |
| `$shared` | YES | True if the library file is open in shared mode |
| `$locked` | YES | True if the library is locked (not reversible) |
| `$extension` | NO | True if the library is an extension library |
| `$pathname` | NO | Path name to the library file on disk |
| `$disksize` | YES | Total disk size of the library file (in bytes) |
| `$freesize` | NO | Estimated free bytes within the library file |
| `$userlevel` | NO | Current user level of the library |
| `$controlproc` | YES | Control procedure associated with the library |
| `$ignoreExternal` | YES | Ignore external mode for the library |
| `$libvars` | NO | Group of library variables |
| `$libvardefs` | NO | Group of library variable definitions |
| `$files` | NO | Group of file formats in the library |
| `$windows` | NO | Group of window formats in the library |
| `$reports` | NO | Group of report formats in the library |
| `$menus` | NO | Group of menu formats in the library |
| `$searches` | NO | Group of search formats in the library |
| `$formats` | NO | Group of all formats in the library |
| `$prefs` | NO | The library preference objects |