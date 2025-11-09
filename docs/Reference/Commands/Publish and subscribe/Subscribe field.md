# Subscribe field

Subscribes a field to a specified edition, allowing the field's value to be read from the edition file.

**Platform:** macOS

**Parameters:**
- `field-name` - The name of the field to subscribe
- `edition-name` - Optional. The name and path of the edition file. If omitted, uses the existing edition name or defaults to "library name-field name"

**Reversible:** YES

**Flag affected:** YES

**Syntax:**
```omnis
Subscribe field field-name [{edition-name}]
```

This command subscribes a field to the specified edition. When a field is subscribed in this way, its value is read from a file called an "edition". A full path can be given for the edition, that is, a specification for the volume and folder in which the edition is located. The volume can be another user's public folder or a network server.

If no edition name is given, the existing edition name is used, or if one does not already exist, the default "library name-field name" is used.

The flag is set if the field is already subscribed to that edition or if the field is successfully subscribed. If the field was formerly subscribed to a different edition, that subscription is canceled, the new subscription set up and the flag set. If the command is used within a reversible block, the edition is canceled when the command is reversed (but any former subscription is not recreated if the command canceled one).

When a field is newly subscribed, none of the Subscriber options are set, so a `Subscribe now` command must be used to update the field. If you want the edition to be updated automatically, the `Set subscriber options` command must be used.

## Examples

```omnis
If sys(113)   ;; that is, if Pubs and Subs available
  Subscribe field SALESTOTAL {Fred's Mac:Public Folder:Omnis-FredsApp-Sales Total}
End If
```

```omnis
Subscribe field CNAME {HD80:Public:Sales-Name}
Subscribe field CTOTAL {HD80:Public:Sales-Total}
Set subscriber options (Subscribe automatically) {CNAME,CTOTAL}
Enter data
Redraw windows
Cancel subscriber {CNAME,CTOTAL}
```