Test for field enabled

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Field number (on the window)

Test for field enabled field-number

This command tests if the specified field on the top window has been enabled, that is, if it is not a Display
field and is not disabled with the Disable fields command. The flag is always cleared if there are no
windows open or if the field does not exist.

Square bracket notation can be used to specify the field number.
; example 1
Test for field enabled 4
If flag true

Disable fields 4 to 4

Else

OK message {Field 4 is disabled}
Enable fields 4 to 4

End If
; example 2
Test for field enabled [$cwind.$objs.CLIST.$ident]

