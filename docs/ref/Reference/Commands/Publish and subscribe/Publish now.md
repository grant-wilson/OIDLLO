# Publish now

Updates the editions for specified fields, writing field values from the current record buffer to the editions.

**Platform:** macOS

**Parameters:** File or field list

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Publish now [{file|field1[,file|field2]...}]
```

This command updates the editions for the specified fields. Field values are written from the current record buffer to the editions. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no file and/or field list is given, all publications for the library are updated.

The flag is set if the command publishes one or more fields.

**Examples:**
```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Find first
Publish now {CNAME,CTOTAL}
```