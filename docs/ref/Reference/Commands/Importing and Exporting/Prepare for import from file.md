# Prepare for import from file

The `Prepare for import from file` command prepares Omnis to receive data through a series of `Import data` commands by specifying the format of the incoming data.

**Platform:** All

**Parameters:** `data-format` â€” The format of the data file to be imported

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Prepare for import from file {data-format}
```

## Data Formats

The `data-format` parameter must be one of the following:

- `Dif`
- `Sylk`
- `dBase`
- `Lotus`
- `Delimited (commas)`
- `Delimited (tabs)`
- `One field per line`
- `Omnis data transfer`

## Description

This command prepares Omnis for a series of `Import data` commands. The import format for the data must be specified as the parameter, otherwise an error will occur. The parameter can contain square bracket notation but must evaluate to a valid import format name. Use the `Set import file name` command to specify the name of the file to be read in.

If the data matches the specified import format, the flag is set. However, if the data does not match the import format, the flag is cleared.

When data is imported via a procedure rather than the Utilities menu, a window must be opened which defines the fields in which the incoming data will be placed. If there are too few fields on the window, imported fields will be lost. If there are too many, the extra fields are cleared.

A control procedure can be used in conjunction with the `Import data` command. See `Set library control procedure`.

## Speeding Up Import

The `Do not flush` command can be used to speed up the import when there is only one user logged into the data file. See the `Do not flush` command documentation for details.

## Translation

The names of the import data formats are translated in some foreign language versions of Omnis. To avoid language-dependent import formats, use the following technique:

```omnis
Set current list %EXPLST
Build export format list (Clear list)
Prepare for import from file {%EXPLST(1,5)}
; Line 5 is Delimited (commas) always!
```

## Examples

A typical import data procedure:

```omnis
Open window W_import_window
; Set control procedure (optional)
Set import file name {data1.DBF}
Prepare for import from file {dBase}
While flag true
    Prepare for insert
    Import data
    Update files if flag set
End While
Close import file
```

## See also

- `Import data`
- `Set import file name`
- `Set library control procedure`
- `Do not flush`
- `Close import file`