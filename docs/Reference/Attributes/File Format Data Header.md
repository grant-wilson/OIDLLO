# File Format Data Header

## Notation

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$datahead.Attribute
```

A file format data header attribute provides access to information about the current file mode, data file, and CRB for the specified file format.

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$filemode` | YES | Returns the current file mode: kReadwrite, kReadonly, kMemory, or kClosed |
| `$ddata` | YES | Default data file for the file format |
| `$slot` | NO | Slot used by the file format |

## Description

A file format data header stores information about the current file mode, data file, and CRB for the specified file format. These attributes allow you to query and modify the state of a file format at runtime.