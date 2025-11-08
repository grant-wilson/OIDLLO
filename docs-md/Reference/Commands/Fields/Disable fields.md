Disable fields

Platform:
Parameters:

All

Reversible:

YES

Flag affected:

NO

First field number
Final field number

Syntax:

Disable fields first-field-number to final-field-number

This command disables a range of fields making them inactive during Enter data and Prompted find. Thus
the data entry cursor skips a disabled entry field when in data entry mode, find, and so on, and disabled
pushbuttons cannot be clicked. If an entry field with scroll bar is disabled, you can tab to it but not change
the data. All field types, with the exception of Display fields, are enabled when the window is first opened.
Display fields are, in effect, disabled entry fields. You can also enable a display field.

The range is specified by entering the window format field numbers. It is possible to specify only the first
field number, in which case, Omnis assumes you want to disable only that field.

Square bracket notation can be used to specify the field numbers.

The Disable fields command can be reversed with Enable fields.

See the following examples.

; example 1
Begin reversible block

Disable fields 1 to 10

End reversible block
Call procedure M/10 {Do something}

; example 2, using notation
Disable fields [$winds.mywind.$objs.fieldname.$ident]

to [$winds.mywind.$objs.fieldname.$ident]

