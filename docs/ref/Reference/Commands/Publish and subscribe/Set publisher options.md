# Set publisher options

Sets up the conditions under which editions for published fields are updated.

**Platform:** macOS only

**Parameters:**
- `Publish on save` - When specified, causes field values to be published when the current record buffer values for the fields are changed. For list fields, the value is published on the `#AFTER` event.
- `file|field list` - A file name (for all fields in a file), a range of fields, or a comma-separated list of fields. If no field list is given, the command operates on all published fields in the library.

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set publisher options [(Publish on save)] {file|field1[,file|field2]...}
```

## Description

This command alters the publisher options for all published fields in the specified list. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no field list is given, the command operates on all published fields in the library.

The flag is set if the command alters the options for one or more fields successfully. The flag is cleared if not running under System 7. 

If placed within a reversible block, the options are returned to their former status when the procedure terminates.

## Examples

```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Set publish options (Publish on save) {CNAME,CTOTAL}
Prepare for edit
Enter data

Update files if flag set
```