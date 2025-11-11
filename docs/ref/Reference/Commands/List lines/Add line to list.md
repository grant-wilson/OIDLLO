# Add line to list

Adds a new line to the current list using field values from the current record buffer or a specified list of values.

**Platform:** All

**Parameters:**
- Line number (optional, default is end of list)
- List of values (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Add line to list [{[line-number] [(value1[,value2]...)]}]
```

## Description

This command adds a new line to the current list. The line number at which the new line is inserted can be specified; if you do not specify the line number, the line is added to the end of the list.

Without a specified list of values, field values from the current record buffer are transferred to the columns of the list with the same field names when the new line is added.

You can specify a comma-separated list of values enclosed in parentheses after the line number. In this case, the values stored in the specified line of the list are set up from the values in the parentheses and not from the CRB/variables specified when the list was defined. For example:

```omnis
Add line to list {#LN ('abc',,#12+3)}
```

This stores `'abc'` into the first column of the final line of the current list (stored in `#LN`), leaves the value of the second column empty, and loads the result of `#12+3` into the third column. If too few values are specified, the other columns are left empty; if too many values are specified, the extra values are ignored.

Any conversions required between data types are carried out automatically. The flag is cleared if the line cannot be added because `#LM` or memory limits have been exceeded. If the line number specified in the command line is empty, or if it evaluates to zero, the new line is added to the end of the list.

## Examples

```omnis
Set current list #L2
Define list {CODE,NAME,CREDIT}
Build list from file on CLIENTS
Calculate #S3 as 'New string'
Calculate #1 as 23
Add line to list {4(,#S3,#1)}
;  #S3 and #1 are inserted at line 4 into second
;  and third columns, leaving column 1 empty
OK message {New value in list is [lst(4,#S3)]}
;  lst() defaults to current list when name not
;  specified
```

## See also

- `Replace line in list`
- `Delete line in list`