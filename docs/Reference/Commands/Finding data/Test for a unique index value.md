# Test for a unique index value

Tests whether the current value in an indexed field is unique within the file.

**Platform:** All

**Parameters:** Field name (must be indexed)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```
Test for a unique index value on field-name
```

This command tests the specified indexed field for a unique value. The flag is set if the current field value is a unique index value. The flag is cleared if the value duplicates an existing index value. In a multi-user situation, no account is made of field values in records held by other work stations which are not yet updated to disk.

`Test for a unique index value` is used before storing a new value in a file. In the following example, the proposed new part number is tested against the existing file.

## Examples

```omnis
Calculate PART_NUM as 'RT100'
Test for a unique index value on PART_NUM
If flag true
  Update files
Else
  OK message {Part number already exists}
  Cancel prepare for update
  Quit procedure (flag clear)
End If
```