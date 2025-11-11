# Show fields

Makes invisible fields visible on a window.

**Platform:** All

**Parameters:**
- First field number
- Final field number

**Reversible:** YES

**Flag affected:** NO

**Syntax:**
```omnis
Show fields first-field-number to final-field-number
```

This command makes a field or range of invisible fields visible. Fields can be hidden with the `Hide fields` command or by giving them the Invisible attribute. Inactive pushbuttons with the Do not gray attribute cannot be made visible with this or any other command.

The range is specified by entering the window format field numbers. It is possible to specify only the first field number, in which case, Omnis assumes you want to show only that field.

Square bracket notation can be used to specify the field number.

If used as part of a reversible command block, `Show fields` will be reversed when the procedure containing the reversible block terminates, that is, the fields are made invisible.

## Examples

```omnis
; example 1
Hide fields 4 to 6
Redraw window
; Fields are hidden
If ACCESS < 3
    Show fields 4 to 6
    Redraw window
End If
```

```omnis
; example 2
; using notation...
Show fields [$cwind.$objs.CLIST.$ident] to [$cwind.$objs.CLIST.$ident]
```