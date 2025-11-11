# Subscribe now

Updates subscribed fields with their current values from the subscription source.

**Platform:** macOS

**Parameters:** File or field list (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**
```omnis
Subscribe now [{file|field1[,file|field2]...}]
```

This command updates the fields in the parameter list if they have been subscribed. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no list is given, all subscriptions for the library are updated.

The flag is set if the command updates one or more fields successfully.

## Examples

```omnis
Subscribe field CNAME {HD80:Public:Sales-Name}
Subscribe field CTOTAL {HD80:Public:Sales-Total}
Enter data
Subscribe now {CNAME,CTOTAL}
```