Test for field visible

Platform:
Parameters:
Syntax:

All

Reversible:

NO

Flag affected:

YES

Field number (on the window)

Test for field visible field-number

This command tests whether a particular field is visible. If the specified field in the top window is visible,
that is, it does not have an Invisible attribute or has not been made invisible with the Hide fields command,
the flag is set. A field under another field or beyond the edge of the screen, may be reported as visible and
the flag set. The flag is always cleared if there are no windows open or if the field does not exist.

Square bracket notation can be used to specify the field number.
; example 1
Test for field visible 3
If flag true

Hide fields 3 to 3

End If
; example 2
Test for field visible [$cwind.$objs.CLIST.$ident]

See Hide fields, Show fields.

