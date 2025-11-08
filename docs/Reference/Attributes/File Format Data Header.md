# File Format Data Header

A file format data header stores information about the current file mode, data file, and CRB for the specified file format. This attribute provides access to these properties for a given file format in your library.

## Syntax

```omnis
[$root.$libs.LIBRARYNAME.$files.]FILENAME.$datahead.Attribute
```

## Attributes

| Attribute | Can Assign | Description |
|-----------|------------|-------------|
| `$filemode` | YES | Returns the current file mode: `kReadwrite`, `kReadonly`, `kMemory`, or `kClosed` |
| `$ddata` | YES | Default data file for the file format |
| `$slot` | NO | Slot used by the file format |

## Examples

```omnis
; Get the current file mode
Calculate lFileMode as $root.$libs.MyLib.$files.fCustomers.$datahead.$filemode

; Set the default data file
Do $root.$libs.MyLib.$files.fCustomers.$datahead.$ddata.$assign('MyDataFile')

; Retrieve the slot number
Calculate lSlot as $root.$libs.MyLib.$files.fCustomers.$datahead.$slot
```

## Remarks

The `$filemode` attribute can be set to change the file mode, while `$slot` is read-only. The `$ddata` attribute allows you to specify which data file the file format should use by default.