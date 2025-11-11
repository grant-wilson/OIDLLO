# SNA set current field

Moves the cursor to the specified field ready for data entry.

**Platform:** All

**Parameters:** Field name or number

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
SNA set current field {field-name|number}
```

This command moves the cursor to the specified field ready for data entry. The command can take either a field name or a field number as the parameter. If the specified field is not capable of becoming current, no field is made current.

The field number is determined by the field ordering on the top window. The field number can be specified by either a field number or a field identifier (see `$ident` for a window object in chapter 4 of this manual). The advantage of using field identifiers is that they do not change when fields are deleted or reordered.

Square bracket notation can be used to specify the field number.

## Examples

```omnis
; example 1
; this control proc validates the data when Ok is clicked.
If #OK
    If CODE>100
        OK message {Invalid code please re-enter}
        SNA set current field {CODE}
    End If
End If
```

```omnis
; example 2
If #OK
    If FIELD>100000
        OK message {Field cannot exceed 100000. Please re-enter}
        SNA set current field [$winds.win1.$objs.fieldname.$ident]
    End If
End If
```