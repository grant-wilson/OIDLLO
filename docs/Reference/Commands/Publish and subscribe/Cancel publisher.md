# Cancel publisher

Cancels the publication of specified fields in Omnis.

**Platform:** macOS

**Parameters:**
- `file|field1[,file|field2]...` - Optional list of files or fields to cancel publication for. Can specify:
  - A file name (cancels all fields in that file)
  - Individual field names
  - A range of fields in the order listed in the Field names window
  - If omitted, cancels all publications for the library

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Cancel publisher [{file|field1[,file|field2]...}]
```

This command cancels the publication of the specified fields. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no list is given, all publications for the library are canceled. 

No errors are generated if the list includes unpublished fields.

The flag is set if the command cancels the publication for one or more fields.

**Examples:**

```omnis
Publish field CNAME {HD80:Public:Sales-Name}
Publish field CTOTAL {HD80:Public:Sales-Total}
Find first on CNAME
Publish now {CNAME,CTOTAL}
Cancel publisher {CNAME,CTOTAL}
```