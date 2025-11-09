# Redraw numbered fields

Redraws a specified range of fields in the top window by their field numbers.

**Platform:** All

**Parameters:**
- First field number
- Final field number

**Reversible:** NO

**Flag affected:** NO

**Syntax:**
```omnis
Redraw numbered fields first-field-number to final-field-number
```

This command redraws a specified range of fields in the top window. The range is specified by entering the first and final field numbers. The field numbers are obtained from the window.

For normal fields, this command gets its data from the CRB. Changes made to field values in the CRB are not shown on the window until the fields are redrawn. Omnis also redraws any fields which are local to a redrawn field so that they will also display the new values. (See `Redraw lists`).

An error is generated if there is no top window.

## Examples

```omnis
Redraw numbered fields 1 to 4
```

Using notation:
```omnis
Redraw numbered fields [$cwind.$objs.C_CODE.$ident] to [$cwind.$objs.C_NAME.$ident]
```