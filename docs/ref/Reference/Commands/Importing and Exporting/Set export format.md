# Set export format

Sets the export format to be used with the current report.

**Platform:** All

**Parameters:** 
- `data-format` - The export format to use (optional)

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Set export format [{data-format}]
```

`data-format` is one of the following:
- Dif
- Sylk
- dBase
- Lotus
- Delimited (commas)
- Delimited (tabs)
- One field per line
- Omnis data transfer

This command specifies the export format to be used with the current report. The Modify report menu contains a Parameters option and an export format can be selected in the Parameters dialog box. The `Set export format` command enables you to override the report format parameters from the procedure. It should be used after selecting a report format.

The name specified for the command can contain square bracket notation.

If the name is left empty, then the report is printed without an export format. An error occurs if the name is not a valid export format name.

## Translation

Export format names are not tokenized and, therefore, are not understood by foreign language versions of Omnis. To avoid this portability problem, you can always build a list of export formats and then use the list to select a format (see Example 2 below).

## Examples

```omnis
; example 1
Send to file
Set report name Export1
Set print file name {Output.TXT}
Set export format {Delimited (tabs)}
Print report
```

```omnis
; example 2
Set current list %LEXP
Build export format list (Clear list)
Set export format {[%LEXP(1,5)]}
; sets format to Delimited (commas)
```

## See also

`Send to file`, `Set print file name`