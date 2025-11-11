# File Format Header

## Notation

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$head.Attribute
```

## Description

A file format header attribute provides access to information about a file format's configuration. A file format header stores information about the initial file mode, indexes, and connections for the file format.

## Attributes

| Attribute | Can assign | Description |
|-----------|------------|-------------|
| `$filemode` | YES | Returns the initial file mode: kReadwrite, kReadonly, kMemory, or kClosed |
| `$indexes` | NO | Group of open indexes |
| `$conns` | NO | Group of connected files |

To add an Omnis connection, use `$add(FILENAME)`.