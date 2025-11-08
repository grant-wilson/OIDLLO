Enable fields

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

Enable fields first-field-number to final-field-number

This command reverses the Disable fields command. It can also be used to turn Display fields into Entry
fields temporarily. The range is specified by entering the window format field numbers. It is possible to
specify only the first field number, in which case, Omnis assumes you want to enable only that field.
; example 1
Enable fields 4 to 10
Prepare for insert
Enter data
Update files if flag set
Disable fields 4 to 10
; example 2
Enable fields [$cwind.$objs.fieldname.$ident] to

[$cwind.$objs.fieldname.$ident]

