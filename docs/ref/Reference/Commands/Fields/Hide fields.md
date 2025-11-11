# Hide fields

This command makes a range of fields invisible on the current window. Hidden fields can be displayed using the `Show fields` command.

**Platform:** All

**Parameters:**
- First field number
- Final field number

**Reversible:** YES

**Flag affected:** NO

**Syntax:**

```omnis
Hide fields first-field-number to final-field-number
```

## Description

The `Hide fields` command makes a range of fields invisible. Hidden fields can be displayed with the `Show fields` command. The field numbers are those used on the top window format.

The range is specified by entering the window format field numbers. It is possible to specify only the first field number, in which case, Omnis assumes you want to hide only that field. Square bracket notation can be used to specify the field number.

## Examples

```omnis
Yes/No message {Do you want to play hide and seek?}
Begin reversible block
If flag true
Hide fields 1 to 6
End If
End reversible block
Calculate #1 as 1
; Delay loop
Repeat
Calculate #1 as #1+1
Until #1>=20
OK message {Fields will now appear when redrawn}
```