# Queue set current field

This command queues a "set current field" event which simulates a user-generated click or tab to the specified field on a window.

**Platform:** All

**Parameters:** Field name or number

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Queue set current field {field-name|number}
```

## Description

This command queues a "set current field" event which simulates a user-generated click or tab to the specified field on a window. It does not generate a `#CLICK` message. In enter data mode, the contents of the field are selected. The event will produce proper `#BEFORE` and `#AFTER` messages during Enter data.

The command can take either a field name or a field number as a parameter. A field identifier can also be used (see `$ident` for a window object in chapter 4 of this manual). Square brackets are required if a field identifier is used.

## Examples

```omnis
; field procedure to jump to another
; field on the window
If #AFTER&(len(#EFLD)>2)
  Queue set current field {C_SALARY}
End If
```