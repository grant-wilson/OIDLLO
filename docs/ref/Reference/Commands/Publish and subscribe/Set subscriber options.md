# Set subscriber options

Controls whether subscribed fields are automatically updated when their publisher values change.

**Platform:** macOS only

**Parameters:**
- `Subscribe automatically` - Optional flag to enable automatic updates
- `file|field list` - File name or comma-separated list of field names to apply options to

**Reversible:** YES

**Flag affected:** YES

**Syntax:**

```omnis
Set subscriber options [(Subscribe automatically)] [{file|field1[,file|field2]...}]
```

This command controls whether the subscribed fields in the list are to be automatically updated. When `Subscribe automatically` has been selected, the values are set up when the library starts up and updated whenever Omnis is notified that the values have been changed. The new values are not made available to the library while there is a design window open as the top window.

The command alters the subscriber options for all the subscribed fields in the list. The field list can take a file name (for all fields in a file) or a range of fields, which includes a range of fields in the order listed in the Field names window. If no field list is given, the command operates on all subscribed fields within the library.

The flag is set if the command alters the options for one or more fields successfully. If placed within a reversible block, the options are returned to their former status when the command is reversed.

When a subscriber is updated, the `#SENT` message variable is true and is reported to any window or library control procedures in force. The enter data variable `#EN` is set equal to the field name of the subscriber and `#EF` is equal to 0. The cursor is left unaffected by the `#SENT` event, although the current field is momentarily altered.

**Examples:**

```omnis
Subscribe field CNAME {HD80:Public:Sales-Name}
Subscribe field CTOTAL {HD80:Public:Sales-Total}
Set subscriber options (Subscribe automatically) {CNAME,CTOTAL}
Enter data
Set subscriber options {CNAME,CTOTAL}
```