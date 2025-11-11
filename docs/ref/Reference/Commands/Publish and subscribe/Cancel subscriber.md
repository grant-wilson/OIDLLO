# Cancel subscriber

Cancels the subscription of specified fields in a publish/subscribe system.

**Platform:** macOS

**Parameters:** File or field list (optional)

**Reversible:** NO

**Flag affected:** YES

**Syntax:**

```omnis
Cancel subscriber [{file|field1[,file|field2]...}]
```

This command cancels the subscription of the fields specified. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no list of field names is given, all subscriptions for the library are canceled. There are no errors if the list includes nonsubscribed fields.

The flag is set if the command cancels the subscription for one or more fields.

## Examples

```omnis
Subscribe field CNAME {Freds Mac: Public:Sales-Name}
Subscribe field CTOTAL {Freds Mac: Public:Sales-Total}
Enter data
Subscribe now {CNAME,CTOTAL}
Cancel subscriber {CNAME,CTOTAL}
```