# Load from list

Transfers field values from a list line to the current record buffer or specified fields.

**Platform:** All

**Parameters:**
- Line number (optional, can be a calculation, default is current line)
- List of fields (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Load from list [{[line-number] [(field1[,field2]...)]}]
```

## Description

This command transfers field values from the current list to the corresponding fields in the current record buffer. However, if a field list is included, the fields in the list are transferred to the named fields (see example). Each column value, taken in the order it was defined, is copied to the corresponding field in the field list.

### Field names parameter list

The command `Load from list` with `0 (#S1,,#12)` specified will load the first column of the current line of the list into `#S1`, ignore the second column, and load the third column into `#12`. If too few field names are specified, then the other columns are not loaded. If too many field names are specified, then the extra fields are cleared. Any conversions required between data types are carried out.

If the line number specified in the command line is empty, or if it evaluates to zero, `#L` is set to the current line number and the values are loaded from the current line. If the list is empty or if the line evaluates to a value greater than `#LN`, the flag is cleared and the fields in the parameter list or in the list definition are cleared.

## Examples

```omnis
Set current list #L2
Define list {CODE,NAME,CREDIT}
Build list from file on CLIENTS
Load from list {4(,#S3,#1)}
If flag false
  OK message {line 4 is beyond the end of list}
Else
  OK message {#S3=[#S3], #1 is [#1]}
  ;  #S3 is lst(4,NAME), #1 is lst(4,CREDIT)
End If
```

## See also

Add line to list