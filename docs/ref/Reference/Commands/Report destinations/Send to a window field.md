# Send to a window field

Directs report output to a specified window field on the top window, converting it into a standard screen report window with all features of the standard screen report window.

**Platform:** All

**Parameters:**
- `Page for screen` (optional) - Paginates the report as pages matching the height of the field
- `field-name|number` - Name or number of the target field

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Send to a window field [(Page for screen)] {field-name|number}
```

## Description

This command directs report output to the specified window field on the top window. The field is transformed into a standard screen report window and has all the features of the standard screen report window. The field cannot be used as a "normal" field until the window is reopened. The Print popup menu (a Bold P in the top-right corner) is installed in the usual way.

The original field value is not altered by the report; the effect is purely visual. You can use a sizeable window with a field which has floating right and bottom edges to create a report which the user can size and move.

An error is generated if the field name or number is invalid for the current window.

The `Page for screen` option can be selected to paginate the report as pages which are the height of the field.

## Example

```omnis
Open window WSHOWREPORT
Send to a window field {#S1}
Print report
```

## See also

Send to screen