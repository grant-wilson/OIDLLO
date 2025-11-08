# File Format Header

A file format header stores information about the initial file mode, indexes, and connections for a file format. These attributes allow you to access and configure how a file is opened and connected within your Omnis application.

## Syntax

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.Attribute
```

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$filemode` | YES | Returns or sets the initial file mode: `kReadwrite`, `kReadonly`, `kMemory`, or `kClosed` |
| `$indexes` | NO | Group of open indexes for the file |
| `$conns` | NO | Group of connected files. To add an Omnis connection, use `$add(FILENAME)` |

## Examples

```omnis
; Get the current file mode
Calculate lFileMode as $root.$libs.MyLibrary.$files.MyFile.$head.$filemode

; Set the file to read-only mode
Do $root.$libs.MyLibrary.$files.MyFile.$head.$filemode.$assign(kReadonly)

; Access the indexes for a file
Calculate lIndexes as $root.$libs.MyLibrary.$files.MyFile.$head.$indexes

; Add a connection to another file
Do $root.$libs.MyLibrary.$files.MyFile.$head.$conns.$add(RelatedFile)
```

## Notes

The `$conns` attribute returns a group of connected files. Connections must be added using the `$add()` method with the filename as the parameter.